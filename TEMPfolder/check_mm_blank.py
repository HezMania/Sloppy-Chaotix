import os,sys,struct
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
r=Path(os.environ['MM_TEST_ROM']).read_bytes();u=lambda a:struct.unpack_from('>I',r,a)[0]
for n in range(5):
 rows=u(address('MM_RowSets')+n*8);zero=u(rows);print(n,hex(zero),len(set(r[zero:zero+512])),set(r[zero:zero+512]))
