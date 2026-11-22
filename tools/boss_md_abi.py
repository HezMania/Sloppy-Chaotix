"""Read the owned MD stream layout from the tested build's frozen listing."""
import os,re
from functools import lru_cache
from pathlib import Path

@lru_cache(None)
def md_stream_offset():
    listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
    match=re.search(r'^[0-9A-F]{8}\s+=([0-9A-F]{8})[^\n]*\bBPN_MDStreamOffset\s+(?:equ|EQU)\s+\$([0-9A-Fa-f]+)',listing,re.M)
    if not match:
        # Historical controls reused the pose area after GPU receipt.
        return 0x40
    offset=int(match[2],16)
    assert int(match[1],16)==offset,('MD ABI constant disagrees with listing',match[0])
    assert offset==0x400,('Unreviewed owned MD layout',hex(offset))
    assert offset>=0x64+128*6+4,'MD records overlap sealed GPU input'
    return offset

def md_records(core,slot):
    offset=md_stream_offset();used=core.word(slot+12)
    assert offset<=used<=0x1200,('Owned MD extent',hex(slot),offset,used)
    cursor=slot+offset;end=slot+used;rows=[]
    while cursor<end:
        length=core.word(cursor);stride=core.word(cursor+2)
        command=core.word(cursor+4)<<16|core.word(cursor+6);cursor+=8
        if length==65535:payload=b''
        else:
            assert not length&1 and cursor+length<=end,('Owned MD record exceeds slot',hex(cursor),length,used)
            payload=bytes(core.byte(cursor+i)for i in range(length));cursor+=length
        rows.append((length,stride,command,payload))
    assert cursor==end,('Unaligned owned MD stream',hex(slot),cursor,end)
    return rows
