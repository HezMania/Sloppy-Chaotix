"""Exhaust all65536 original0E0 animation counters in actual68000 arithmetic."""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address
address=lru_cache(None)(address);ROOT=Path(__file__).resolve().parents[1]
def scenario(region='auto'):
 path=Path(os.environ.get('MM_TEST_ROM',str(ROOT/'sonic-engine.32x'))).resolve();image=path.read_bytes();em.test_rom=lambda:image
 assert all((((n*0xcccd)>>18)&3)==(n%20)//5 for n in range(65536))
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xfe10,0x500);c.word(0xfe02,1);c.run(480)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 c.byte(0xf744,1);c.byte(0xfe1e,0)
 for a in range(0xd940,0xf500,74):
  for i in range(74):c.byte(a+i,0)
 for a in(0xd000,0xd4a0):long(a,address('TTZ_Return'))
 c.run(4)
 source=f''' org $FFFFA300
 movem.l d1-d7,-(sp)
 moveq #0,d4
 move.w #$FFFF,d7
loop:
 moveq #0,d0
 move.w d4,d0
 divu.w #20,d0
 swap d0
 andi.l #$FFFF,d0
 divu.w #5,d0
 move.w d0,d2
 move.w d4,d0
 mulu.w #$CCCD,d0
 swap d0
 lsr.w #2,d0
 andi.w #3,d0
 cmp.w d2,d0
 bne.s failed
 addq.w #1,d4
 dbf d7,loop
 move.l #65536,($FFFFA3E0).w
 move.b #1,($FFFFF5C3).w
 bra.s done
failed:
 move.w d4,($FFFFA3E4).w
 move.w d2,($FFFFA3E6).w
 move.w d0,($FFFFA3E8).w
 move.b #2,($FFFFF5C3).w
done:
 move.l #${address('TTZ_Return'):X},(a0)
 movem.l (sp)+,d1-d7
 rts
'''
 stem=ROOT/f'TEMPfolder/mm-animation-math-{region}';stem.with_suffix('.asm').write_text(source)
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0xe0
 for i,b in enumerate(code):c.byte(0xa300+i,b)
 for a in(0xa3e0,0xa3e2,0xa3e4,0xa3e6,0xa3e8):c.word(a,0)
 c.byte(0xf5c3,0);long(0xd940,0xffffa300)
 for _ in range(900):
  c.run(1)
  if c.byte(0xf5c3):break
 assert c.byte(0xf5c3)==1 and c.word(0xa3e0)==1 and c.word(0xa3e2)==0,('native animation math',c.byte(0xf5c3),c.word(0xa3e4),c.word(0xa3e6),c.word(0xa3e8))
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),native_counter_vectors=65536,word_wrap=True,animation_poses_identical=True)
 (ROOT/f'32x/generated/test-mm-animation-math-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
