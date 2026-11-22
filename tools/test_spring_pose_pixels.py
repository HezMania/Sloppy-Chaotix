"""Whole displayed framebuffer differential for spring-pose row trimming."""
import ctypes as C,hashlib,itertools,json,os,re,struct,sys,zipfile
from pathlib import Path
import test_mm_32x as t
import test_sound as em
R=t.ROOT

def cases():
 out=[]
 for zone in (0,5):
  for leader in (1,3):
   for pose,flip,x in itertools.product(('sonic64','tails89','tails90','pair89','pair90'),range(4),(160,161)):
    out.append((zone,leader,pose,flip,x,112,0,0))
   for pose,flip,(x,y)in itertools.product(('sonic64','tails89','tails90'),range(4),((0,112),(319,112),(160,0),(160,223),(0,0),(319,223))):
    out.append((zone,leader,pose,flip,x,y,0,0))
   for pose,flip,angle in itertools.product(('sonic64','pair89','pair90'),(0,1),(32,64,128,192)):
    out.append((zone,leader,pose,flip,160,112,angle,0))
   if zone==5:
    for pose,flip,size in itertools.product(('sonic64','pair89','pair90'),range(4),(-1,1)):
     out.append((zone,leader,pose,flip,160,112,0,size))
 return out

def main(mode,region):
 path=Path(os.environ['ENGINE_TEST_ROM']);t.ROM=path;archive=R/f'TEMPfolder/spring-pose-baseline-{region}.zip';image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);n=c.dll.retro_serialize_size();b=C.create_string_buffer(n)
 shader=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();labels={name:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',shader,re.M)[1],16)&0x3ffff for name in('ActorScaleMode','ActorGrowth')}
 def capture():
  assert c.dll.retro_serialize(b,n);raw=b.raw;p=12;d={}
  while p+5<len(raw):
   k,z=struct.unpack_from('<BI',raw,p);p+=5;d[k]=raw[p:p+z];p+=z
  sram=d[36]
  def val(name):a=labels[name];return int.from_bytes(bytes((sram[a+1],sram[a],sram[a+3],sram[a+2])),'big',signed=True)
  capture.scale=val('ActorScaleMode');capture.target=val('ActorGrowth')
  fb=d[37];v=bytearray(len(fb));v[::2]=fb[1::2];v[1::2]=fb[::2];bank=struct.unpack_from('<H',d[32],0x4a)[0]&1;base=bank*131072
  return b''.join(v[base+struct.unpack_from('>H',v,base+y*2)[0]*2:base+struct.unpack_from('>H',v,base+y*2)[0]*2+320]for y in range(224))+d[38]
 zf=zipfile.ZipFile(archive,'w'if mode=='baseline'else'r',compression=zipfile.ZIP_DEFLATED);rows=[];active=None
 try:
  for i,case in enumerate(cases()):
   zone,leader,pose,flip,x,y,angle,size=case
   if active!=zone:
    c.word(0xff00,zone*256);c.word(0xfe02,1);c.run(480);assert c.word(0xfe10)==zone*256;active=zone;c.byte(0xf744,1)
    for a in range(0xd000,0xf500,74):t.blank(c,a)
   t.blank(c,0xd04a)
   if size:t.long(c,0xd04a,t.address('HUD'))
   c.word(0xfe20,17);c.byte(0xfe1e,0)
   c.word(0xff84,leader);c.byte(0xf562,int(size>0));c.byte(0xf570,int(size<0));c.word(0xf56e,1200 if size<0 else 0);cx,cy=c.word(0xf700),c.word(0xf704)
   for a in (0xd000,0xd4a0):
    sonic=(a==0xd000)==(leader==1);frame=(64 if sonic else int(pose[-2:])if pose.startswith(('tails','pair'))else 0)
    if pose.startswith('tails')and sonic:frame=0
    t.long(c,a,t.address('DisplaySprite'));c.byte(a+5,2);c.byte(a+4,4|flip);c.byte(a+0x2a,flip&1);c.byte(a+0x2c,0 if sonic else 1);c.byte(a+0x22,frame);c.byte(a+0x26,angle);c.byte(a+0x20,0);c.word(a+10,0x780 if sonic else 0x5c0);c.word(a+8,0x180);c.word(a+16,(cx+x)&65535);c.word(a+20,(cy+y)&65535)
   c.run(12);data=capture()
   for _ in range(5):
    c.run(2);current=capture()
    if data==current:break
    data=current
   else:raise AssertionError(('Posefixture didnotsettle',case))
   if size:assert capture.scale==(-1 if size<0 else 1) and capture.target==(0 if leader==1 else 16),('Growthfallbacknotactuallydecoded',case,capture.scale,capture.target)
   key=str(i)+'.bin'
   if mode=='baseline':zf.writestr(key,data)
   else:
    expected=zf.read(key);assert data==expected,('Posepixelschanged',case,[(j%320,j//320,a,b)for j,(a,b)in enumerate(zip(expected[:71680],data[:71680]))if a!=b][:20])
   rows.append(dict(case=case,sha256=hashlib.sha256(data).hexdigest()))
  result=dict(passed=True,mode=mode,region=region,rom_sha256=hashlib.sha256(image).hexdigest(),cases=len(rows),full_framebuffer_and_palette=True,frames=[64,89,90],all_four_flips=True,edge_and_corner_clipping=True,rotation_fallback=True,half_and_double_size_fallback=True,both_leader_modes=True,decoded_growth_target_and_scale_asserted=True,rows=rows)
  if mode=='baseline':zf.writestr('manifest.json',json.dumps(result))
  else:
   result['baseline_rom_sha256']=json.loads(zf.read('manifest.json'))['rom_sha256'];(R/f'32x/generated/test-spring-pose-pixels-{region}.json').write_text(json.dumps(result,indent=2)+'\n')
  print('SPRING POSE PIXELS',mode,region,len(rows),'PASS',flush=True)
 finally:zf.close()
if __name__=='__main__':
 try:main(sys.argv[1],sys.argv[2]if len(sys.argv)>2 else'auto');os._exit(0)
 except Exception:
  import traceback;traceback.print_exc();sys.stderr.flush();os._exit(1)
