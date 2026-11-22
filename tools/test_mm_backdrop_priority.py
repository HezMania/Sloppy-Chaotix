"""Compare original full MD/32X composition across global-priority translation.

The reference ROM is read-only. Each case resumes the same captured scene with
only VDP priority bits changed; RGB555, geometry, scrolling and actors remain.
"""
import ctypes as C,struct,json,hashlib,sys,os
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1];rom=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1)
OUT=ROOT/'exports/Marina Madness/priority-composite';OUT.mkdir(exist_ok=True)

contract=json.loads((ROOT/'artunc/MM Chaotix/Source.json').read_text())
report=json.loads((ROOT/'32x/generated/mm-render-source.json').read_text());bank=(ROOT/'32x/generated/mm-object-bank.bin').read_bytes()
for variant,palette in enumerate(contract['palettes']):
 for color in range(16):assert struct.unpack_from('>H',bank,report['palette_base']+variant*192+(64+color)*2)[0]==palette[color]^0x8000
results=[]
for night in(False,True):
 raw=(ROOT/'exports/Marina Madness'/('chaotix-original-night.state'if night else'chaotix-original.state')).read_bytes();p=12;entries={}
 while p+5<len(raw):
  k,n=struct.unpack_from('<BI',raw,p);p+=5
  if not n:break
  entries[k]=(p,n);p+=n
 for priority in('source','low','high'):
  frames={}
  for mode in('source','normalized','preserve_bg'):
   b=bytearray(raw)
   at=entries[32][0]+0x40;control=struct.unpack_from('<H',b,at)[0]
   if mode!='source':struct.pack_into('<H',b,at,control&~0x80)
   if mode!='source':
    at=entries[38][0]
    for i in range(256):
     v=struct.unpack_from('<H',b,at+i*2)[0]
     if not(mode=='preserve_bg' and 96<=i<112):v^=0x8000
     struct.pack_into('<H',b,at+i*2,v)
   if priority!='source':
    vr=entries[3][0];regs=b[entries[8][0]:entries[8][0]+32]
    for base in((regs[2]&0x38)<<10,(regs[4]&7)<<13):
     for o in range(base,base+4096,2):
      v=struct.unpack_from('<H',b,vr+o)[0];v=(v&0x7fff)|(0x8000 if priority=='high'else 0);struct.pack_into('<H',b,vr+o,v)
   assert c.dll.retro_unserialize(C.create_string_buffer(bytes(b)),len(b));c.run(1);data,w,h,pitch,fmt=c.frame;assert fmt==2;frames[mode]=[struct.unpack_from('<'+str(w)+'H',data,y*pitch)for y in range(h)]
   # Confirm the renderer did not silently restore global priority after load.
   live=C.create_string_buffer(len(b));assert c.dll.retro_serialize(live,len(b));control_live=struct.unpack_from('<H',live.raw,entries[32][0]+0x40)[0]
   assert bool(control_live&0x80)==(mode=='source'),(mode,control_live)
   if priority=='source':c.save_frame(str(OUT/f'mm-priority-{int(night)}-{mode}.png'))
  equal=sum(a==b for r1,r2 in zip(frames['source'],frames['normalized'])for a,b in zip(r1,r2));bad=sum(a!=b for r1,r2 in zip(frames['source'],frames['preserve_bg'])for a,b in zip(r1,r2));row=dict(night=night,native_priority=priority,total_pixels=w*h,normalized_equal_pixels=equal,preserve_bg_mismatches=bad);assert equal==w*h,row;assert bad>0,row;results.append(row);print(row,flush=True)
Path('exports/Marina Madness/backdrop-priority-composite-proof.json').write_text(json.dumps(results,indent=2)+'\n');sys.stdout.flush();os._exit(0)


