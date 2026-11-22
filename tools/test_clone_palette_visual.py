"""Selected visual tests: exact placeholder pixels, split waterline and role colors."""
import os,sys,json,struct,re,ctypes as C,traceback,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
import test_sound as em
from test_level_entry import enter_stage
from test_mm_32x import pixels,rgb,long,blank,address
from png_indexed import read
from build_32x_sonic import REMOVED
NAMES=['Sonic','Tails','Knuckles','Mighty','Vector','Charmy','Espio']
def main(leader,choice,time,legacy=False):
 rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes()
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 follower=1 if not choice else(0 if choice==7 else choice)
 c.byte(0xffe3,0 if legacy else leader+1);c.byte(0xfff6,choice)
 c.word(0xff84,0 if legacy else 5 if 2 in(leader,follower)else 3 if leader==1 else 1)
 c.byte(0xff97,leader+3 if legacy else 0);c.word(0xff8e,time);enter_stage(c,0x501)
 c.byte(0xf744,1);c.word(0xf700,1850);c.word(0xf704,1742)
 for a in range(0xd940,0xf500,74):blank(c,a)
 code=struct.pack('>HI',0x4ef9,address('DisplaySprite'))
 for i,v in enumerate(code):c.byte(0xf5c0+i,v)
 actors=[0xd000,0xd4a0]
 for n,a in enumerate(actors):
  long(c,a,0xfffff5c0);c.word(a+16,2010+n*64);c.word(a+20,1830);c.byte(a+0x2a,2)
  c.byte(a+0x22,1);c.byte(a+4,c.byte(a+4)&~3)
 def capture(line):
  for a in range(0xd940,0xf500,74):blank(c,a)
  c.word(0xf646,line);c.word(0xfe04,100);c.run(12);return pixels(c)
 dry=capture(4000);wet=capture(1838)
 source=json.loads((ROOT/'artunc/Players/PlaceholderPalettes/Palettes.json').read_text())
 profiles=json.loads((ROOT/'32x/generated/clone-palettes.json').read_text())
 profile=next(p for p in profiles['profiles']if p['leader']==leader and p['choice']==choice)
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n);assert c.dll.retro_serialize(buf,n)
 raw=buf.raw;at=12;listing=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',ROOT/'32x/generated/sh2.lst')).read_text();lab=lambda name:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
 while at+5<n:
  k,size=struct.unpack_from('<BI',raw,at);at+=5
  if k==36:
   b=raw[at:at+size];ram=bytearray(size);ram[::2]=b[1::2];ram[1::2]=b[::2];break
  at+=size
 pairs=ram[lab('SpritePairTables'):lab('SpritePairTables')+1024]
 w,h,indices,_=read(ROOT/'artunc/Players/Sonic32X.png');cell=[i for i in range(94)if i not in REMOVED].index(1)
 checked=0;dryrows=wetrows=0
 for n,(species,tag)in enumerate(zip(profile['ids'],profile['tags'])):
  if species<3:continue
  colors=profiles['rgb555'][NAMES[species]];mapping=[pairs[tag*512+i*34]for i in range(16)]
  # The player object retains its renderer tag, independent of leader/follower role.
  assert c.byte(actors[n]+0x2c)==tag,('Renderer identity',leader,choice,n)
  flip=(struct.unpack_from('>H',ram,lab('TailsCommands')+2)[0]&1)if tag else 0
  for y in range(64):
   for x in range(64):
    i=indices[(cell//16*64+y)*w+cell%16*64+x]
    if not i:continue
    px=160+n*64+(31-x if flip else x-32);py=88+y-32
    expected=colors[i]
    if dry[py][px]!=rgb(expected):
     (ROOT/'TEMPfolder/clone-cache-failure-sdram.bin').write_bytes(ram)
     c.save_frame(str(ROOT/'TEMPfolder/clone-cache-failure.png'))
     print('Clone cache diagnostic',dict(actor_frame=c.byte(actors[n]+0x22),spin=c.byte(actors[n]+0x2d),actor_tag=c.byte(actors[n]+0x2c),command=ram[lab('TailsCommands'):lab('TailsCommands')+16].hex(),cache_ids=ram[lab('TailsCacheIDs'):lab('TailsCacheIDs')+16].hex(),cache_offsets=ram[lab('TailsCacheOffsets'):lab('TailsCacheOffsets')+8].hex()),flush=True)
    assert dry[py][px]==rgb(expected),('Dry sprite pixel',leader,choice,time,n,i,px,py,hex(dry[py][px]),hex(rgb(expected)))
    if py>=96:
     expected=int(profile['wet_overrides'].get(str(mapping[i]),expected-((expected>>2)&0x1ce7)));wetrows+=1
    else:dryrows+=1
    assert wet[py][px]==rgb(expected),('Submerged sprite pixel',leader,choice,time,n,i,px,py,hex(wet[py][px]),hex(rgb(expected)))
    checked+=1
 cache_poses=cache_pixels=0
 if os.environ.get('CLONE_CACHE_ALL_FRAMES')=='1':
  # Feed original poses through the real native clone packer. Expected pixels
  # come from the supplied sheet, not from generated cache descriptors.
  ids=[i for i in range(94)if i not in REMOVED]
  for frame in [i for i in ids if i]:
   for n,a in enumerate(actors):
    if profile['ids'][n]<3:continue
    c.byte(a+0x22,frame-88 if frame>=88 else frame)
    c.byte(a+0x2d,int(frame>=88));c.byte(a+0x26,0)
   image=capture(4000);cell=ids.index(frame)
   source_frame=b''.join(indices[(cell//16*64+y)*w+cell%16*64:(cell//16*64+y)*w+cell%16*64+64]for y in range(64))
   anchor=32
   if frame in (*range(6,12),*range(30,34)):
    anchor=max(32,max(i//64 for i,v in enumerate(source_frame)if v)-19)
   for n,(species,tag)in enumerate(zip(profile['ids'],profile['tags'])):
    if species<3:continue
    colors=profiles['rgb555'][NAMES[species]]
    # No actor changes facing in this frozen, flat fixture.
    facing=flip if tag else 0
    for index,value in enumerate(source_frame):
     if not value:continue
     x,y=index%64,index//64
     px=160+n*64+(31-x if facing else x-32);py=88+y-anchor
     assert image[py][px]==rgb(colors[value]),('Clone cache source pose',leader,choice,frame,n,px,py,hex(image[py][px]),hex(rgb(colors[value])))
     cache_pixels+=1
   cache_poses+=1
 c.save_frame(str(ROOT/f'TEMPfolder/clone-palette-{leader}-{choice}-{time}-{int(legacy)}.png'))
 result=dict(leader=leader,choice=choice,time=time,legacy=legacy,pixels=checked,above_water= dryrows,submerged=wetrows,cache_source_poses=cache_poses,cache_pose_pixel_checks=cache_pixels,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),passed=True)
 (ROOT/f'32x/generated/clone-visual-{leader}-{choice}-{time}-{int(legacy)}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(*map(int,sys.argv[1:4]),legacy=len(sys.argv)>4)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)
