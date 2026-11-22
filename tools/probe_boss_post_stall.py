"""Dump a failed strict run only after its no-save measurement is complete."""
import ctypes as C,json,os,struct,sys,traceback
from pathlib import Path
import test_boss_unserialized_timing as timing

ROOT=Path(__file__).resolve().parents[1]
original=timing.em.Core
instances=[]
class DiagnosticCore(original):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs);instances.append(self)
timing.em.Core=DiagnosticCore
try:
    timing.main(int(sys.argv[1]),1,int(sys.argv[2])if len(sys.argv)>2 else 1800)
except AssertionError:
    c=instances[-1]
    c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n)
    assert c.dll.retro_serialize(b,n)
    stem=ROOT/f'TEMPfolder/boss-post-stall-{sys.argv[1]}'
    stem.with_suffix('.state').write_bytes(b.raw)
    stem.with_suffix('.ram').write_bytes(bytes(c.byte(a)for a in range(65536)))
    off=12;cpus={}
    while off+5<len(b.raw):
        kind,size=struct.unpack_from('<BI',b.raw,off);off+=5;chunk=b.raw[off:off+size];off+=size
        if kind in(1,26,29):cpus[kind]=[hex(v)for v in struct.unpack_from('<20I',chunk)]
    report=dict(rom=os.environ['ENGINE_TEST_ROM'],post_measurement_state_dump=True,cpus=cpus,
                slots={hex(slot):bytes(c.byte(slot+i)for i in range(64)).hex()for slot in(0x3c00,0x4e00)},
                control=bytes(c.byte(0x7b80+i)for i in range(128)).hex())
    stem.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n');print('POST_STALL '+json.dumps(report),flush=True)
except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
sys.stdout.flush();os._exit(0)
