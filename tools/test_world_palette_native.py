"""Execute the resident World palette PIC on original emulated SH2 hardware."""
import ctypes as C,hashlib,json,os,struct,subprocess
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated';TMP=ROOT/'TEMPfolder/world-palette-unit';TMP.mkdir(exist_ok=True)
def firmware():
 source='''        org $06000000
        dc.l MasterStart,$0603FF00,MasterStart,$0603FF00
        dcb.l 124,MasterStart
        dc.l SlaveStart,$0603FE00,SlaveStart,$0603FE00
        dcb.l 124,MasterStart
MasterStart:
        mov.w #$F0,r0
        ldc r0,sr
        mov.l #$0603FF00,r15
        mov.l #$20004020,r1
        mov.l #$4D5F4F4B,r2
MasterWait:
        mov.l @r1,r0
        cmp/eq r2,r0
        bt MasterWait
        mov.l #$20004022,r1
        mov #-1,r2
MasterWaitMD:
        mov.w @r1,r0
        cmp/eq r2,r0
        bf MasterWaitMD
        mov.l #$20004000,r1
        mov #$80,r0
        mov.b r0,@r1
        mov.l #UnitMain,r0
        jmp @r0
        nop
        lits
        org $06000500
SlaveStart:
        bra SlaveStart
        nop
        org $06000600
UnitMain:
        mov.l #$26002000,r7
UnitWait:
        mov.l @r7,r0
        tst r0,r0
        bt UnitWait
        mov.l @(12,r7),r0
        tst r0,r0
        bt UnitNoReset
        mov.l #$20004200,r2
        mov.w #256,r3
        mov.w #$1000,r0
UnitSeed:
        mov.w r0,@r2
        add #2,r2
        add #1,r0
        dt r3
        bf UnitSeed
        mov.l #$06003000,r1
        mov.l @(32,r1),r0
        add r1,r0
        jsr @r0
        nop
UnitNoReset:
        mov.l #$26002000,r7
        mov.l @(4,r7),r4
        mov.l #$06003000,r1
        mov.l @(40,r1),r0
        add r1,r0
        mov #$18,r8
        mov #$29,r9
        mov #$3A,r10
        mov #$4B,r11
        mov #$5C,r13
        mov #$6D,r14
        jsr @r0
        nop
        mov.l #$26002010,r7
        mov.l r8,@r7
        mov.l r9,@(4,r7)
        mov.l r10,@(8,r7)
        mov.l r11,@(12,r7)
        mov.l r13,@(16,r7)
        mov.l r14,@(20,r7)
        mov.l #$26002000,r7
        mov #0,r0
        mov.l r0,@r7
        mov #1,r0
        mov.l r0,@(8,r7)
        bra UnitWait
        nop
        lits
        org $06002000
UnitControl: dcb.l 10,0
        org $06003000
        incbin "32x/generated/world-object-bank-packed.bin"
'''
 (TMP/'unit.asm').write_text(source);res=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','TEMPfolder/world-palette-unit/unit.asm,TEMPfolder/world-palette-unit/unit.bin,,TEMPfolder/world-palette-unit/unit.lst'],cwd=ROOT,capture_output=True);assert res.returncode==0,(res.stdout+res.stderr).decode(errors='replace')
 rom=bytearray(Path(os.environ.get('WORLD_TEST_ROM',ROOT/'sonic-engine.32x')).read_bytes());payload=(TMP/'unit.bin').read_bytes();rom[0xa0000:0xa0000+len(payload)]=payload;struct.pack_into('>I',rom,0x3dc,len(payload));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);return bytes(rom)
def main():
 rom=firmware();em.test_rom=lambda:rom;region=os.environ.get('WORLD_UNIT_REGION','auto');c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n)
 def state():
  assert c.dll.retro_serialize(buf,n);raw=bytearray(buf.raw);p=12;chunks={}
  while p+5<n:
   k,z=struct.unpack_from('<BI',raw,p);p+=5;chunks[k]=(p,raw[p:p+z]);p+=z
  at,d=chunks[36];ram=bytearray(len(d));ram[::2]=d[1::2];ram[1::2]=d[::2];return raw,at,ram,chunks
 audit=json.loads((ROOT/'exports/World Entrance/palette-program-audit.json').read_text());rep=json.loads((OUT/'world-render-source.json').read_text());mapping={int(k):v for k,v in rep['source_color_map'].items()if v};groups=rep['animation_groups'];base_states={(s['zone'],s['clear_mask']):s['words']for s in audit['states']};palette=[0x1000+i for i in range(256)];keys=[z|(m<<3)for z,m in base_states];keys += [2|0x8000|(a<<8)|(b<<11)for a in range(8)for b in range(10)];keys += [keys[-1],2,2,1|0x8000,0,2|0x8000];old=-1;checked=0
 for number,key in enumerate(keys):
  raw,at,ram,_=state();struct.pack_into('>4I',ram,0x2000,1,0x08010000|key,0,number==0);sw=bytearray(len(ram));sw[::2]=ram[1::2];sw[1::2]=ram[::2];raw[at:at+len(ram)]=sw;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),n);c.run(2);_,_,ram,chunks=state();assert struct.unpack_from('>I',ram,0x2008)[0]==1,('No PIC return',number,key)
  assert struct.unpack_from('>6I',ram,0x2010)==(0x18,0x29,0x3a,0x4b,0x5c,0x6d),('PIC ABI',number)
  if key!=old:
   if (key^old)&255:
    z=key&7;m=(key>>3)&31;words=base_states[z,m if z==1 else 0]
    for source,slot in mapping.items():palette[slot]=words[source]^0x8000
   if key&0x8000:
    for i,g in enumerate(groups):palette[mapping[g['destination']]]=g['frames'][(key>>8)&7 if i<2 else(key>>11)&15][0]^0x8000
  actual=struct.unpack('<256H',chunks[38][1]);assert list(actual)==palette,('Native hardware palette',number,hex(key),[(i,hex(a),hex(b))for i,(a,b)in enumerate(zip(actual,palette))if a!=b][:8]);old=key;checked+=256
 result=dict(passed=True,region=region,cases=len(keys),hardware_palette_word_checks=checked,abi_preserved_registers=['r8','r9','r10','r11','r13','r14','pr'],base_palette_states=36,cabinet_phase_pairs=80,repeated_key_and_inactive_controls=True,protected_ring_actor_hud_slots=True,bank_sha256=hashlib.sha256((OUT/'world-object-bank.bin').read_bytes()).hexdigest(),kernel_sha256=hashlib.sha256((ROOT/'32x/world-kernel.asm').read_bytes()).hexdigest());(OUT/f'test-world-palette-native-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True);os._exit(0)
if __name__=='__main__':main()
