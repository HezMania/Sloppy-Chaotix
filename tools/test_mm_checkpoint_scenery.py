"""Actual S1 lamp store/retry: MM time, ship/script, rooms, early BG and palette."""
import json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_mm_music import instrumented
ROOT=Path(__file__).resolve().parents[1]
def rom():
 image=bytearray(instrumented());base=next((at for at in(0x7fc00,0x7f800,0x7f400) if image[at:at+0x300]==b'\xff'*0x300),None);assert base is not None,'No checkpoint instrumentation padding'
 target=address('MM_LoadAnimationAtlas');store=0xd000+120*74
 source=f''' org ${base:X}
AtlasHook:
 jsr (${target:X}).l
 movem.l d0-d7/a0-a6,-(sp)
 lea ($FFFFFB80).w,a0
 lea ($FFFFA800).w,a1
 moveq #31,d0
copyPal:
 move.l (a0)+,(a1)+
 dbf d0,copyPal
 lea ($FFFF9F20).w,a0
 moveq #7,d0
copyMotion:
 move.l (a0)+,(a1)+
 dbf d0,copyMotion
 move.w ($FFFFFF8E).w,($FFFFA8A0).w
 move.w ($FFFFF708).w,($FFFFA8A2).w
 move.w ($FFFFF70C).w,($FFFFA8A4).w
 move.b #1,($FFFFA8A6).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
 org ${base+0x180:X}
VBlankHook:
 jsr ($7FF00).l
 tst.b ($FFFFF5C3).w
 beq.s done
 clr.b ($FFFFF5C3).w
 lea (${store|0xffff0000:08X}).w,a0
 jsr (${address('Lamp_StoreInfo'):X}).l
 move.b #1,($FFFFA8A7).w
done:
 rts
'''
 name=f'TEMPfolder/mm-checkpoint-hooks-{os.getpid()}';(ROOT/(name+'.asm')).write_text(source)
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',name+'.asm,'+name+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout
 payload=(ROOT/(name+'.bin')).read_bytes();assert len(payload)<0x300;image[base:base+len(payload)]=payload
 call=struct.pack('>HI',0x4eb9,target);assert image[:base].count(call)==1;at=image[:base].index(call);struct.pack_into('>I',image,at+2,base)
 struct.pack_into('>I',image,address('VBla_Music')+2,base+0x180)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);return bytes(image)
def scenario(region):
 em.test_rom=rom;em.address=address;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);data=json.loads((ROOT/'artunc/MM Scenery/source.json').read_text())['stages']
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);results=[]
 for act,time,rooms in ((0,3,1),(1,7,2)):
  c.word(0xfe30,0);c.word(0xff84,0);c.word(0xff8e,0);c.word(0xfe10,0x500+act);c.word(0xfe02,1);c.run(480)
  for slot in range(128):long(0xd000+slot*74,address('DisplaySprite') if not slot else 0)
  c.byte(0xf744,1);c.word(0xff8e,time);c.word(0x9f20,12);c.word(0x9f22,0xfff8);long(0x9f34,0x000c8000);long(0x9f38,0xfff88000);c.word(0x9f30,57);c.word(0x9f32,0);c.byte(0x9f28,rooms);c.word(0xf708,320);c.word(0xf70c,1200)
  fixture=0xd000+120*74;c.byte(fixture+0x2c,1);c.word(fixture+16,c.word(0xd010));c.word(fixture+20,c.word(0xd014));c.byte(0xf5c3,1);c.run(1)
  assert c.byte(0xa8a7)==1 and c.byte(0xfe56)==time and c.byte(0xfe55)==rooms,('ActualLampStore',region,act,time)
  saved=bytes(c.byte(0xfe48+i) for i in range(12));ship=[c.word(0xffc4),c.word(0xffc6)];bg=[c.word(0xfe44),c.word(0xfe46)]
  c.word(0xff8e,(time+4)&7);c.word(0x9f32,99);long(0x9f34,0xdeadbeef);c.word(0xf708,5000);c.word(0xf70c,5000);c.byte(0xa8a6,0);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('Retryprogress',region,act,c.byte(0xf600),c.byte(0xd005))
  assert c.byte(0xa8a6)==1 and c.word(0xa8a0)==time,('Earlytime',region,act,c.word(0xa8a0))
  motion=bytes(c.byte(0xa880+i) for i in range(32));assert list(struct.unpack_from('>4H',motion))==ship+ship,('Shiprestore',motion.hex(),ship)
  assert motion[8]==rooms and motion[16:20]==saved[8:12] and motion[20:28]==saved[:8],('Scriptroomrestore',motion.hex(),saved.hex())
  assert [c.word(0xa8a2),c.word(0xa8a4)]==bg,('EarlyBGrestore',region,act,bg,[c.word(0xa8a2),c.word(0xa8a4)])
  expected=data[act*4+(time&6)//2]['palette'];actual=[c.word(0xa800+i*2) for i in range(64)];assert actual==expected,('Earlypalette',region,act,[(i,a,b)for i,(a,b)in enumerate(zip(actual,expected))if a!=b])
  assert c.word(0xff8e)==time and c.byte(0x9f28)==rooms
  # Recreate the actual completed controller after the actual retry. It must
  # remain inert even when the player is directly on its old button.
  for slot in range(128):
   a=0xd000+slot*74
   for i in range(74):c.byte(a+i,0)
  x,y,sub=(2240,1664,0) if act==0 else (672,640,2)
  long(0xd000,address('TTZ_Return'));c.word(0xd010,x);c.word(0xd014,y-20);c.byte(0xd005,2);c.byte(0xd01e,19);c.byte(0xd01f,9);c.byte(0xd02a,2)
  a=0xd000+60*74;long(a,address('MM_Obj234'));c.word(a+16,x);c.word(a+20,y);c.byte(a+0x2c,sub);c.word(0xf700,x-160);c.word(0xf704,y-128);c.byte(0xf744,1)
  layout=address('v_lvllayout')&65535;before=bytes(c.byte(layout+i) for i in range(4096));pos=[c.word(0xd010),c.word(0xd014)];c.run(5)
  assert not c.word(0xf568) and not c.word(0xf56a) and not c.byte(0x9f29)&16,'Completed room recaptured after retry'
  assert pos==[c.word(0xd010),c.word(0xd014)] and before==bytes(c.byte(layout+i)for i in range(4096)),'Completed room moved actor or copied layout again'
  results.append(dict(act=act+1,saved_odd_time=time,room_mask=rooms,early_palette64_exact=True,early_background_exact=True,ship_script_exact=True,actual_completed_controller_inert_after_retry=True))
 return dict(region=region,actual_lamp_store_retry=True,cases=results)
def main():
 if len(sys.argv)>1:
  try:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
  except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
 report={}
 for region in ('auto','pal'):
  p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr;report[region]=json.loads(next(s[7:]for s in p.stdout.splitlines()if s.startswith('REPORT ')))
 (ROOT/'32x/generated/test-mm-checkpoint-scenery.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
