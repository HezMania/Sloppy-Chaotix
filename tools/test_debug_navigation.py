"""Real B debug toggles and paused A/B navigation through the game dispatcher."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def scenario(region):
 path=Path(os.environ['ENGINE_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def put(a,v):c.word(a,v>>16);c.word(a+2,v)
 def tap(b,settle=2):c.buttons.add(b);c.run(1);c.buttons.clear();c.run(settle)
 c.run(720);tap(3,480);assert c.byte(0xf600)==12
 rows=[]
 for mode in(1,3):
  for zone in range(9):
   if c.byte(0xf600)==4:
    c.word(0xff84,mode);c.word(0xfe10,0);tap(3,480)
   if zone:
    c.word(0xff84,mode);c.word(0xff00,zone*256);c.word(0xfe02,1);c.run(480)
   elif c.word(0xff84)!=mode:
    c.word(0xff84,mode);c.word(0xfe02,1);c.run(480)
   assert c.byte(0xf600)==12 and c.word(0xfe10)==zone*256 and not c.word(0xfe02),('Stageentry',mode,zone,c.byte(0xf600),hex(c.word(0xfe10)))
   width,height=c.word(0x8000)*128,c.word(0x8004)*128
   x=c.word(0xd010);y=min(height-200,c.word(0xf72e)+80);y=max(32,y)
   put(0xd014,(y<<16)|0x5678);put(0xf704,max(0,y-96)<<16);c.byte(0xd02a,0);c.word(0xd01c,0);c.word(0xf604,0)
   before=(ptr(0xd010),ptr(0xd014));tap(0,2)
   assert c.byte(0xfe08)==2 and (ptr(0xd010),ptr(0xd014))==before,('Bentryteleported',mode,zone,before,(ptr(0xd010),ptr(0xd014)),hex(c.word(0xfe08)))
   # Exit only one callback: following physical fall/camera restriction is normal.
   c.buttons.add(0);c.run(1);c.buttons.clear()
   assert not c.word(0xfe08) and (ptr(0xd010),ptr(0xd014))==before,('Bexitteleported',mode,zone)
   assert ptr(0xd00c)==address('Map_Sonic'if mode==1 else'Map_Tails')
   # Restart after the high-coordinate probe, then exercise normal pause/resume.
   c.word(0xfe02,1);c.run(480);tap(3);assert c.word(0xf63a)==1
   frame=c.word(0xfe04);c.run(10);assert c.word(0xfe04)==frame,'Paused gameplay advanced'
   tap(3);assert not c.word(0xf63a)
   # A aborts an in-progress attraction without marking it complete.
   c.byte(0xffe1,0) # Pause exits must also work with the slow-motion cheat off.
   progress=bytes((1,2,3,4,5))
   for i,v in enumerate(progress):c.byte(0xffc8+i,v)
   c.byte(0xffcd,1);c.byte(0xffce,0);c.word(0xffe8,4);c.byte(0xfe30,1)
   tap(3);assert c.word(0xf63a)==1
   tap(1,480)
   assert c.byte(0xf600)==12 and c.word(0xfe10)==0x800 and not c.word(0xf63a),('Areturn',mode,zone,hex(c.word(0xfe10)),c.byte(0xf600))
   assert bytes(c.byte(0xffc8+i)for i in range(5))==progress and c.word(0xffe8)==4
   assert not c.byte(0xfe30) and not c.word(0xfe08) and not c.word(0xff00)
   assert c.word(0xff84)==mode
   tap(3);assert c.word(0xf63a)==1;tap(0,240)
   assert c.byte(0xf600)==4 and not c.word(0xf63a) and not c.word(0xff00) and not c.byte(0xffcd),('Btitle',mode,zone,c.byte(0xf600))
   assert bytes(c.byte(0xffc8+i)for i in range(5))==progress
   assert any(c.audio),'Music never resumed'
   rows.append(dict(mode=mode,zone=zone,debug_y=y,entered_without_teleport=True,exited_without_teleport=True,pause_resumed=True,A_world=True,B_title=True,progress_preserved=True))
   print('PASS',region,mode,zone,flush=True)
 assert image==path.read_bytes()
 r=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),cases=rows,real_controller_input=True,all_nine_zones_both_leaders=True)
 (ROOT/f'32x/generated/test-debug-navigation-{region}.json').write_text(json.dumps(r,indent=2)+'\n')
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
