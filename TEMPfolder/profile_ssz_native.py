import sys,json,struct
from pathlib import Path
sys.path.insert(0,'tools')
import test_ssz_32x as t
from test_32x_sonic import address
root=Path.cwd();base=(root/'sonic-engine.32x').read_bytes();allresults={}
for label,patches in (('baseline',()),('no-animation',('SSZ_AnimateEarly',)),('no-palette',('SSZ_PaletteCycle',)),('no-animation-palette',('SSZ_AnimateEarly','SSZ_PaletteCycle'))):
 rom=bytearray(base)
 for symbol in patches:struct.pack_into('>H',rom,address(symbol),0x4e75)
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 def core(region):
  t.em.test_rom=lambda:bytes(rom)
  c=t.em.Core(root/'tools/32x/picodrive_libretro.dll',region=region)
  c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
  return c
 t.core=core;t.OUT=root/'TEMPfolder/ssz-native-profile'/label;t.OUT.mkdir(parents=True,exist_ok=True)
 for act in (3,4):
  try:r=t.placed_performance('auto',act,1)
  except AssertionError as e:r=e.args[0]
  allresults[label+str(act+1)]=r
  print(label,act+1,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],flush=True)
(root/'TEMPfolder/ssz-native-profile/report.json').write_text(json.dumps(allresults,indent=2)+'\n')
