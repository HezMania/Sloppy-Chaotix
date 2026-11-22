"""Selected visual-only check: icon expansion follows the actual roulette light."""
import ctypes as C,hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
from test_world_roulette_lights import em,address,ROOT,seed_grounded_spawn

def main(time):
 rom=Path(os.environ['WORLD_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll')
 c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xffe8,time);c.word(0xfe10,0x800);c.word(0xfe02,1);c.run(480)
 c.word(0xf700,2540);c.word(0xf704,0);seed_grounded_spawn(c,2700,168)
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 wheel=None
 for _ in range(900):
  c.run(1);wheel=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x14),None)
  if wheel and c.word(wheel+0x30)==7:break
 assert wheel and c.word(wheel+0x30)==7
 out=ROOT/f'32x/generated/world-highlight-pop-time{time}';out.mkdir(exist_ok=True)
 icons={}
 def refresh():
  for a in range(0xd940,0xf500,74):
   sub=c.byte(a+0x2c)
   if ptr(a)==address('World_Obj274')and 0x28<=sub<=0x38 and sub%4==0 and c.word(a+16)>=2816:icons[(sub-0x28)//4]=a
 refresh();assert len(icons)==5
 last=None;stable=0;visits=[0]*5;scaled=[0]*5;reset_checks=0
 for frame in range(1000):
  c.run(1);chosen=c.word(0x9fa4);mask=c.byte(0x9fad);key=chosen,mask
  stable=stable+1 if key==last else 0
  if key!=last and mask==31^(1<<chosen):visits[chosen]+=1
  last=key
  # Callbacks precede/straddle the wheel update; inspect settled light epochs.
  if stable<1 or mask!=31^(1<<chosen):continue
  for i,a in icons.items():
   scale=c.word(a+0x3e);state=c.word(a+0x3a)
   if i!=chosen:
    assert scale==256 and state==0,('Unlit icon animated',time,frame,chosen,i,scale,state)
    reset_checks+=1
   elif scale<256:scaled[i]+=1
  if scaled[chosen]==2:c.save_frame(str(out/f'icon-{chosen}-lit.png'))
 assert min(visits)>=2 and min(scaled)>0,(time,visits,scaled)
 # Hold a visual highlight in free spin, without stopping/choosing a stage.
 # All five icons must finish once, remain still while lit, and rearm on re-light.
 held=[]
 expected=(list(range(254,189,-2))+list(range(192,257,2)))*2
 for target,a in icons.items():
  for _ in range(400):
   c.run(1)
   if c.word(0x9fa4)==target and not c.byte(0x9fad)&(1<<target):break
  else:raise AssertionError(('No highlight',time,target))
  values=[];completed=False;rest=0
  for frame in range(190):
   c.byte(0x9fa7,255);c.run(1)
   assert c.word(0x9fa4)==target
   state=c.word(a+0x3a);scale=c.word(a+0x3e)
   if state==1:values.append(scale)
   elif state==2:
    if not completed:
     # We may enter after the first source step. The remainder must be exact.
     values.append(scale);assert values==expected[-len(values):],(time,target,values)
     completed=True
    assert scale==256;rest+=1
   else:assert not completed,('Relit itself',time,target,state)
   for other,slot in icons.items():
    if other!=target:assert c.word(slot+0x3e)==256,('Unlit while held',time,target,other)
  assert completed and rest>=50,(time,target,completed,rest)
  held.append(dict(icon=target,source_steps_observed=len(values),still_lit_frames=rest))
  c.byte(0x9fa7,1);c.run(3)
  assert c.word(a+0x3e)==256 and c.word(a+0x3a)==0,('Did not reset on light departure',time,target)
 result=dict(passed=True,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),time=time,visits=visits,lit_scaled_frames=scaled,unlit_reset_checks=reset_checks,held_highlights=held,scope='Visual animation only; no selection or timing assertions')
 (out/'report.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
