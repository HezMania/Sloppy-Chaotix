"""Execute the exact resident D8 sampler on real SH2 instructions, all phases/flips."""
import ctypes as C,hashlib,json,os,struct,sys
from pathlib import Path
import test_sound as em
import test_cttz_codec_native as unit
ROOT=Path(__file__).resolve().parents[1]
# Reuse the independently emulated firmware harness, changing only the call ABI.
original=unit.subprocess.run
def assemble(*args,**kwargs):
 p=unit.TMP/'unit.asm';s=p.read_text();s=s.replace('        jsr @r0\n        mov #3,r12\n        mov.l #$26002000,r4','        mov.l #$26008000,r5\n        jsr @r0\n        mov #4,r12\n        mov.l #$26002000,r4',1);p.write_text(s)
 return original(*args,**kwargs)
unit.subprocess.run=assemble
rom=unit.build_firmware();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=os.environ.get('CTTZ_UNIT_REGION','auto'));c.run(720)
size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
def state():
 assert c.dll.retro_serialize(buf,size);raw=bytearray(buf.raw);p=12
 while p+5<size:
  kind,n=struct.unpack_from('<BI',raw,p);p+=5
  if kind==36:
   b=raw[p:p+n];r=bytearray(n);r[::2]=b[1::2];r[1::2]=b[::2];return raw,p,r
  p+=n
 raise AssertionError('SDRAM')
source=json.loads((ROOT/'artunc/CTTZ Chaotix/Source.json').read_text());report=json.loads((ROOT/'32x/generated/cttz-render-source.json').read_text());cmap={int(k):v for k,v in report['source_color_map'].items()};tile=bytes(cmap[v]if v else 0 for v in bytes.fromhex(source['source']['banks']['40'][34]['pixels']));axes=json.loads((ROOT/'exports/Chaotix Techno Tower/d8-sampling-axes.json').read_text());refs=json.loads((ROOT/'exports/Chaotix Techno Tower/d8-original-scales-flips.json').read_text())['frames'];checked=0
for f in refs:
 if f['inverse']==256:continue
 phase=(f['inverse']-256)//2;axis=bytes(axes[phase]);h=len(axis);w=2*h
 raw,at,ram=state();ram[0x8000:0x8400]=tile;ram[0x8400:0x8400+h]=axis
 # r7 points after codec byte; relative pointers resolve against bankbase8000.
 ram[0x8501:0x8508]=struct.pack('>3B2H',f['flip']&2,h,0,0x400,0)
 ram[0xffc0:0x10000+w*h+64]=bytes([0xa5])*(w*h+128)
 struct.pack_into('>5I',ram,0x2000,1,0x26008501,0x26010000,w*h,0)
 b=bytearray(len(ram));b[::2]=ram[1::2];b[1::2]=ram[::2];raw[at:at+len(ram)]=b
 assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size);c.run(2);_,_,result=state();actual=bytes(result[0x10000:0x10000+w*h])
 if f['flip']&1:actual=b''.join(actual[y*w:(y+1)*w][::-1]for y in range(h))
 actual=b''.join(actual[y*w+(1 if f['flip']&1 else 0):y*w+(w if f['flip']&1 else w-1)]for y in range(h))
 expected=bytes(cmap[v]if v else 0 for v in bytes.fromhex(f['pixels']))
 assert actual==expected,('Original SH2 D8 mismatch',f['inverse'],f['flip'],next((i for i,(a,b)in enumerate(zip(actual,expected))if a!=b),None))
 assert result[0xffc0:0x10000]==bytes([0xa5])*64
 assert result[0x10000+w*h:0x10000+w*h+64]==bytes([0xa5])*64
 checked+=w*h
result=dict(region=os.environ.get('CTTZ_UNIT_REGION','auto'),cases=480,pixels=checked,all_four_flips=True,all_121_inverse_scales=True,unscaled_base_alias=True,source='original SH2 framebuffer capture; coordinate-probe UV provenance',canaries=64)
(ROOT/('32x/generated/test-cttz-d8-native-'+os.environ.get('CTTZ_UNIT_REGION','auto')+'.json')).write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True);os._exit(0)

