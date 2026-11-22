from pathlib import Path
from collections import OrderedDict
counts=OrderedDict([('008',1),('140',5),('020',4),('084',3),('088',1),('08C',3),('090',6),('0D8',1),('0E8',6),('0EC',3),('120',1),('124',1),('128',5),('130',4),('12C',3),('138',3),('13C',5),('144',1),('1CC',3),('1D0',1),('298',14),('29C',2),('2A8',10),('2AC',4),('2B0',4),('2B4',2),('2B8',1),('2BC',16),('148',2),('14C',2),('150',2),('154',2),('188',2),('17C',1),('010',8),('034',2),('ShrinkIcon',1),('ShrinkMonitor',1)])
n=0;s='; Original Chaotix Techno Tower public model contract.\n'
for k,c in counts.items():
 for p in range(c):s+=f'CTTZ_Frame_{k}_{p}: equ {n}\n';n+=1
s+=f'CTTZ_Frame_Count: equ {n}\n';Path('32x/generated/cttz-object-ids.asm').write_bytes(s.encode('ascii'));print('CTTZpublicmodels',n)
