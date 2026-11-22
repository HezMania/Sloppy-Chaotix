"""Copy source motion and animation bytecode, preserving 16.16 velocities."""
import sys,re
from pathlib import Path
from audit_cttz import ROM,addr,ROOT
SCRIPTS=('899260','89927E','89929C','8992BA','8992D8','8992F6','899314','899332','89A0E2','89A10A','899BF2','899C1A','899C4C','899C74','899C9C','899CCE','9D9754','9D9772')
ANIMS=('899234','89923E','9D97DC','9D97E6','9D97F0','8A2048','8A2060','8A207C','8A21A4','8A1778','8A1796','8A17D0','8A0DA0','8A140C','8A1414','8A141C','8A1424','8A142C','8A1434','8A143C','8A1444')
lines=['; Source bytecode uses original full 16.16 velocities.']
p=addr('word_8F575C')-0x180000
(ROOT/'misc/CTTZ Sine.bin').write_bytes(ROM[p:p+640])
for address in SCRIPTS+ANIMS:
 p=addr('unk_'+address)-(0x180000 if int(address,16)<0x900000 else 0);size=256 if address in SCRIPTS else 128
 filename=f'misc/CTTZ {address}.bin';(ROOT/filename).write_bytes(ROM[p:p+size])
 lines.extend((f'CTTZ_Data{address}:',f' incbin "{filename}"',' even'))
(ROOT/'_inc/CTTZ Object Data.asm').write_text('\n'.join(lines)+'\n',encoding='ascii')
