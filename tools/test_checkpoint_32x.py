"""Requested checkpoint pixels, clipping, shared decode isolation and NTSC stress."""
import os,sys,json,hashlib,traceback,struct,ctypes as C
from pathlib import Path
import test_mm_32x as t
from build_title_art import png_pixels
from test_32x_sonic import pixels
ROOT=t.ROOT;OUT=t.OUT

def rgb(p):
 r,g,b,a=p;return ((r*31+127)//255)<<11|(((g*31+127)//255)*2+1)<<5|((b*31+127)//255)

def images():
 _,_,sheet=png_pixels(ROOT/'artunc/Objects32X/Checkpoint.png',alpha=True)
 def cell(x,y,w,h,dx,dy):return {(dx+u,dy+v):rgb(sheet[y+v][x+u])for v in range(h)for u in range(w)if sheet[y+v][x+u][3]}
 post=cell(0,0,16,48,-8,-28);blue=cell(16,0,16,16,-8,-44);red=cell(16,32,16,16,-8,-44)
 return [post|blue,post,cell(16,32,16,16,-8,-8),post|red,cell(16,16,16,16,-8,-8)]

def fixture(region,mode=0,zone=0):
 c=t.core(region,mode,reset_transition_loader=True)
 if zone!=0x500:c.byte(0xf76c,0);c.word(0xfe10,zone);c.word(0xfe02,1);c.run(480)
 c.byte(0xf744,1);c.word(0xfe08,0);c.word(0xfffa,0);t.long(c,0xd04a,0)
 idle=t.address('TTZ_Return')
 for a in(0xd000,0xd4a0,t.address('v_tails_tail')&65535):t.long(c,a,idle);c.word(a+16,c.word(0xf700)-256)
 for a in range(0xd940,0xf500,74):t.blank(c,a)
 return c

def scenario(region):
 c=fixture(region);obj=0xd940;display=t.address('DisplaySprite');mapping=t.address('Map_Lamp');sources=images();checked=0;cases=0
 sites=((160,112),(-4,112),(324,112),(160,-8),(160,252),(160,264))
 for zone in(0,0x100,0x200,0x300,0x400,0x500):
  if zone:
   c.byte(0xf76c,0);c.word(0xfe10,zone);c.word(0xfe02,1);c.run(480);c.byte(0xf744,1);c.word(0xfe08,0);t.long(c,0xd04a,0)
   for a in(0xd000,0xd4a0,t.address('v_tails_tail')&65535):t.long(c,a,t.address('TTZ_Return'));c.word(a+16,c.word(0xf700)-256)
   for a in range(0xd940,0xf500,74):t.blank(c,a)
  t.blank(c,obj);t.long(c,obj,display);t.long(c,obj+12,mapping);c.byte(obj+7,32);c.word(obj+8,5*0x80);c.word(obj+10,0x8000)
  for model,expected in enumerate(sources):
   c.byte(obj+0x22,min(model,3));c.byte(obj+5,6 if model==4 else 4);c.word(obj+0x3a,0)
   if model==4:c.byte(obj+0x22,2)
   for flip in range(4):
    c.byte(obj+4,0x44|flip)
    points={(-x-1 if flip&1 else x,-y-1 if flip&2 else y):color for(x,y),color in expected.items()}
    for cx,cy in sites:
     c.word(obj+16,(c.word(0xf700)+cx)&65535);c.word(obj+20,(c.word(0xf704)+cy)&65535);c.run(4);actual=pixels(c);visible=0
     for (dx,dy),color in points.items():
      x,y=cx+dx,cy+dy
      if 0<=x<320 and 0<=y<224:assert actual[y][x]==color,('Checkpointsourcepixel',zone,model,flip,cx,cy,x,y,hex(actual[y][x]),hex(color));checked+=1;visible+=1
     cases+=1
     if model==0 and flip==0 and cy==264:assert visible>0,'Crownclippingcasewasempty'
  t.long(c,obj,0);c.run(4)
 # Full shield must not poison checkpoint slices and vice versa.
 c.word(0xfe10,0x500);c.byte(0xf76c,0);c.word(0xfe02,1);c.run(480);c.byte(0xf744,1);c.word(0xfe08,0);t.long(c,0xd04a,0)
 for a in(0xd000,0xd4a0,t.address('v_tails_tail')&65535):t.long(c,a,t.address('TTZ_Return'));c.word(a+16,c.word(0xf700)-256)
 for a in range(0xd940,0xf500,74):t.blank(c,a)
 for a,mapname,frame,x in((obj,'Map_Lamp',0,80),(obj+74,'Map_Shield',0,240),(obj+148,'Map_ExplodeItem',7,160)):
  t.long(c,a,display);t.long(c,a+12,t.address(mapname));c.byte(a+4,0x44);c.byte(a+7,32);c.byte(a+0x22,frame);c.word(a+8,3*128);c.word(a+10,0x8000);c.word(a+16,c.word(0xf700)+x);c.word(a+20,c.word(0xf704)+120)
 c.run(8) # Complete the initial frame before testing cross-pose cache reuse.
 for tick in range(24):
  c.byte(obj+74+0x22,tick%6);c.run(1);actual=pixels(c)
  for(dx,dy),color in sources[0].items():assert actual[120+dy][80+dx]==color,('SharedRLEbufferisolation',tick,dx,dy)
 c.save_frame('checkpoint-32x-preview-'+region+'.png')
 report=dict(region=region,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),checkpoint_source_pixels=checked,render_cases=cases,source_models=5,source_poses=4,yellow_twirl=True,all6zones=True,flips=4,bottom_crown_clipping=True,shield_explosion_cache_isolation=True)
 (OUT/f'test-checkpoint-render-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report

def busy(region,mode=1,act=1,time=0,shield=False,explosion=False):
 orig=t.core;orig_state=t.RenderState;meta=dict(added=False,address=0,native_visible=0,packet_visible=0,shield_packets=0,explosion_added=False,explosion_models=set())
 class State(orig_state):
  def sample(self):
   result=super().sample()
   if not meta['added']:return result
   raw=self.buffer.raw;at=12
   while at+5<self.size:
    kind,n=struct.unpack_from('<BI',raw,at);at+=5
    if kind==36:
     d=raw[at:at+n];q=self.labels['ObjectFrameCount'];count=int.from_bytes(bytes((d[q+1],d[q],d[q+3],d[q+2])),'big');tags=[]
     for i in range(count):
      q=self.labels['ObjectFrame']+i*6+4;tags.append(d[q+1]<<8|d[q])
     meta['packet_visible']+=any((tag&0xc000)==0 and 13<=tag&255<=17 for tag in tags)
     meta['shield_packets']+=any(tag&0xc000==0x4000 and 136<=tag&255<=141 for tag in tags)
     meta['explosion_models'].update(tag&255 for tag in tags if tag&0xc000==0 and 142<=tag&255<=149);break
    at+=n
   return result
 def patched(*a,**kw):
  c=orig(*a,**kw);run=c.run
  def step(n):
   if n==1 and not meta['added'] and c.word(0xfe20)==99:
    for p in range(0xd940,0xf500,74):
     if not(c.word(p)or c.word(p+2)):
      t.blank(c,p);t.long(c,p,t.address('Lamppost'));c.word(p+16,c.word(0xf700)+224);c.word(p+20,c.word(0xf704)+112);c.byte(p+0x2c,31);meta['added']=True;meta['address']=p;break
    if shield:
     for p in range(0xd940,0xf500,74):
      if not(c.word(p)or c.word(p+2)):
       t.blank(c,p);t.long(c,p,t.address('ShieldItem'));c.byte(0xfe2c,1);break
    if explosion:
     for p in range(0xd940,0xf500,74):
      if not(c.word(p)or c.word(p+2)):
       # A destroyed monitor starts ExplosionItem at routine2, with no animal.
       # Let its normal callback run every pose and delete itself naturally.
       t.blank(c,p);t.long(c,p,t.address('ExplosionItem'));c.byte(p+5,2);c.word(p+16,c.word(0xf700)+192);c.word(p+20,c.word(0xf704)+112);meta['explosion_added']=True;break
   value=run(n)
   if n==1 and meta['added']:meta['native_visible']+=bool(c.byte(meta['address']+4)&0x80)
   return value
  c.run=step;return c
 t.core=patched;t.RenderState=State
 try:result=t.busy(region,act,mode,False,30,time)
 except AssertionError:
  print('CHECKPOINT_DIAGNOSTICS',json.dumps({**meta,'explosion_models':sorted(meta['explosion_models'])}),flush=True);raise
 finally:t.core=orig;t.RenderState=orig_state
 result.update(checkpoint_added=meta['added'],checkpoint_visible_frames=meta['native_visible'],checkpoint_packet_frames=meta['packet_visible'],shield_packet_frames=meta['shield_packets'],shield=shield,explosion=explosion,explosion_added=meta['explosion_added'],explosion_models=sorted(meta['explosion_models']))
 (OUT/f'test-checkpoint-busy-{region}-mode{mode}-act{act+1}-time{time}-shield{int(shield)}{("-explosion1" if explosion else "")}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert meta['added'] and meta['native_visible']>=598 and meta['packet_visible']>=598,result
 if shield:assert meta['shield_packets']>=598,result
 if explosion:assert meta['explosion_added'] and meta['explosion_models']==set(range(142,150)),result
 return result
if __name__=='__main__':
 try:
  arg=sys.argv[1]if len(sys.argv)>1 else'auto';result=busy(arg[5:],int(sys.argv[2])if len(sys.argv)>2 else 1,int(sys.argv[3])-1 if len(sys.argv)>3 else 1,int(sys.argv[4])if len(sys.argv)>4 else 0,bool(int(sys.argv[5]))if len(sys.argv)>5 else False,bool(int(sys.argv[6]))if len(sys.argv)>6 else False)if arg.startswith('busy-')else scenario(arg);print('REPORT',json.dumps(result),flush=True)
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)

