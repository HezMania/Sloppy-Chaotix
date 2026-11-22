"""Add act 4/5 in unused title-card glyph tiles, keeping the 4 KB VRAM budget."""
from pathlib import Path
from build_32x_sonic import nemesis
from import_botanic import nemesis_encode

ROOT=Path(__file__).resolve().parents[1]

def main():
    data=bytearray(nemesis((ROOT/'artnem/Title Cards.bin').read_bytes()))
    def original(tile,x,y):
        value=data[(tile+x//8*3+y//8)*32+y%8*4+x%8//2]
        return value>>(0 if x&1 else 4)&15
    three={(x,y) for y in range(24) for x in range(16) if original(0x60,x,y)==15}
    four=set()
    for y in range(23):
        four.update((x,y) for x in range(9,14))
        if y<16:
            left=max(1,9-y//2)
            four.update((x,y) for x in range(left,min(left+4,10)))
        if 15<=y<=18:four.update((x,y) for x in range(1,14))
    five={(x,y) for x,y in three if y>=13}
    five.update((x,y) for y in range(4) for x in range(1,14))
    five.update((x,y) for y in range(4,10) for x in range(1,5))
    five.update((x,y) for y in range(9,13) for x in range(1,12))
    for face,top,bottom in ((four,0x14,0x22),(five,0x46,0x24)):
        shadow={(x+1,y+1) for x,y in face}-face
        for y in range(24):
            for x in range(0,16,2):
                values=[15 if (xx,y) in face else 1 if (xx,y) in shadow else 0 for xx in (x,x+1)]
                tile=(top+(x//8)*2+y//8) if y<16 else bottom+x//8
                data[tile*32+y%8*4+x%8//2]=values[0]<<4|values[1]
    (ROOT/'artnem/Title Cards BBZ.bin').write_bytes(nemesis_encode(data))

if __name__=='__main__':main()
