"""Run the resident CTTZ LZ decoder on real emulated SH2 instructions.

Every original referenced image is tested, plus extended literal/match lengths.
The reference is the independent Python decoder and byte-for-byte source pixels;
64-byte destination canaries catch the overrun seen on the actual ferry route.
"""
import ctypes as C, hashlib, json, os, random, struct, subprocess, sys
from pathlib import Path
import test_sound as em
from build_32x_cttz import lz4_encode, lz4_decode

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
TMP=ROOT/'TEMPfolder/cttz-codec-unit';TMP.mkdir(exist_ok=True)

def build_firmware():
 kernel=(ROOT/'32x/cttz-kernel.asm').read_text().replace('        org 0','        org $06000800',1)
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
        mov.l #$26002000,r4
UnitWait:
        mov.l @r4,r0
        tst r0,r0
        bt UnitWait
        mov.l @(4,r4),r7
        mov.l @(8,r4),r8
        mov.l @(12,r4),r2
        mov r8,r11
        mov.l #CTTZLZDecode,r0
        jsr @r0
        mov #3,r12
        mov.l #$26002000,r4
        mov #0,r0
        mov.l r0,@r4
        mov #1,r0
        mov.l r0,@(16,r4)
        bra UnitWait
        nop
        lits
'''+kernel+'''\n        org $06002000
UnitControl: dcb.l 5,0
'''
 (TMP/'unit.asm').write_text(source)
 result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',
  'TEMPfolder/cttz-codec-unit/unit.asm,TEMPfolder/cttz-codec-unit/unit.bin,,TEMPfolder/cttz-codec-unit/unit.lst'],cwd=ROOT,capture_output=True)
 assert result.returncode==0,(result.stdout+result.stderr).decode(errors='replace')
 rom=bytearray(Path(os.environ.get('CTTZ_TEST_ROM',ROOT/'TEMPfolder/cttz-release3.32x')).read_bytes())
 payload=(TMP/'unit.bin').read_bytes();rom[0xa0000:0xa0000+len(payload)]=payload
 struct.pack_into('>I',rom,0x3dc,len(payload));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 (TMP/'unit.32x').write_bytes(rom)
 return bytes(rom)

def main():
 rom=build_firmware();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=os.environ.get('CTTZ_UNIT_REGION','auto'));c.run(720)
 source=json.loads((ROOT/'artunc/CTTZ Chaotix/Source.json').read_text());report=json.loads((OUT/'cttz-render-source.json').read_text())
 colors={int(k):v for k,v in report['source_color_map'].items()};seen=set();cases=[]
 for name in report['frames']:
  bank,frame=map(int,name.split(':'))
  if bank==1009:continue # Mutable D8 descriptor placeholder; actual sampler has its own oracle.
  image=source['source']['banks'][str(bank)][frame]
  pixels=bytes(colors[v]if v else 0 for v in bytes.fromhex(image['pixels']))
  assert all(v<96 for v in pixels),('Stage palette ownership',name)
  key=image['width'],image['height'],pixels
  if key in seen:continue
  seen.add(key);cases.append((name,pixels))
 original_count=len(cases);rng=random.Random(0x4354545a)
 for n in(14,15,16,269,270,271,524,525,526,1000,4096):cases.append((f'literal-{n}',bytes(rng.randrange(1,96)for _ in range(n))))
 for n in(19,270,271,525,8192,16384):cases.append((f'match-{n}',b'\x07'*n))
 size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def state():
  assert c.dll.retro_serialize(buf,size);raw=bytearray(buf.raw);p=12
  while p+5<size:
   kind,n=struct.unpack_from('<BI',raw,p);p+=5
   if kind==36:
    data=raw[p:p+n];ram=bytearray(n);ram[::2]=data[1::2];ram[1::2]=data[::2];return raw,p,ram
   p+=n
  raise AssertionError('No SDRAM')
 checked=0
 for name,pixels in cases:
  encoded=lz4_encode(pixels);assert lz4_decode(encoded,len(pixels))==pixels
  raw,at,ram=state();ram[0x8000:0x8000+len(encoded)]=encoded
  ram[0xffc0:0x10000+len(pixels)+64]=bytes([0xa5])*(len(pixels)+128)
  struct.pack_into('>5I',ram,0x2000,1,0x26008000,0x26010000,len(pixels),0)
  swapped=bytearray(len(ram));swapped[::2]=ram[1::2];swapped[1::2]=ram[::2];raw[at:at+len(ram)]=swapped
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size)
  c.run(2);_,_,result=state()
  assert struct.unpack_from('>I',result,0x2010)[0]==1,('Decoder did not return',name)
  assert result[0x10000:0x10000+len(pixels)]==pixels,('Native decode mismatch',name)
  assert result[0xffc0:0x10000]==bytes([0xa5])*64,('Leading canary',name)
  assert result[0x10000+len(pixels):0x10000+len(pixels)+64]==bytes([0xa5])*64,('Trailing canary',name)
  checked+=len(pixels)
 result=dict(region=os.environ.get('CTTZ_UNIT_REGION','auto'),original_images=original_count,cases=len(cases),decoded_bytes=checked,
  destination_canaries=64,all_original_palette_indices_below96=True,
  extension_255_literal_and_match=True,kernel_sha256=hashlib.sha256((ROOT/'32x/cttz-kernel.asm').read_bytes()).hexdigest())
 (OUT/('test-cttz-codec-native-'+os.environ.get('CTTZ_UNIT_REGION','auto')+'.json')).write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True);os._exit(0)

if __name__=='__main__':main()
