import sys,json,struct
from pathlib import Path
sys.path.insert(0,'tools')
import test_ssz_32x as t
from test_32x_sonic import address
root=Path.cwd();base=(root/'sonic-engine.32x').read_bytes();results={}
def patch_region(rom,start,end,old,new):
 a,b=address(start),address(end);region=bytes(rom[a:b]);assert region.count(old)==1,(start,old.hex(),region.count(old));at=a+region.index(old);rom[at:at+len(old)]=new
for label,patches in (('baseline',()),('no-animation',('SSZ_AnimateEarly',)),('no-palette',('SSZ_PaletteCycle',)),('no-deform',('SSZ_Deform',)),('register-contracts',())):
 rom=bytearray(base)
 for symbol in patches:struct.pack_into('>H',rom,address(symbol),0x4e75)
 if label=='register-contracts':
  for first,last in (('SSZ_PaletteCycle','SSZ_ApplyPalette'),('SSZ_AnimateEarly','SSZ_UploadTerrainRow')):
   patch_region(rom,first,last,bytes.fromhex('48e7fffe'),bytes.fromhex('4e714e71'))
   patch_region(rom,first,last,bytes.fromhex('4cdf7fff'),bytes.fromhex('4e714e71'))
  patch_region(rom,'SSZ_AnimateEarly','SSZ_UploadTerrainRow',bytes.fromhex('48e7030e'),bytes.fromhex('2f0d4e71'))
  patch_region(rom,'SSZ_AnimateEarly','SSZ_UploadTerrainRow',bytes.fromhex('4cdf70c0'),bytes.fromhex('2a5f4e71'))
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 def core(region):
  t.em.test_rom=lambda:bytes(rom)
  c=t.em.Core(root/'tools/32x/picodrive_libretro.dll',region=region)
  c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
  return c
 t.core=core;t.OUT=root/'TEMPfolder/ssz-native-profile-live'/label;t.OUT.mkdir(parents=True,exist_ok=True)
 for mode in ((1,3) if label=='register-contracts' else (1,)):
  for act in (3,4):
   try:r=t.placed_performance('auto',act,mode,True)
   except AssertionError as e:r=e.args[0]
   results[label+str(act+1)+'-'+str(mode)]=r
   print(label,mode,act+1,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],flush=True)
(root/'TEMPfolder/ssz-native-profile-live/report.json').write_text(json.dumps(results,indent=2)+'\n')
