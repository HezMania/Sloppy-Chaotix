"""Import Sonic 2 player mappings/art into the engine's S1 mapping format."""
from pathlib import Path
import re
import struct
import sys
ROOT=Path(__file__).resolve().parents[1]

def word(data,offset): return struct.unpack_from('>H',data,offset)[0]
def frame(data,index):
    offset=word(data,index*2); count=word(data,offset)
    pieces=[]
    for j in range(count):
        p=offset+2+j*8; y,size,tile,_,x=struct.unpack_from('>BBHHh',data,p)
        assert -128<=x<=127
        pieces.append(struct.pack('>BBHB',y,size,tile,x&255))
    return bytes([count])+b''.join(pieces)
def table(frames):
    offsets=[];body=bytearray()
    for data in frames:
        offsets.append(len(frames)*2+len(body));body.extend(data)
        if len(body)&1:body.append(0)
    return struct.pack('>'+str(len(offsets))+'H',*offsets)+body

def main():
    source=Path(sys.argv[1]); out=ROOT/'artunc/Players';out.mkdir(exist_ok=True)
    custom_sonic=(out/'SonicSprite.png').exists()
    for character in ['Tails','Sonic']:
        if character=='Sonic' and custom_sonic:
            continue  # Keep the user's imported Sonic sheet and palette.
        mapping=(source/f'mappings/sprite/{character}.bin').read_bytes()
        dplc=(source/f'mappings/spriteDPLC/{character}.bin').read_bytes()
        art=(source/'art/uncompressed'/f"{character}'s art.bin").read_bytes()
        count=word(dplc,0)//2
        if character=='Tails':
            (out/'Tails Art.bin').write_bytes(art)
            (out/'Tails Mappings.bin').write_bytes(table([frame(mapping,i) for i in range(count)]))
            (out/'Tails DPLC.bin').write_bytes(dplc)
        else:
            frames=[];scripts=[];tiles=bytearray()
            for i in range(0x42,0x48):
                frames.append(frame(mapping,i));offset=word(dplc,i*2);n=word(dplc,offset)
                start=len(tiles)//32;total=0
                for j in range(n):
                    entry=word(dplc,offset+2+j*2);length=((entry>>12)+1)*32;src=(entry&4095)*32
                    tiles.extend(art[src:src+length]);total+=length//32
                assert total==16
                scripts.append(bytes([1])+struct.pack('>H',0xf000|start))
            (out/'Sonic Spindash Art.bin').write_bytes(tiles)
            (out/'Sonic Spindash Mappings.bin').write_bytes(table(frames))
            (out/'Sonic Spindash DPLC.bin').write_bytes(table(scripts))
    # Spindash dust uses seven original frames, packed into one 14-tile buffer.
    mapping=(source/'mappings/sprite/obj08.bin').read_bytes()
    dplc=(source/'mappings/spriteDPLC/obj08.bin').read_bytes()
    art=(source/'art/uncompressed/Splash and skid dust.bin').read_bytes()
    (out/'Spindash Dust Mappings.bin').write_bytes(table([frame(mapping,i) for i in range(10,17)]))
    scripts=[]
    tiles=bytearray()
    for i in range(10,17):
        offset=word(dplc,i*2)
        count=word(dplc,offset)
        entries=[]
        for j in range(count):
            entry=word(dplc,offset+2+j*2)
            length=((entry>>12)+1)*32
            start=len(tiles)//32
            src=(entry&4095)*32
            tiles.extend(art[src:src+length])
            entries.append((entry&0xf000)|start)
        scripts.append(struct.pack('>H',count)+struct.pack('>'+str(count)+'H',*entries))
    (out/'Spindash Dust DPLC.bin').write_bytes(table(scripts))
    (out/'Spindash Dust Art.bin').write_bytes(tiles)
    (ROOT/'artnem/Tails Life Counter.bin').write_bytes((source/'art/nemesis/Tails life counter.bin').read_bytes())
    # Preserve original animation byte streams; shared movement uses compatible IDs.
    text=(source/'s2.asm').read_text()
    a=text.index('TailsAniData:'); b=text.index('; Tails\' Tails pattern loading',a)
    section=text[a:b]
    section=re.sub(r'offsetTableEntry.w\s+(\w+)',r'dc.w \1-TailsAniData',section)
    section=section.replace('offsetTable','').replace('rev02even','even')
    (ROOT/'_anim/Tails.asm').write_text(section)
    if not custom_sonic:
        (out/'Sonic and Tails Palette.bin').write_bytes((source/'art/palettes/SonicAndTails.bin').read_bytes())
    print('Sonic 2 Tails art/mappings/animations and Sonic spindash frames imported')

if __name__=='__main__':main()
