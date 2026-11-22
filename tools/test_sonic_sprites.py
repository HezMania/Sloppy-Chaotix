"""Verify every compiled Sonic frame against the editable master PNG."""
from pathlib import Path
import struct
import png_indexed
from export_sonic_sprites import render
from test_sound import ROOT,address


def main():
    width,height,pixels,colors=png_indexed.read(ROOT/'artunc/Players/SonicSprite.png')
    rom=(ROOT/'s1built.bin').read_bytes()
    cell=0
    for mapping,dplc,art,count in [('Map_Sonic','SonicDynPLC','artunc/Sonic.bin',88),
                                 ('Map_SonicSpin','SpinDynPLC','artunc/Players/Sonic Spindash Art.bin',6)]:
        native=(ROOT/art).read_bytes()
        label='Art_Sonic' if count==88 else 'Art_SonicSpin'
        assert rom[address(label):address(label)+len(native)]==native
        for index in range(count):
            actual,_,_=render(rom[address(mapping):],rom[address(dplc):],native,index)
            x=cell%16*64;y=cell//16*64
            expected=b''.join(pixels[(y+row)*width+x:(y+row)*width+x+64] for row in range(64))
            assert actual==expected, f'Sheet cell {cell}: compiled sprite differs'
            cell+=1
    cram=[]
    for color in colors:
        r,g,b=((value*7+127)//255 for value in color)
        cram.append((r<<1)|(g<<5)|(b<<9))
    expected=struct.pack('>16H',*cram)
    for label in ('Pal_Sonic','Player_Palette'):
        assert rom[address(label):address(label)+32]==expected,label
    print('All 94 compiled frames match the edited PNG exactly; both runtime palettes match its hardware conversion')


if __name__=='__main__':main()
