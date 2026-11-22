"""Verify all MM packed ROM atoms without rewriting frozen derived inputs."""
import os,json,hashlib
from pathlib import Path
import build_mm_archive_packing as packing
ROOT=Path(__file__).resolve().parents[1];rom=Path(os.environ['MM_TEST_ROM']).resolve();digest=hashlib.sha256(rom.read_bytes()).hexdigest();writes=[]
old_text,old_bytes=Path.write_text,Path.write_bytes
report_path=(ROOT/'exports/Marina Madness/archive-packing.json').resolve()
def check_text(path,data,*args,**kwargs):
 if path.resolve()!=report_path:
  assert path.is_file() and path.read_text()==data,('Frozen derived text differs',str(path))
  writes.append(str(path.relative_to(ROOT)))
 return len(data)
def check_bytes(path,data,*args,**kwargs):
 assert path.is_file() and path.read_bytes()==bytes(data),('Frozen derived bytes differ',str(path))
 writes.append(str(path.relative_to(ROOT)));return len(data)
try:
 Path.write_text,Path.write_bytes=check_text,check_bytes
 report=packing.main(['--verify-rom',str(rom)])
finally:Path.write_text,Path.write_bytes=old_text,old_bytes
assert hashlib.sha256(rom.read_bytes()).hexdigest()==digest
report['frozen_derived_files_checked_without_writes']=len(writes)
(ROOT/'32x/generated/test-mm-final-packing.json').write_text(json.dumps(report,indent=2)+'\n')
print('Verified',len(report['atoms']),'packed atoms,',len(writes),'frozen derived files;',digest)
