import os,sys,re,json,traceback
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'tools'));import test_ssz_32x as t
s=Path('TEMPfolder/ssz-ring-check.lst').read_text()
def address(label):
 m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',s,re.M);assert m,label
 eq=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',m[0]);return int(eq[1] if eq else m[1],16)
t.address=address
blob=Path('TEMPfolder/ssz-ring-check.32x').read_bytes()
def core(region):
 t.em.test_rom=lambda:blob;c=t.em.Core(t.ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);return c
t.core=core
try:print(json.dumps(t.performance('auto',0,1,int(sys.argv[1]) if len(sys.argv)>1 else 0)),flush=True);os._exit(0)
except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
