"""Pre-expand native chunk flips for short VBlank terrain-row DMAs."""
import struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def main():
    text='BBZ_TileRows: dc.l '+','.join(f'BBZ_TileRows{n}' for n in range(1,6))+'\n'
    archive=''
    for level in range(1,6):
        zone='BBZ'+(str(level) if level>1 else '')
        blocks=list(struct.iter_unpack('>4H',(ROOT/f'map16/{zone}.bin').read_bytes()))
        chunks=(ROOT/f'map128/{zone}.bin').read_bytes()
        count=(len(chunks.rstrip(b'\0'))+127)//128
        output=bytearray()
        for start in range(0,count*128,128):
            tiles=[[0]*16 for _ in range(16)]
            for index,(word,) in enumerate(struct.iter_unpack('>H',chunks[start:start+128])):
                block=blocks[word&1023]
                for y in range(2):
                    for x in range(2):
                        tile=block[(1-y if word&0x800 else y)*2+(1-x if word&0x400 else x)]
                        tiles[index//8*2+y][index%8*2+x]=tile^((word&0xc00)<<1)
            output.extend(struct.pack('>256H',*(v for row in tiles for v in row)))
        path=f'artunc/BBZ Scenery/Tile Rows {level}.bin'
        (ROOT/path).write_bytes(output)
        archive+=f'BBZ_TileRows{level}: incbin "{path}"\n        even\n'
    (ROOT/'_inc/BBZ Tile Rows.asm').write_text(text)
    (ROOT/'_inc/BBZ Tile Row Archive.asm').write_text(archive)

if __name__=='__main__':main()
