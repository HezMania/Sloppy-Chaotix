"""Selected Super Sonic groups1-3, with original-pixel and party ownership checks."""
import os,sys,json,struct,ctypes as C,re,hashlib,traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'TEMPfolder'
ROM=Path(os.environ.get('ENGINE_TEST_ROM',OUT/'super-sonic-preview.32x'))
os.environ.setdefault('ENGINE_TEST_LISTING',str(ROM.with_suffix('.lst')))
os.environ.setdefault('ENGINE_TEST_SH2_LISTING',str(ROM.with_suffix(''))+'-sh2.lst')
import test_sound as em
from test_32x_sonic import address,wait_mapped_title,pixels
from test_level_entry import enter_stage
from mm_busy_fixture import seed_grounded_spawn
from import_players import frame,table,word
from export_sonic_sprites import render
labels={n:int(a,16)-0x6000000 for a,n in re.findall(r'^([0-9A-F]{8})[^\n]*?\b(\w+):',Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text(),re.M)}
report=json.loads((ROOT/'32x/generated/super-sonic.json').read_text())
def memory(c):
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n);at=12
 while at+5<n:
  k,size=struct.unpack_from('<BI',b.raw,at);at+=5
  if k==36:
   z=b.raw[at:at+size];out=bytearray(size);out[::2]=z[1::2];out[1::2]=z[::2];return out
  at+=size
 raise AssertionError('Missing SDRAM')
def rgb(v):return (v&31)<<11|(((v>>5)&31)*2+1)<<5|(v>>10&31)
def put(c,a,v):c.word(a,v>>16);c.word(a+2,v)
def tap(c,b,n=2):c.buttons={b};c.run(n);c.buttons.clear();c.run(2)
def boot(leader,choice,stage,time,solo=False,image=None):
 em.test_rom=lambda:bytes(image) if image is not None else ROM.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);wait_mapped_title(c);tap(c,3);c.run(480)
 follower=1 if not choice else 0 if choice==7 else choice
 c.word(0xff84,0 if solo else 5 if 2 in(leader,follower)else 3 if leader==1 else 1);c.byte(0xffe3,leader+1);c.byte(0xfff6,choice)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,time)
 enter_stage(c,stage)
 if leader:
  x,y=c.word(0xd010),c.word(0xd014);seed_grounded_spawn(c,x,y);c.run(8)
  c.word(0xd4b0,x+32);c.word(0xd4b4,y);c.word(0xd4d4,0);c.byte(0xd4ca,0);c.word(0xf500,6);tap(c,1)
 return c

def transform(c,rings=70):
 c.word(0xfe20,rings);tap(c,8);c.run(6);tap(c,8)
 assert c.byte(0xf7f4) and not c.word(0xf7fc),('Transformation',rings,c.byte(0xd02c),c.byte(0xd02a),c.byte(0xd040))
 c.run(65);assert c.byte(0xf7f4) and not c.word(0xf7f8) and not c.word(0xf7fc)

