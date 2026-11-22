"""Native SH2 descriptor selector proof for all D8 scales and four flips."""
import ctypes as C,json,os,struct
from pathlib import Path
import test_cttz_codec_native as unit
import test_sound as em
ROOT=Path(__file__).resolve().parents[1];original=unit.subprocess.run
def assemble(*args,**kwargs):
 p=unit.TMP/'unit.asm';s=p.read_text();start=s.index('        mov.l @(4,r4),r7');end=s.index('        mov.l #$26002000,r4',start)
 s=s[:start]+"""        mov.l @(4,r4),r0
        mov.l #$26008000,r2
        mov.l #$26003000,r6
        mov.l #CTTZSpecialRecord,r7
        jsr @r7
        nop
"""+s[end:];p.write_text(s);return original(*args,**kwargs)
unit.subprocess.run=assemble;rom=unit.build_firmware();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=os.environ.get('CTTZ_UNIT_REGION','auto'));c.run(720)
size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
def state():
 assert c.dll.retro_serialize(buf,size);raw=bytearray(buf.raw);p=12
 while p+5<size:
  k,n=struct.unpack_from('<BI',raw,p);p+=5
  if k==36:
   b=raw[p:p+n];r=bytearray(n);r[::2]=b[1::2];r[1::2]=b[::2];return raw,p,r
  p+=n
 raise AssertionError('SDRAM')
bank=(ROOT/'32x/generated/cttz-object-bank-packed.bin').read_bytes();info=struct.unpack_from('>I',bank,56)[0];base,model,prim,streams=struct.unpack_from('>4I',bank,info);axes=json.loads((ROOT/'exports/Chaotix Techno Tower/d8-sampling-axes.json').read_text())
for phase in range(1,121):
 for flip in range(4):
  raw,at,ram=state();ram[0x8000:0x8000+len(bank)]=bank;struct.pack_into('>5I',ram,0x2000,1,phase,0,0,0);struct.pack_into('>I',ram,0x3000+28,flip)
  b=bytearray(len(ram));b[::2]=ram[1::2];b[1::2]=ram[::2];raw[at:at+len(ram)]=b;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size);c.run(2);_,_,result=state()
  h=len(axes[phase]);w=2*h;top=-(h+1)//2
  assert struct.unpack_from('>5h',result,0x8000+model)==(1,-h,top,w,h),(phase,flip,'bounds',struct.unpack_from('>5h',result,0x8000+model))
  assert struct.unpack_from('>2h',result,0x8000+model+12)==(-h,top)
  assert struct.unpack_from('>I4H',result,0x8000+prim)==(streams+phase*16+(8 if flip&2 else 0),w,h,w,h)
  assert struct.unpack_from('>I',result,0x3000+28)[0]==flip&1
result=dict(region=os.environ.get('CTTZ_UNIT_REGION','auto'),cases=480,all_dynamic_bounds_and_primitive_fields=True,vertical_flip_consumed_horizontal_retained=True)
(ROOT/('32x/generated/test-cttz-d8-descriptor-'+os.environ.get('CTTZ_UNIT_REGION','auto')+'.json')).write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True);os._exit(0)
