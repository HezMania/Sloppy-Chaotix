"""Actual68000 RAM/ROM queue packet, GPR and CCR parity on real actors."""
import ctypes as C,hashlib,json,os,random,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from hot_boss_queue import build,install,MAGIC
R=Path(__file__).resolve().parents[1]
def main(encounter):
 path=Path(os.environ['ENGINE_TEST_ROM']);rom,blob,info=build(path.read_bytes());em.test_rom=lambda:rom;c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xff84,1);c.byte(0xffcd,0);c.word(0xff00,0);c.byte(0xff8d,encounter);c.word(0xfe10,{3:0x304,5:0x604}[encounter]);c.word(0xfe02,1)
 settled=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if settled==120:break
 assert settled==120
 root=address('CB_Actor');actors=[]
 for a in range(0xd940,0xf500,74):
  if c.word(a)<<16|c.word(a+2)==root:actors.append((a,bytes(c.byte(a+8+i)for i in range(64))))
 assert actors
 install(c,blob)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
 def save():assert c.dll.retro_serialize(buf,size);return bytearray(buf.raw)
 initial=save();p=12;offsets={}
 while p+5<len(initial):
  k,n=struct.unpack_from('<BI',initial,p);p+=5;offsets[k]=(p,n);p+=n
 rp,rn=offsets[2];cp=offsets[1][0]
 def ram(raw):
  d=raw[rp:rp+rn];r=bytearray(rn);r[::2]=d[1::2];r[1::2]=d[::2];return r
 original=ram(initial);rng=random.Random(0x7c00);rows=[]
 hook=bytes.fromhex('46FC270031F900C00008B0484DF8A300')+struct.pack('>HI',0x4eb9,address('CB_Queue'))+bytes.fromhex('48F8FFFFB00040F8B04031F900C00008B04A31FC0001B04260FE')
 assert len(hook)<120
 for actor,source in actors:
  for variant in range(20):
   cap=(0,120,127,128)[variant&3];record=bytearray(source)
   if variant>=16:record[5]^=128
   # Polygon lowbits encode vertex count; preserve its real geometry.
   if record[0x10]or record[0x12]in (0,1):record[0x21]=(record[0x21]&252)|((variant>>2)&3)
   if record[0x12]==1:
    struct.pack_into('>HH',record,0x3c,384 if variant&4 else 256,256)
   poses=bytes(rng.randrange(256)for _ in range(768));out=[];times=[]
   for hot in(0,1):
    raw=bytearray(initial);r=bytearray(original);r[0xa300:0xa340]=record;r[0xc800:0xcb00]=poses;r[0xcfd0:0xcfd8]=bytes(8);r[0x7b80:0x7b80+len(hook)]=hook
    struct.pack_into('>HH',r,0xf590,cap,0);struct.pack_into('>H',r,0xf594,0);struct.pack_into('>I',r,0x7bf8,MAGIC if hot else 0);r[0xb042:0xb044]=b'\0\0'
    d=bytearray(rn);d[::2]=r[1::2];d[1::2]=r[::2];raw[rp:rp+rn]=d;struct.pack_into('<I',raw,cp+64,0xff7b80);struct.pack_into('<I',raw,cp+68,0x2700)
    assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size);c.run(1);r=ram(save());assert struct.unpack_from('>H',r,0xb042)[0]==1
    out.append((bytes(r[0x9c80:0x9f00]),bytes(r[0xc800:0xcb00]),bytes(r[0xcfd0:0xcfd8]),bytes(r[0xf590:0xf596]),bytes(r[0xb000:0xb042])))
    times.append(dict(start_HV=hex(struct.unpack_from('>H',r,0xb048)[0]),end_HV=hex(struct.unpack_from('>H',r,0xb04a)[0])))
   assert out[0]==out[1],('hot queue parity',encounter,hex(actor),variant,[i for i,(a,b)in enumerate(zip(*out))if a!=b])
   rows.append(dict(actor=hex(actor),mode=record[0x12],variant=variant,initial_capacity=cap,old_timing=times[0],hot_timing=times[1],passed=True))
 report=dict(encounter=encounter,cases=len(rows),actual_68000=True,packet_bytes_GPR_CCR_and_side_effects_exact=True,queue_info=info,rows=rows,passed=True)
 (R/f'32x/generated/test-boss-hot-queue-{encounter}.json').write_text(json.dumps(report,indent=2));print({k:v for k,v in report.items()if k!='rows'})
if __name__=='__main__':
 try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