def scenario(leader,choice,stage,time,solo=False):
 c=boot(leader,choice,stage,time,solo);before=memory(c);transform(c);active=c.byte(0xf7f4)-1
 p=next(p for p in report['profiles']if p['leader']==leader and p['choice']==choice)
 assert active==p['channel'],('Actor channel',active,p['channel'])
 m=memory(c);(OUT/'super-post-transform.sdram').write_bytes(m);meta=labels['TailsPixels'if active else'SonicPixels']+23200
 assert list(m[meta:meta+4])==p['fur']
 pal=struct.unpack_from('>256H',m,labels['BGPalette'])
 assert all(pal[i] in struct.unpack_from('>120H',m,meta+8)for i in p['fur']),('Gold palette',leader,choice)
 start=c.word(0xfe20);c.run(180);assert c.word(0xfe20)==start-3,('Ring drain',start,c.word(0xfe20))
 # Isolate original stand pose while retaining the real rendering/palette path.
 for a in range(0xd940,0xf500,74):put(c,a,0)
 put(c,0xd000,address('DisplaySprite'));put(c,0xd4a0,0);put(c,0xd4ea,0);c.byte(0xf744,1)
 c.word(0xd010,c.word(0xf700)+160);c.word(0xd014,c.word(0xf704)+100);c.byte(0xd02a,0);c.byte(0xd026,0);c.byte(0xd004,4);c.word(0xd00a,0x8000);c.byte(0xd022,int(report['frame_ids']['114']));c.run(4)
 for _ in range(10):c.byte(0xd022,int(report['frame_ids']['114']));c.run(1)
 m=memory(c);pal=struct.unpack_from('>256H',m,labels['BGPalette']);desc=labels['TailsFrames'if active else'SonicFrames']+int(report['frame_ids']['114'])*16
 ptr,x,y,w,h,_=struct.unpack_from('>IhhhhI',m,desc)
 src=ROOT.parent/'Sonic 2';maps=(src/'mappings/sprite/Sonic.bin').read_bytes();d=(src/'mappings/spriteDPLC/Sonic.bin').read_bytes();n=word(d,0)//2;scripts=[]
 for i in range(n):
  at=word(d,i*2);k=word(d,at);scripts.append(bytes([k])+d[at+2:at+2+k*2])
 raw,_,_=render(table([frame(maps,i)for i in range(n)]),table(scripts),(src/"art/uncompressed/Sonic's art.bin").read_bytes(),0x72,cell=128)
 pairs=labels['SpritePairTables']+active*512;mapping=[m[pairs+i*34]for i in range(16)]
 offsets=struct.unpack_from('>4H',m,labels['TailsCacheOffsets'if active else'SonicCacheOffsets']);cache=labels['TailsCache'if active else'SonicCache']+offsets[int(report['frame_ids']['114'])%4]+(x&1)
 cachebad=[(sx,sy,m[cache+sy*w+sx],mapping[raw[(y+64+sy)*128+x+64+sx]]) for sy in range(h)for sx in range(w)if m[cache+sy*w+sx]!=mapping[raw[(y+64+sy)*128+x+64+sx]]]
 assert not cachebad,('Cache pixels',cachebad[:5])
 actual=pixels(c);checked=0;bad=[]
 for sy in range(h):
  for sx in range(w):
   index=raw[(y+64+sy)*128+x+64+sx]
   if not index:continue
   px,py=160+x+sx,100+y+sy
   want=rgb(pal[mapping[index]])
   if actual[py][px]!=want:bad.append((px,py,actual[py][px],want))
   checked+=1
 c.save_frame(str(OUT/'super-pixel-check.png'))
 assert checked>400 and not bad,('Original visible Super pose',leader,choice,stage,time,len(bad),bad[:3])
 c.save_frame(str(OUT/f'super-visual-{leader}-{choice}-{stage:x}-{time}.png'))
 if stage==0x501:
  c.word(0xf700,1850);c.word(0xf704,1742);c.word(0xf646,1838)
  c.word(0xd010,2010);c.word(0xd014,1830)
  for _ in range(16):c.byte(0xd022,int(report['frame_ids']['114']));c.run(1)
  wetmemory=memory(c);wetpal=list(struct.unpack_from('>256H',wetmemory,labels['StageMaskSpace']+19456));cycling=struct.unpack_from('>256H',wetmemory,labels['BGPalette'])
  for slot in list(wetmemory[meta:meta+8]):
   if slot:wetpal[slot]=cycling[slot]
  actual=pixels(c);counts=[0,0];bad=[]
  for sy in range(h):
   for sx in range(w):
    index=raw[(y+64+sy)*128+x+64+sx]
    if not index:continue
    px,py=160+x+sx,88+y+sy;slot=mapping[index];submerged=py>=96
    if submerged:slot=p['wet'][time//2][slot]
    want=rgb(wetpal[slot]);counts[int(submerged)]+=1
    if actual[py][px]!=want:bad.append((px,py,actual[py][px],want))
  c.save_frame(str(OUT/f'super-underwater-{leader}-{choice}-{time}.png'))
  (OUT/'super-wet.sdram').write_bytes(wetmemory)
  assert min(counts)>100 and not bad,('Partial underwater original pixels',leader,choice,time,counts,len(bad),bad[:3])
 # Reversion is native, including the normal bank transaction.
 c.word(0xfe20,0);c.run(65);assert not c.byte(0xf7f4) and not c.word(0xf7fc)
 after=memory(c)
 assert after[labels['SpritePairTables']:labels['SpritePairTables']+1024]==before[labels['SpritePairTables']:labels['SpritePairTables']+1024],('Pair mapping restored',leader,choice)
 result=dict(rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),leader=leader,choice=choice,stage=stage,time=time,solo=solo,original_pixels_checked=checked,ring_drain=True,reversion=True,passed=True)
 print(json.dumps(result),flush=True);return result
if __name__=='__main__':
 try:
  result=scenario(*map(int,sys.argv[1:5]),solo=len(sys.argv)>5)
  (OUT/('super-case-'+'-'.join(sys.argv[1:])+'.json')).write_text(json.dumps(result,indent=2))
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
