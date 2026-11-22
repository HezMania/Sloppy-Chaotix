import sys,json,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from test_32x_sonic import address
r=Path.cwd();base=(r/'TEMPfolder/aa-engine3.32x').read_bytes();report={}
for label,names in (('no-bg-row',('BBZ_DrawBackground',)),('no-bg-row-no-animation',('BBZ_DrawBackground','AA_AnimateEarly')),('no-row-streaming',('BBZ_StreamTileRow',))):
 rom=bytearray(base)
 for name in names:struct.pack_into('>H',rom,address(name),0x4e75)
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 def core(region,mode=0,act=0,time=2):
  t.em.test_rom=lambda:bytes(rom);c=t.em.Core(r/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480);return c
 t.core=core;t.OUT=r/'TEMPfolder/aa-row-profile'/label;t.OUT.mkdir(parents=True,exist_ok=True)
 for act in (0,4):
  try:v=t.busy('auto',act,1,True)
  except AssertionError as e:v=e.args[0]
  report[label+str(act+1)]=v;print(label,act+1,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],flush=True)
(r/'TEMPfolder/aa-row-profile/report.json').write_text(json.dumps(report,indent=2)+'\n')
