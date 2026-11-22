import sys,os,struct,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();out={}
for name in('AA_Deform','AA_AnimateEarly','AA_PaletteCycle'):
 rom=bytearray(base)
 try:a=t.address(name)
 except AssertionError:continue
 struct.pack_into('>H',rom,a,0x4e75);struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 p=t.ROOT/'TEMPfolder'/('aa-diag-'+name+'.32x');p.write_bytes(rom);t.ROM=p
 try:r=t.busy('auto',4,1,True)
 except AssertionError as e:r=e.args[0]
 out[name]=r;print(name,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],flush=True)
(t.ROOT/'TEMPfolder/aa-native-profile.json').write_text(json.dumps(out,indent=2));os._exit(0)
