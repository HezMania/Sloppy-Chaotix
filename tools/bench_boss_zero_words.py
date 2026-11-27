"""Isolated same-source CPU word-render A/B ceiling; never gameplay acceptance."""
import ctypes as C,hashlib,itertools,json,os,re,struct
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
from probe_boss_pipeline_gpu_phases import assemble
R=Path(__file__).resolve().parents[1]
def label(s,n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',s,re.M)[1],16)

def proposed_source(old):
 point='        bf BDW_Tail\n        tst r8,r8\n'
 assert old.count(point)==1
 new=old.replace(point,'        bf BDW_Tail\n        tst r6,r6\n        bt BDW_ZeroWord\n        tst r8,r8\n')
 new=new.replace('        cmp/eq r0,r4\n        bf BDW_Fail\n','        cmp/eq r0,r4\n        bt BDW_ScaleXReady\n        bra BDW_Fail\n        nop\nBDW_ScaleXReady:\n')
 point='        rts\n        nop\n        lits\n        endc'
 assert new.count(point)==1
 return new.replace(point,'''        rts
        nop
BDW_ZeroWord:
        ; R0 remains4 from the complete-word check. No padded tail is skipped.
        tst r8,r8
        bt BDW_ZeroStep
        neg r0,r0
BDW_ZeroStep:
        add r0,r11
        bra BDW_Count
        nop
        lits
        endc''')

def main():
 old=(R/'32x/boss-word-direct.asm').read_text();new=proposed_source(old)
 (R/'TEMPfolder/cttz-zero-word-proposal.asm').write_text(new)
 payloads=[]
 for name,source in(('old',old),('zero',new)):
  blob,text=assemble(R/f'TEMPfolder/word-zero-helper-{name}',' org $0603F400\nEggMasterMode: equ 0\n'+source)
  assert len(blob)<=512
  payloads.append((name,blob,label(text,'BossDirectWordShared')))
 n=f.Native('auto',executor_address=0xa600);c=n.c
 shared=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();bg=label(shared,'BGTexture')
 symbols=Path(str(Path(os.environ['ENGINE_TEST_ROM']).with_suffix(''))+'-symbols')
 asset=json.loads((symbols/'boss-cttz-render-source.json').read_text())
 private=(symbols/'boss-cttz-kernel-1.lst').read_text()
 bank_at=f.address('CB_Bank_cttz');used=struct.unpack_from('>I',n.image,bank_at+28)[0];bank=n.image[bank_at:bank_at+used]
 state_at=bg+asset['kernel_offsets'][1]+label(private,'KState')
 stream=bg+asset['pixel_base']+asset['primitives'][1][0]
 source=json.loads((R/'exports/Chaotix Bosses/cttz-sprites.json').read_text())['banks']['55'][9]
 assert(source['width'],source['height'])==(50,77)
 pixels=bytes(asset['source_color_map'][str(v)]for v in bytes.fromhex(source['pixels']))
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 assert c.dll.retro_serialize(buf,size);initial=bytes(buf.raw);parts=chunks(initial)
 at,amount=parts[36];base=swapped(initial[at:at+amount])
 program=''' org $0603F200
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$FFFFFE92,r0
 mov #$11,r1
 mov.b r1,@r0
 mov.l #$2603F600,r3
 mov.l @r3,r8
 mov.l @(4,r3),r14
 mov.l @(8,r3),r9
 mov.w #770,r6
 mov #0,r5
 mov.w #256,r4
 mov #50,r10
 mov #50,r12
 mov.l #$FFFFFE80,r1
 mov.w #$A507,r0
 mov.w r0,@r1
 mov.w #$5A00,r0
 mov.w r0,@r1
 mov.w #$A527,r0
 mov.w r0,@r1
Loop:
 mov r5,r1
 mov r5,r7
 add #64,r7
 jsr @r8
 nop
 cmp/eq #1,r0
 bf Failed
 add #1,r5
 mov #77,r0
 cmp/eq r0,r5
 bf Continue
 mov #0,r5
Continue:
 dt r6
 bf Loop
 mov.l #$24000200,r0
 mov.l @r0,r0
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l #$2603F680,r3
 mov.l r0,@(4,r3)
 mov.l #$FFFFFE80,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l r0,@(8,r3)
 mov.w #$A507,r0
 mov.w r0,@r1
 mov #1,r0
 mov.l r0,@r3
 bra Halt
 nop
Failed:
 mov.l #$2603F680,r3
 mov #-1,r0
 mov.l r0,@r3
Halt:bra Halt
 nop
 lits
'''
 code,text=assemble(R/f'TEMPfolder/word-zero-runner-{os.getpid()}',program);assert len(code)<512
 halt=label(text,'Halt');regs=initial[parts[32][0]:sum(parts[32])];front=struct.unpack_from('<H',regs,0x4a)[0]&1;hidden=front^1
 palette=initial[parts[38][0]:sum(parts[38])];pattern=bytearray(b'\x5a'*262144)
 for b in(0,131072):
  for y in range(256):struct.pack_into('>H',pattern,b+y*2,(512+min(y,223)*512)//2)
 results=[]
 for alignment,flip,(name,helper,entry)in itertools.product(range(4),range(2),payloads):
  left=128+alignment;ram=bytearray(base);start=bg&0x3ffff;ram[start:start+used]=bank
  state=state_at&0x3ffff
  struct.pack_into('>I',ram,state,0x24020200);struct.pack_into('>I',ram,state+4,stream|0x80000000)
  struct.pack_into('>I',ram,state+16,left);struct.pack_into('>I',ram,state+32,stream)
  struct.pack_into('>I',ram,state+36,256);struct.pack_into('>I',ram,state+60,flip)
  expected_bank=bytes(ram[start:start+used])
  ram[0x3f200:0x3f200+len(code)]=code;ram[0x3f400:0x3f400+len(helper)]=helper
  struct.pack_into('>3I',ram,0x3f600,entry,state_at,left);ram[0x3f680:0x3f68c]=bytes(12)
  raw=bytearray(initial);at,amount=parts[36];raw[at:at+amount]=swapped(ram);at,amount=parts[37];raw[at:at+amount]=swapped(pattern)
  for kind,pc,sp in((26,0x0603f200,0x0603ff00),(29,halt,0x0603fb00)):
   at,_=parts[kind];struct.pack_into('<I',raw,at+60,sp);struct.pack_into('<I',raw,at+64,pc);struct.pack_into('<I',raw,at+68,pc);struct.pack_into('<I',raw,at+76,0xf0)
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),len(raw));c.run(12)
  assert c.dll.retro_serialize(buf,size);out=chunks(buf.raw);at,amount=out[36];actual=swapped(buf.raw[at:at+amount]);done,ticks,tcsr=struct.unpack_from('>3I',actual,0x3f680)
  assert done==1 and not tcsr&128,('Word helper failed or WDT wrapped',name,alignment,flip,done,ticks,tcsr)
  assert actual[start:start+used]==expected_bank,'Word helper changed resident input/state'
  expected=bytearray(pattern)
  for y in range(77):
   for x in range(50):
    value=pixels[y*50+(49-x if flip else x)]
    if value:expected[hidden*131072+512+(64+y)*512+left+x]=value
  at,amount=out[37];assert swapped(buf.raw[at:at+amount])==expected,('Full framebuffer/padding/alpha mismatch',name,alignment,flip)
  at,amount=out[38];assert buf.raw[at:at+amount]==palette,'CLUT changed'
  results.append(dict(variant=name,alignment=alignment,flip=flip,rows=770,ticks=ticks,milliseconds=ticks*8192/23000000*1000,full_framebuffer_canaries=True))
 proof=dict(rom_sha256=hashlib.sha256(n.image).hexdigest(),production_unchanged=True,diagnostic_only=True,performance_acceptance=False,helper_bytes=[len(v[1])for v in payloads],results=results,
            limitations='Isolated peer-idle CPU ceiling; no full-frame dirty/ACK contention or gameplay speed proof.')
 (R/'32x/generated/bench-boss-zero-words.json').write_text(json.dumps(proof,indent=2));print(json.dumps(proof),flush=True)
if __name__=='__main__':main()
