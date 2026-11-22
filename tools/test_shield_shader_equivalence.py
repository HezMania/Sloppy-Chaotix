"""Independent steady raw32X pixel comparison for shield-mask shader changes."""
import ctypes as C,hashlib,itertools,json,os,re,struct,sys,traceback,zipfile
from pathlib import Path
import test_mm_32x as t
ROOT=t.ROOT;P=0xd000;Q=P+16*74;TAIL=P+17*74;SHIELD=P+6*74;OBJ=0xd940

def cases():
 rows=[]
 for zone in(1,2,5):
  for alpha,align in itertools.product((0,1),range(16)):
   rows.append(dict(name=f'z{zone}-alpha{alpha}-x{align}',zone=zone,shield=alpha,x=144+align,y=112,angle=0,flip=0,pose='pair',wall=0))
  for frame,angle,flip in itertools.product(range(6),(0,33,64,128,192,255),(0,1)):
   rows.append(dict(name=f'z{zone}-f{frame}-a{angle}-flip{flip}',zone=zone,shield=frame,x=157,y=112,angle=angle,flip=flip,pose='pair'if frame%3==0 else'sonic'if frame%3==1 else'tails',wall=0))
  for alpha,flip,(x,y)in itertools.product((0,1),(0,1,2,3),((0,112),(319,112),(160,0),(160,223),(0,0),(319,223))):
   rows.append(dict(name=f'z{zone}-edge{alpha}-{flip}-{x}-{y}',zone=zone,shield=alpha,x=x,y=y,angle=33,flip=flip,pose='pair',wall=0))
  for alpha,align,wall in itertools.product((0,1),(0,1,7,15),(1,2)):
   rows.append(dict(name=f'z{zone}-wall{wall}-{alpha}-{align}',zone=zone,shield=alpha,x=144+align,y=112,angle=64,flip=1,pose='pair',wall=wall))
  for alpha,flip,angle in itertools.product((0,1),range(4),(0,33)):
   rows.append(dict(name=f'z{zone}-tailonly{alpha}-{flip}-{angle}',zone=zone,shield=alpha,x=151,y=112,angle=angle,flip=flip,pose='tailonly',wall=0))
 return rows

