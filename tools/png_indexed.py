"""Read palette-indexed PNGs without changing their color indices."""
from pathlib import Path
import struct
import zlib


def read(path):
    data=Path(path).read_bytes()
    assert data[:8]==b'\x89PNG\r\n\x1a\n'
    offset=8; compressed=bytearray(); colors=None; alpha=None
    while offset<len(data):
        n=struct.unpack_from('>I',data,offset)[0]
        tag=data[offset+4:offset+8];payload=data[offset+8:offset+8+n]
        assert zlib.crc32(tag+payload)&0xffffffff==struct.unpack_from('>I',data,offset+8+n)[0]
        if tag==b'IHDR':
            width,height,depth,kind,_,_,interlace=struct.unpack('>IIBBBBB',payload)
            assert (depth,kind,interlace)==(8,3,0), 'Expected an 8-bit indexed, non-interlaced PNG'
        elif tag==b'PLTE':colors=[tuple(payload[i:i+3]) for i in range(0,len(payload),3)]
        elif tag==b'tRNS':alpha=payload
        elif tag==b'IDAT':compressed.extend(payload)
        offset+=n+12
    assert colors and len(colors)<=256
    assert alpha and alpha[0]==0 and all(a==255 for a in alpha[1:]), 'Only index zero may be transparent'
    raw=zlib.decompress(compressed);previous=bytes(width);pixels=bytearray()
    assert len(raw)==height*(width+1)
    for y in range(height):
        kind=raw[y*(width+1)]; row=bytearray(raw[y*(width+1)+1:(y+1)*(width+1)])
        for x in range(width):
            a=row[x-1] if x else 0;b=previous[x];c=previous[x-1] if x else 0
            if kind==0:prediction=0
            elif kind==1:prediction=a
            elif kind==2:prediction=b
            elif kind==3:prediction=(a+b)//2
            else:
                assert kind==4
                p=a+b-c;distances=[abs(p-a),abs(p-b),abs(p-c)]
                prediction=[a,b,c][distances.index(min(distances))]
            row[x]=(row[x]+prediction)&255
        pixels.extend(row);previous=row
    assert max(pixels)<len(colors)
    return width,height,pixels,colors
