"""Selected life-strip resource checks against original, alpha-bearing PNGs."""
import hashlib,json,os,re,struct
from pathlib import Path
from build_title_art import png_pixels

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'
NAMES=['Sonic','Tails','Knuckles','Mighty','Vector','Charmy','Espio']

def source(species):
    w,h,p=png_pixels(ROOT/'artunc/Players/LifeIcons'/(NAMES[species]+'.png'),alpha=True)
    assert (w,h)==(64,16)
    return [[None if not v[3] else 0x8000|sum(((c*31+127)//255)<<s for c,s in zip(v[:3],(0,5,10)))for v in row]for row in p]

def main():
    rom=Path(os.environ['ENGINE_TEST_ROM']).read_bytes()
    native=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
    sh2=(OUT/'sh2.lst').read_text()
    lab=lambda n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',sh2,re.M)[1],16)
    table=int(re.search(r'^([0-9A-F]{8})[^\n]*\bClonePaletteProfileTable:',native,re.M)[1],16)
    report=json.loads((OUT/'clone-palettes.json').read_text())
    checks=0
    for profile in report['profiles']:
        ptr=struct.unpack_from('>I',rom,table+(profile['leader']*8+profile['choice'])*4)[0]
        rows=[]
        while struct.unpack_from('>I',rom,ptr)[0]:
            dest,src,count=struct.unpack_from('>III',rom,ptr);ptr+=12
            assert 0x6000000<=dest<0x603f200
            if count<0x80000000:
                assert dest+count*4<=0x603f200
                rows.append((dest,rom[src-0x2000000:src-0x2000000+count*4]))
        rows=dict(rows);pal=profile['palette_values']
        for species,tag in zip(profile['ids'],profile['tags']):
            if species<3:continue
            original=source(species)
            label=rows[lab('HudPixels')+7040+tag*1408]
            glyphs=rows[lab('HudGlyphPixels')+3072+tag*128]+rows[lab('HudGlyphPixels')+3328+tag*64]
            for align in (0,1):
                for y,row in enumerate(original):
                    for x,color in enumerate(row):
                        slot=label[(align*16+y)*44+align+x]if x<40 else glyphs[(x-40)//8*64+y*8+(x-40)%8]if y<8 else 0
                        assert (pal[slot]if slot else None)==color,(NAMES[species],profile['ids'],x,y,align,slot,color)
                        checks+=1
            assert set(label)|set(glyphs)<=set(profile['hud_fixed_indices'])
    shader=(OUT/'sh2.bin').read_bytes()
    assert len(shader)<=0x3f200 and lab('HudBootDataEnd')<=0x6000800
    assert all(not shader[lab('HudGlyphPixels')-0x6000000+3328+i]for i in range(128))
    # Cartridge-only profile atoms cannot overlap older bank records.
    used=json.loads((OUT/'knuckles-bank.json').read_text())['rom_storage']
    for s in report['rom_storage'][2:]:
        for start,length in used:
            start+=0xa0000
            assert s['start']+s['used']<=start or start+length<=s['start']
    result=dict(passed=True,profiles=len(report['profiles']),source_pixel_checks=checks,sh2_bytes=len(shader),sh2_limit=0x3f200,additional_resident_hud_bytes=128,per_frame_cartridge_artwork_bytes=0,rom_sha256=hashlib.sha256(rom).hexdigest())
    (OUT/'life-icon-resource-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))

if __name__=='__main__':main()