def main(mode='compare'):
 region=os.environ.get('SHIELD_TEST_REGION','auto');archive=Path(os.environ.get('SHIELD_BASELINE_ARCHIVE',ROOT/f'TEMPfolder/shield-baseline48-{region}.zip'));image=t.ROM.read_bytes();romhash=hashlib.sha256(image).hexdigest();c=t.core(region,1)
 shader_listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();wall_count_address=int(re.search(r'^([0-9A-F]+)[^\n]*\bBBZWallCount:',shader_listing,re.M)[1],16)&0x3ffff
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 def frame():
  assert c.dll.retro_serialize(buffer,size);raw=buffer.raw;p=12;chunks={}
  while p+5<len(raw):
   kind,n=struct.unpack_from('<BI',raw,p);p+=5
   if not n:break
   chunks[kind]=raw[p:p+n];p+=n
  fb=chunks[37];ram=bytearray(len(fb));ram[::2]=fb[1::2];ram[1::2]=fb[::2]
  # PicoDrive Pico32x.vdp_regs starts at40; framebuffer-select is reg0A.
  # https://github.com/libretro/picodrive/blob/master/pico/pico_int.h
  # https://github.com/libretro/picodrive/blob/master/pico/32x/draw.c
  bank=struct.unpack_from('<H',chunks[32],0x4a)[0]&1
  base=bank*131072
  rows=b''.join(ram[base+struct.unpack_from('>H',ram,base+y*2)[0]*2:base+struct.unpack_from('>H',ram,base+y*2)[0]*2+320]for y in range(224))
  sdram=chunks[36];wall_count=struct.unpack_from('>I',bytes(v for i in range(wall_count_address,wall_count_address+4,2)for v in(sdram[i+1],sdram[i])))[0];frame.wall_count=wall_count
  return rows,chunks[38]
 baseline=zipfile.ZipFile(archive,'w'if mode=='baseline'else'r',compression=zipfile.ZIP_DEFLATED);oldmeta=None if mode=='baseline'else json.loads(baseline.read('manifest.json'));results=[];active_zone=None
 try:
  for case in cases():
   if case['zone']!=active_zone:
    active_zone=case['zone'];c.word(0xfe10,active_zone<<8);c.word(0xfe02,1);c.run(480)
    assert c.byte(0xf600)==12 and c.byte(P+5)==2
    c.byte(0xf744,1);c.byte(0xfe1e,0);c.word(0xfe20,17);c.word(0xfe22,0);c.word(0xfe24,0)
    for a in range(P,0xf500,74):t.blank(c,a)
    for a in(P,Q,TAIL):t.long(c,a,t.address('DisplaySprite'));c.byte(a+4,4);c.byte(a+5,2)
    t.long(c,SHIELD,t.address('DisplaySprite'));t.long(c,SHIELD+12,t.address('Map_Shield'));c.byte(SHIELD+4,0x44);c.byte(SHIELD+7,24);c.word(SHIELD+8,0x80);c.word(SHIELD+10,0x8000)
    c.run(8)
   cx,cy=c.word(0xf700),c.word(0xf704);x,y=case['x'],case['y'];flip=case['flip'];angle=case['angle']
   for a,dx,dy,frameid in((P,0,0,8 if case['pose']in('sonic','pair')else 0),(Q,10,4,0x10 if case['pose']in('tails','pair')else 0),(TAIL,10,4,9 if case['pose']!='sonic'else 0)):
    c.word(a+16,(cx+x+dx)&65535);c.word(a+20,(cy+y+dy)&65535);c.byte(a+0x22,frameid);c.byte(a+0x26,angle if a!=TAIL else 0);c.byte(a+4,4|flip);c.byte(a+0x2a,flip&1);c.word(a+10,(0x85c0 if a in(Q,TAIL)else 0x8780)&(0x7fff if active_zone==1 or case['wall']else 0xffff))
   c.word(SHIELD+16,(cx+x)&65535);c.word(SHIELD+20,(cy+y)&65535);c.byte(SHIELD+0x22,case['shield'])
   t.blank(c,OBJ)
   if case['wall']:
    t.long(c,OBJ,t.address('DisplaySprite'));t.long(c,OBJ+12,t.address('Map_BBZObjects')if active_zone==2 else t.address('Map_MMObjects')if active_zone==5 else t.address('Map_Monitor'));c.byte(OBJ+4,0x44);c.byte(OBJ+7,127);c.word(OBJ+8,0x180);c.word(OBJ+16,(cx+x+3)&65535);c.word(OBJ+20,(cy+y+3)&65535);c.byte(OBJ+0x22,9+case['wall'] if active_zone==2 else t.address('MM_Frame_15C_0')if active_zone==5 else 0);c.word(OBJ+0x3e,0x100)
   c.run(16);prior_frame=frame()
   for _ in range(8):
    c.run(2);shown,palette=frame()
    if (shown,palette)==prior_frame:break
    prior_frame=(shown,palette)
   else:raise AssertionError(('Displayed static fixture did not settle',mode,case['name']))
   data=shown+palette;key=case['name']+'.bin'
   if active_zone==2 and case['wall']:assert frame.wall_count>0,('Actual original BBZ wall mask not captured',case)
   if 48<x<272 and 48<y<176 and not case['wall']:
    area=[shown[py*320+px]for py in range(y-40,y+40)for px in range(x-40,x+40)]
    if case['pose']in('sonic','pair'):assert any(160<=v<224 for v in area),('Sonic not rendered in pixel fixture',case)
    if case['pose']in('tails','tailonly','pair'):assert any(224<=v<240 for v in area),('Tails body/tail not rendered in pixel fixture',case)
   if mode=='baseline':baseline.writestr(key,data)
   else:
    prior=baseline.read(key)
    if prior!=data:
     changes=[(i%320,i//320,a,b)for i,(a,b)in enumerate(zip(prior[:71680],data[:71680]))if a!=b]
     (ROOT/f'TEMPfolder/shield-difference-{case["name"]}.json').write_text(json.dumps(dict(case=case,changed_pixels=len(changes),first=changes[:64],palette_equal=prior[71680:]==data[71680:]),indent=2))
     assert prior==data,('Shield shader pixels changed',case['name'],len(changes),changes[:12],prior[71680:]==data[71680:])
   results.append(dict(name=case['name'],sha256=hashlib.sha256(data).hexdigest()))
   if len(results)%50==0:print('Checked shield steady pixels',mode,len(results),flush=True)
  report=dict(mode=mode,region=region,rom_path=str(t.ROM.resolve()),rom_sha256=romhash,cases=len(results),all32_alpha_alignment_pairs_both_mask_paths=True,all_six_shield_frames=True,body_tail_rotations_flips=True,edge_and_corner_clipping=True,object_wall_overlap=True,displayed_framebuffer_steady=True,display_bank_from_hardware_FS=True,indexed_pixels_and_rgb555_equal=True,frames=results)
  if mode=='baseline':baseline.writestr('manifest.json',json.dumps(report))
  else:
   report['baseline_rom_sha256']=oldmeta['rom_sha256'];(ROOT/f'32x/generated/test-shield-shader-equivalence-{region}.json').write_text(json.dumps(report,indent=2)+'\n')
  assert t.ROM.read_bytes()==image;print('REPORT '+json.dumps({k:v for k,v in report.items()if k!='frames'}),flush=True)
 finally:baseline.close()
if __name__=='__main__':
 try:main(sys.argv[1]if len(sys.argv)>1 else'compare');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
