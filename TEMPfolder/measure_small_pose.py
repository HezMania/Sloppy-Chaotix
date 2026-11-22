import os,sys,re,json,struct,traceback,hashlib
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'tools'));import test_ssz_32x as t
root=Path.cwd();blob=bytearray((root/'sonic-engine.32x').read_bytes());listing=(root/'sonic32x.lst').read_text();a=t.address('Mars_QueueSmallPose');p=blob.find(bytes.fromhex('720030280010'),a,a+256);q=blob.find(bytes.fromhex('30280008'),p,p+80);assert q-p==26
original=bytes(blob);code=Path('TEMPfolder/small-pose-packed.bin').read_bytes();blob[a:a+len(code)]=code
struct.pack_into('>H',blob,0x18e,sum(struct.unpack_from('>H',blob,i)[0] for i in range(0x200,len(blob),2))&65535)
patched=bytes(blob);which=sys.argv[1];rom=original if which=='original' else patched

def core(region):
 t.em.test_rom=lambda:rom;c=t.em.Core(t.ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);return c
t.core=core
try:
 try:result=t.placed_performance('auto',int(sys.argv[2])-1,1,True);passed=True
 except AssertionError as e:result=e.args[0];passed=False
 print(json.dumps(dict(variant=which,passed_unchanged_thresholds=passed,rom_sha256=hashlib.sha256(rom).hexdigest(),result=result)),flush=True);os._exit(0)
except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
