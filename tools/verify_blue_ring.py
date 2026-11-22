"""Selected build/resources checks for exact supplied HUD and ring pixels."""
import hashlib,json,os,re,struct
from pathlib import Path
from build_title_art import png_pixels
from signpost_art import decode_common
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'

def main():
    rom=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();listing=(OUT/'sh2.lst').read_text()
    def lab(n):
        line=re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)
        equate=re.match(r'^[0-9A-F]+\s+=([0-9A-F]+)',line[0])
        return int(equate[1]if equate else line[1],16)
    read=lambda name,n:rom[0xa0000+lab(name)-0x6000000:0xa0000+lab(name)-0x6000000+n]
    pal=struct.unpack('>256H',read('BGPalette',512))
    color=lambda p:None if not p[3]else 0x8000|sum(((v*31+127)//255)<<s for v,s in zip(p[:3],(0,5,10)))
    image=png_pixels(ROOT/'artunc/Objects32X/Blue Rings HUD.png',alpha=True)[2];checks=0
    for cell in range(6):
        offset,height=struct.unpack_from('>HH',read('HudGlyphs',49*4),(43+cell)*4);assert height==16
        raw=read('HudGlyphPixels',offset+128)[offset:]
        for y in range(16):
            for x in range(8):
                slot=raw[y*8+x]
                assert (pal[slot]if slot else None)==color(image[y][cell*8+x])
                checks+=1
    report=json.loads((OUT/'object-frame-report.json').read_text())
    image=png_pixels(ROOT/'artunc/Objects32X/Recoverable Ring.png',alpha=True)[2]
    for model,(x,w)in zip((46,47,48,49,77,78),((0,24),(24,24),(48,24),(72,24),(96,12),(108,12))):
        result=[[None]*w for _ in range(24)]
        table=read('ObjectModels',(model+1)*4);ptr=struct.unpack_from('>I',table,model*4)[0]
        header=rom[0xa0000+ptr-0x6000000:0xa0000+ptr-0x6000000+20]
        assert struct.unpack_from('>H',header)[0]==1
        px,py,primitive,flags=struct.unpack_from('>hhhh',header,12)
        descriptor=read('ObjectPrimitives',(primitive+1)*8)
        source,width,height=struct.unpack_from('>IHH',descriptor,primitive*8)
        assert source&3==2
        offset=0xa0000+(source&~3)-0x6000000
        raw=decode_common(rom[offset:],width*height)
        for v in range(height):
            for u in range(width):
                slot=raw[v*width+(width-1-u if flags&1 else u)]
                result[py+12+v][px+w//2+u]=pal[slot]if slot else None
        assert result==[[color(p)for p in row[x:x+w]]for row in image],model
        checks+=w*24
    assert lab('CommonRLEPixels')==lab('BGTexture')+46080
    assert len((OUT/'ttz-texture.bin').read_bytes())==46080
    assert lab('CommonRLEPixels')+1920<=lab('HudOffsets')
    shader_size=len((OUT/'sh2.bin').read_bytes());assert shader_size<=0x3f200
    assert lab('HudBootDataEnd')<=0x6000800
    assert len(rom)==0x400000
    assert int.from_bytes(rom[0x18e:0x190],'big')==sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535
    result=dict(passed=True,source_pixel_checks=checks,supplied_ring_views=6,supplied_hud_cells=6,sh2_bytes=shader_size,sh2_limit=0x3f200,legacy_buffer_bytes_reused=1920,per_frame_cartridge_artwork_bytes=0,rom_sha256=hashlib.sha256(rom).hexdigest())
    (OUT/'blue-ring-resource-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))

if __name__=='__main__':main()
