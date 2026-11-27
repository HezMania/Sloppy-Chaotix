"""Original S2 star quadrants/cadence through resident 32X common objects."""
import sys,os,json,struct,traceback
import test_super_sonic as t
from build_32x_sonic import nemesis
from signpost_art import decode_common

def main(choice=1,stage=0x200):
 c=t.boot(0,choice,stage,2);t.transform(c,999);channel=c.byte(0xf7f4)-1
 c.word(0xd018,0x900);c.word(0xd01c,0x900);c.run(3)
 actor=0xd000;starfun=t.address('SuperStars');objects=range(0xd940,0xf500,74)
 star=next(a for a in objects if (c.word(a)<<16|c.word(a+2))==starfun)
 for a in objects:
  if a!=star:t.put(c,a,0)
 t.put(c,actor,t.address('DisplaySprite'));t.put(c,0xd4a0,0);t.put(c,0xd4ea,0);c.byte(0xf744,1)
 c.byte(actor+0x40,0);c.byte(actor+0x26,0);c.word(actor+0x1c,0x900)
 c.word(actor+0x10,c.word(0xf700)+160);c.word(actor+0x14,c.word(0xf704)+100)
 # Real native callback: first cycle tracks, subsequent cycle retains its start.
 seen=set();tracked=trailed=0;previous=None
 for i in range(36):
  c.word(actor+0x10,c.word(0xf700)+140+i);c.run(1)
  active=c.byte(star+0x30);trail=c.byte(star+0x31);frame=c.byte(star+0x22);x=c.word(star+0x10)
  seen.add(frame)
  if active and not trail:
   assert abs(x-c.word(actor+0x10))<=1,('Following stars',x,c.word(actor+0x10));tracked+=1
  if active and trail and previous and previous[0] and previous[1]:
   assert x==previous[2],('Trailing stars moved',x,previous);trailed+=1
  previous=(active,trail,x)
 assert seen==set(range(6)) and tracked>=6 and trailed>=6,('Original cadence',seen,tracked,trailed)
 c.word(actor+0x1c,0);c.run(20);assert not c.byte(star+0x30) and not c.byte(star+0x31), 'Low speed resets trail'
 # Isolated original frames through the actual common-model renderer.
 t.put(c,star,t.address('DisplaySprite'));t.put(c,star+0xc,t.address('Map_SuperStars'));c.byte(star+4,0x44);c.byte(star+7,48);c.word(star+8,0x80);c.word(star+0xa,0x8000);c.word(star+0x10,c.word(0xf700)+160);c.word(star+0x14,c.word(0xf704)+90)
 c.word(actor+0x10,c.word(0xf700)+290);c.word(actor+0x14,c.word(0xf704)+180)
 art=nemesis((t.ROOT.parent/'Sonic 2/art/nemesis/Super Sonic stars.bin').read_bytes());cases=[]
 for frame,(size,start) in enumerate(((8,0),(16,1),(24,5),(16,1),(8,0))):
  c.byte(star+0x22,frame);c.run(6);m=t.memory(c);pair=t.labels['SpritePairTables']+channel*512;mapping=[m[pair+n*34]for n in range(16)];pal=struct.unpack_from('>256H',m,t.labels['BGPalette']);actual=t.pixels(c);checked=0;bad=[]
  model=[28,29,79,29,28][frame];ptr=struct.unpack_from('>I',m,t.labels['ObjectModels']+model*4)[0]-0x6000000
  assert struct.unpack_from('>6h',m,ptr)==(4,-size,-size,size*2,size*2,0)
  for y in range(-size,size):
   for x in range(-size,size):
    sx=x+size if x<0 else size-1-x;sy=y+size if y<0 else size-1-y
    byte=art[((sx//8)*(size//8)+sy//8+start)*32+(sy%8)*4+sx%8//2];n=(byte>>(4 if sx%2==0 else 0))&15
    if not n:continue
    want=t.rgb(pal[mapping[n]]);got=actual[90+y][160+x];checked+=1
    if got!=want:bad.append((x,y,n,got,want))
  assert not bad,('Original star pixels',frame,len(bad),bad[:5])
  cases.append(dict(frame=frame,model=model,pixels=checked));c.save_frame(str(t.OUT/f'super-star-{choice}-{stage:x}-{frame}.png'))
 wet_checked=0
 if stage==0x501:
  c.word(0xf700,1850);c.word(0xf704,1742);c.word(0xf646,1838)
  c.word(star+0x10,2010);c.word(star+0x14,1838)
  profile=next(p for p in t.report['profiles']if p['leader']==0 and p['choice']==choice)
  for frame,(size,start) in enumerate(((8,0),(16,1),(24,5))):
   c.byte(star+0x22,frame);c.run(12);m=t.memory(c);pal=struct.unpack_from('>256H',m,t.labels['StageMaskSpace']+19456);actual=t.pixels(c);bad=[];counts=[0,0]
   for y in range(-size,size):
    for x in range(-size,size):
     sx=x+size if x<0 else size-1-x;sy=y+size if y<0 else size-1-y
     byte=art[((sx//8)*(size//8)+sy//8+start)*32+(sy%8)*4+sx%8//2];n=(byte>>(4 if sx%2==0 else 0))&15
     if not n:continue
     wet=y>=0;slot=mapping[n]
     if wet:slot=profile['wet'][1][slot]
     want=t.rgb(pal[slot]);got=actual[96+y][160+x];counts[wet]+=1
     if got!=want:bad.append((x,y,n,got,want))
   assert min(counts)>0 and not bad,('Original partially submerged stars',frame,counts,len(bad),bad[:5])
   wet_checked+=sum(counts);c.save_frame(str(t.OUT/f'super-star-wet-{choice}-{frame}.png'))
 # Resident streams decode to the original source indices via current actor map.
 primitives=t.report['star_primitives']
 for primitive,size,start in zip(primitives,(8,16,24),(0,1,5)):
  ptr,w,h=struct.unpack_from('>IHH',m,t.labels['ObjectPrimitives']+primitive*8);assert w==h==size
  assert ptr&3==2
  raw=decode_common(m[(ptr&~3)-0x6000000:(ptr&~3)-0x6000000+184],size*size)
  expected=bytes(mapping[(art[((x//8)*(size//8)+y//8+start)*32+(y%8)*4+x%8//2]>>(4 if x%2==0 else 0))&15]for y in range(size)for x in range(size))
  assert raw==expected,('Resident original star stream',size)
 # Original follower identity selects the correct resident actor allocation.
 actorbase=t.labels['TailsPixels'if channel else'SonicPixels']
 assert all(actorbase+21792<=struct.unpack_from('>I',m,t.labels['ObjectModels']+model*4)[0]-0x6000000<actorbase+22000 for model in (28,29,79))
 t.put(c,star,starfun);c.word(0xfe20,0);c.run(70);assert not c.byte(0xf7f4) and not (c.word(star)|c.word(star+2)), 'Stars removed on revert'
 normal=t.memory(c);assert all(struct.unpack_from('>I',normal,t.labels['ObjectModels']+model*4)[0]==t.labels['ObjectModel0']+0x6000000 for model in (28,29,79)), 'Ordinary empty models restored'
 result=dict(passed=True,rom_sha256=t.hashlib.sha256(t.ROM.read_bytes()).hexdigest(),choice=choice,channel=channel,stage=stage,source_pixels=sum(x['pixels']for x in cases),submerged_source_pixels=wet_checked,cases=cases,tracking_updates=tracked,trailing_updates=trailed,low_speed_reset=True,reversion=True)
 (t.OUT/f'super-stars-{choice}-{stage:x}.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1])if len(sys.argv)>1 else 1,int(sys.argv[2],0)if len(sys.argv)>2 else 0x200)
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
