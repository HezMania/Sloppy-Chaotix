"""Extract original Chaotix sprite spans from a PicoDrive reference snapshot.

The reference ROM's own SH2 code decompresses its object banks. Only the
snapshot is read here. Span layout is documented by ChaotixRecompiled's
SPRITES_32X.md. No reference files are modified.
"""
from pathlib import Path
import json,re,struct,sys
from export_sonic_sprites import png
ROOT=Path(__file__).resolve().parents[1]

def extract(state,reference,banks=(18,20,27,35,37)):
    chunks={};cursor=12
    while cursor+5<len(state):
        kind,size=struct.unpack_from('<BI',state,cursor);cursor+=5
        if not size:break
        chunks[kind]=state[cursor:cursor+size];cursor+=size
    raw=chunks[36];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2]
    rom=(reference/'out/chaotix.32x').read_bytes()
    palette=[((v&31)*255//31,(v>>5&31)*255//31,(v>>10&31)*255//31) for (v,) in struct.iter_unpack('<H',chunks[38])]
    def read(address,n):
        if address>>24==6:return ram[address&0x3ffff:(address&0x3ffff)+n]
        assert address>>24==2,hex(address)
        return rom[address&0x3fffff:(address&0x3fffff)+n]
    output={}
    for bank in banks:
        table=struct.unpack_from('>I',ram,0x3614+bank*4)[0]
        asm=(reference/f'src/mars/sprites/{bank:03}.asm').read_text()
        count=len(re.findall(r'dc.l\s+(?:\.Frame\d+|\$FFFFFFFF)',asm.split('.Frame000:')[0]))
        frames=[]
        for index in range(count):
            address=int.from_bytes(read(table+index*4,4),'big')
            if address in (0,0xffffffff):
                frames.append(dict(x=0,y=0,width=0,height=0,pixels=''));continue
            x0,x1,top,bottom=struct.unpack('>4h',read(address,8));y0,y1=top//256,bottom//256
            width,height=x1-x0,y1-y0+1
            assert 0<width<=256 and 0<height<=256,(bank,index,width,height)
            pixels=bytearray(width*height);address+=8
            for _ in range(4096):
                xs,xe,y=struct.unpack('>bbh',read(address,4));address+=4
                if xs==xe:break
                assert x0<=xs<xe<=x1 and y0<=y//256<=y1,(bank,index,xs,xe,y)
                row=read(address,xe-xs);address+=xe-xs
                start=(y//256-y0)*width+xs-x0;pixels[start:start+len(row)]=row
            frames.append(dict(x=x0,y=y0,width=width,height=height,pixels=pixels.hex()))
        output[str(bank)]=frames
    def compound(address,bank):
        offset=address-(0x880000 if address<0x900000 else 0x700000)
        pieces=[]
        for n in range(128):
            y,x,frame,flags=struct.unpack_from('>bbBB',rom,offset+n*4)
            pieces.append([bank,frame,x,y,flags&7])
            if flags&128:return pieces
        raise ValueError('Unterminated compound sprite')
    compounds={
        'gate':compound(0x9d9228,37),
        'wall':compound(0x8989c0,37),
        'wall_fade':compound(0x8989c8,37),
        'fly0':compound(0x895598,20),
        'fly1':compound(0x8955a0,20),
        'fly2':compound(0x8955a8,20),
    }
    for index in range(25):
        pointer=struct.unpack_from('>I',rom,0x8a49aa-0x880000+index*4)[0]
        compounds[f'punch{index}']=compound(pointer,20)
    return dict(palette=palette,banks=output,compounds=compounds)

if __name__=='__main__':
    data=extract(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]))
    target=ROOT/'artunc/BBZ Chaotix';target.mkdir(exist_ok=True)
    (target/'sprites.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
    for bank,frames in data['banks'].items():
        width=160*8;height=160*((len(frames)+7)//8);rgba=bytearray(width*height*4)
        for index,frame in enumerate(frames):
            pixels=bytes.fromhex(frame['pixels'])
            for y in range(frame['height']):
                for x in range(frame['width']):
                    color=pixels[y*frame['width']+x]
                    if not color:continue
                    px=index%8*160+80+frame['x']+x;py=index//8*160+80+frame['y']+y
                    if 0<=px<width and 0<=py<height:rgba[(py*width+px)*4:(py*width+px)*4+4]=bytes((*data['palette'][color],255))
        png(target/f'Bank {bank}.png',width,height,rgba)
    print('Exported',sum(map(len,data['banks'].values())),'original frames')
