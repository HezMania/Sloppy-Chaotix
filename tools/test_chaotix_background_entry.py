"""Background entry/return oracle for the other ported Chaotix zones."""
import ctypes as C,os,sys,json,struct,hashlib,subprocess
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from test_level_entry import enter_stage
R=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup);zone=sys.argv[1];Z={'bbz':2,'ssz':3,'mm':5,'cttz':6,'isl':7,'world':8}[zone];T={'bbz':0xff86,'ssz':0xff90,'mm':0xff8e,'cttz':0xffd6,'isl':0xffde,'world':0xffe8}[zone]
rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);rows=[]
def long(a,v):c.word(a,v>>16);c.word(a+2,v)
def vr():
 n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n);s=b.raw;p=12
 while p+5<n:
  k,l=struct.unpack_from('<BI',s,p);p+=5
  if k==3:
   d=s[p:p+l];out=bytearray(l);out[::2]=d[1::2];out[1::2]=d[::2];return out
  p+=l
 raise AssertionError('VRAM absent')
@lru_cache(None)
def source(act,time):
 remap=None
 if zone=='bbz':stem='BBZ'+(str(act+1)if act else'');bp=R/f'map16/{stem}.bin';cp=R/f'map128/{stem}.bin'
 elif zone in('ssz','mm','cttz'):
  stem=f'{zone.upper()}{act+1}-'+('MD'if time<4 else'SN');bp=R/(f'artunc/{stem} Runtime Blocks.bin'if zone in('mm','cttz')else f'map16/{stem} Full.bin');cp=R/f'map128/{stem} Full.bin'
 else:
  stem='Island'if zone=='isl'else'World';bp=R/f'map16/{stem} Shared Full.bin';cp=R/f'map128/{stem} Shared Full.bin';remap=json.loads((R/f'levels/{"island"if zone=="isl"else"world"}-runtime.json').read_text())['source_tile_remap']
 chunks=list(struct.unpack('>'+str(cp.stat().st_size//2)+'H',cp.read_bytes()))
 if zone=='mm':
  data=(R/f'artunc/{stem} Runtime Chunks.bin').read_bytes();at=0;chunks=[]
  while True:
   n=struct.unpack_from('>h',data,at)[0];at+=2
   if not n:break
   if n<0:chunks.extend([struct.unpack_from('>H',data,at)[0]]*(-n));at+=2
   else:chunks.extend(struct.unpack_from('>'+str(n)+'H',data,at));at+=n*2
  chunks.extend([0]*(16384-len(chunks)))
 return list(struct.iter_unpack('>4H',bp.read_bytes())),chunks,remap

def check(act,time,entry):
 blocks,chunks,remap=source(act,time);base=address('v_lvllayout')&65535;layout=bytes(c.byte(base+i)for i in range(4096));width=struct.unpack_from('>H',layout,2)[0];bgx=c.word(0xf708);bgy=c.word(0xf70c);hardware=vr();bad=0;count=0;examples=[];visible_bad=0
 for yy in range(-16,240,8):
  y=(bgy&0xfff0)+yy;row=(y&65535)//128&31;ptr=struct.unpack_from('>H',layout,10+row*4)[0]&4095
  for xx in range(0,512,8):
   x=(bgx&0xfff0)+xx;col=(x&65535)//128&255;chunk=0
   if ptr and(col<width or width==4):chunk=layout[ptr+(col&3 if width==4 else col)]
   word=chunks[chunk*64+((y&127)//16)*8+(x&127)//16];bx=(x&15)//8;by=(y&15)//8;value=blocks[word&1023][(1-by if word&0x800 else by)*2+(1-bx if word&0x400 else bx)]^((word&0xc00)<<1)
   if remap is not None:value=(value&0xf800)|remap[str(value&2047)]
   at=0xe000+(y&255)//8*128+(x&511)//8*2;got=struct.unpack_from('>H',hardware,at)[0];count+=1
   if got!=value:
    bad+=1
    if -8<x-bgx<320 and -8<y-bgy<224:visible_bad+=1
    if len(examples)<3:examples.append([x,y,hex(got),hex(value)])
 result=dict(act=act+1,time=time,entry=entry,passed=not visible_bad,tile_words=count,mismatches=bad,visible_mismatches=visible_bad,background=[bgx,bgy],examples=examples);rows.append(result);print('PASS'if not visible_bad else'FAIL',zone,act+1,time,entry,bad,flush=True)
def hook(label,arg=None,sub=0):
 free=[a for a in range(0xd940,0xf500,74)if not(c.word(a)|c.word(a+2))];assert free;a=free[-1]
 code=' org $FFFFA300\n movem.l d0-d7/a0-a6,-(sp)\n'+(f' moveq #{arg},d0\n'if arg is not None else'')+f' jsr (${address(label):X}).l\n movem.l (sp)+,d0-d7/a0-a6\n clr.l (a0)\n rts\n';p=R/f'TEMPfolder/background-audit-hook-{os.getpid()}';p.with_suffix('.asm').write_text(code)
 r=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(p.with_suffix('.asm'))+','+str(p.with_suffix('.bin'))],capture_output=True);assert not r.returncode
 for i,v in enumerate(p.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,v)
 for i in range(74):c.byte(a+i,0)
 c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014));c.byte(a+0x2c,sub);long(a,0xffffa300);c.run(3)
for act in range(1 if zone=='world'else 5):
 for time in ((0,)if zone=='isl'else(0,2,4,6)):
  c.byte(0xfe30,0);c.word(T,time);enter_stage(c,Z*256+act);check(act,time,'initial')
  if len(sys.argv)>2 and sys.argv[2]=='scroll':
   sx,sy=c.word(0xf700),c.word(0xf704)
   long(0xd000,address('TTZ_Return'));long(0xd4a0,address('TTZ_Return'))
   for a in range(0xd940,0xf500,74):long(a,0)
   c.byte(0xf744,0)
   for dx,dy,label in ((32,0,'scroll right'),(0,32,'scroll down'),(0,0,'scroll return')):
    x,y=sx+dx,sy+dy
    # Pan at one pixel/update, through the production scroll-bit protocol.
    # A direct32px teleport skips row-boundary notifications in some rasters.
    ax,ay=c.word(0xf700),c.word(0xf704);steps=max(abs(x-ax),abs(y-ay),1)
    for tick in range(1,steps+1):
     px=ax+(x-ax)*tick//steps;py=ay+(y-ay)*tick//steps;c.word(0xd010,px+160);c.word(0xd014,py+96);c.word(0xd4b0,px+160);c.word(0xd4b4,py+96);c.word(0xf700,px);c.word(0xf704,py);c.run(1)
    c.run(32);check(act,time,label)
   continue
  if zone not in('isl','world'):
   hook('Lamp_StoreInfo',sub=1);c.word(0xfe02,1);c.run(480);check(act,time,'checkpoint retry')
   c.byte(0xfe30,0);enter_stage(c,0x800);c.word(0xffe8,time);idx={'bbz':0,'ssz':1,'mm':4,'cttz':3}[zone];c.byte((address('v_world_progress')&65535)+idx,act+1);hook('World_RequestAttraction',arg=idx);c.run(480);check(act,time,'hub destination')
  else:
   c.word(0xfe02,1);c.run(480);check(act,time,'retry')
r=dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),zone=zone,cases=rows,all_passed=all(x['passed']for x in rows));(R/f'32x/generated/test-background-audit-{zone}{"-scroll"if len(sys.argv)>2 else""}.json').write_text(json.dumps(r,indent=2)+'\n');assert r['all_passed']

