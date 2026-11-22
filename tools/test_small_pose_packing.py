"""Real small-pose queue: packed coordinates, model word and dirty bits."""
import json,os,random,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def scenario():
 blob=bytearray((ROOT/'sonic-engine.32x').read_bytes());target=address('Mars_QueueRing');base=0x3fff00
 src=f''' org ${base:X}
 tst.w ($FFFFA30C).w
 beq.w done
 clr.w ($FFFFF590).w
 clr.w ($FFFFF594).w
 clr.l ($FFFFCFD0).w
 clr.l ($FFFFCFD4).w
 jsr (${target:X}).l
 move.l ($FFFFC800).w,($FFFFA300).w
 move.w ($FFFFC804).w,($FFFFA304).w
 move.w ($FFFFF594).w,($FFFFA306).w
 move.w ($FFFFCFD0).w,($FFFFA308).w
 move.w ($FFFFF590).w,($FFFFA30A).w
 clr.w ($FFFFA30C).w
done:
 rts
'''
 folder=ROOT/'TEMPfolder';(folder/'small-pose-probe.asm').write_text(src)
 r=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',f'{folder/"small-pose-probe.asm"},{folder/"small-pose-probe.bin"}'],capture_output=True);assert b'0 error(s)' in r.stdout,r.stdout+r.stderr
 code=(folder/'small-pose-probe.bin').read_bytes();blob[base:base+len(code)]=code
 struct.pack_into('>H',blob,0x18e,sum(struct.unpack_from('>H',blob,i)[0] for i in range(0x200,len(blob),2))&65535)
 em.test_rom=lambda:bytes(blob);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for n in range(128):
  for i in range(74):c.byte(0xd000+n*74+i,0)
 for a in (0xd000,0xd4a0):long(a,address('TTZ_Return'))
 c.byte(0xf744,1);c.run(2);obj=0xd000+31*74;long(obj,base);rng=random.Random(74116)
 for case in range(512):
  camera_x,camera_y=(704,960) if case%2 else (512,1024)
  x=(camera_x+rng.randrange(320))&65535;y=(camera_y+rng.randrange(224))&65535;priority=rng.randrange(8)*128;model=priority*16|1
  cached=[x,y,model];changed=case%4
  if changed:cached[changed-1]^=1
  c.word(0xf700,camera_x);c.word(0xf704,camera_y);c.word(obj+16,x);c.word(obj+20,y);c.word(obj+8,priority)
  for i,v in enumerate(cached):c.word(0xc800+i*2,v)
  c.word(0xa30c,1)
  for _ in range(4):
   c.run(1)
   if not c.word(0xa30c):break
  actual=[c.word(0xa300+i*2) for i in range(6)]
  expected=[x,y,model,int(bool(changed)),0x100 if changed else 0,1]
  assert actual==expected,(case,actual,expected)
 report=dict(native_cases=512,visible_world_coordinates=True,x_only_y_only_model_only_changes=True,unchanged_pose_not_dirty=True,six_byte_pose_exact=True)
 (ROOT/'32x/generated/test-small-pose-packing.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario()),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

