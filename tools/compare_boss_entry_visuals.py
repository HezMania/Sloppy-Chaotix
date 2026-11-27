"""Capture unmodified boss entry at matching full presentation tickets."""
import ctypes as C,hashlib,json,os,re,struct,sys
from pathlib import Path
import test_sound as em
from test_32x_sonic import wait_mapped_title,pixels
from test_level_entry import request_stage
ROOT=Path(__file__).resolve().parents[1]

def main(enc,label):
    rom=Path(os.environ['ENGINE_TEST_ROM']);image=rom.read_bytes();em.test_rom=lambda:image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);wait_mapped_title(c);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    request_stage(c,{3:0x304,7:0x800}[enc],encounter=enc)
    def lng(a):return c.word(a)<<16|c.word(a+2)
    rows=[]
    for ticket in(120,240):
        for video in range(3000):
            if c.word(0xf5aa)==0x4250 and c.word(0x7ba4)==ticket:break
            c.run(1)
        else:raise AssertionError(('No matching presentation',enc,ticket,c.word(0x7ba4)))
        stem=ROOT/f'TEMPfolder/visual-{label}-boss{enc}-ticket{ticket}'
        c.save_frame(str(stem.with_suffix('.png')))
        frame=pixels(c);flat=[p for row in frame for p in row]
        from collections import Counter
        colors=Counter(flat)
        c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n)
        state=b.raw;at=12;ram=None
        while at+5<len(state):
            k,size=struct.unpack_from('<BI',state,at);at+=5
            if not size:break
            if k==36:
                raw=state[at:at+size];ram=bytearray(size);ram[::2]=raw[1::2];ram[1::2]=raw[::2]
            at+=size
        assert ram is not None
        listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
        def sh(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
        bg=sh('BGPalette');bank=bytes(ram[bg:bg+64576]);stem.with_suffix('.bank').write_bytes(bank)
        actors=bytes(c.byte(a)for a in range(0xd940,0xf500));work=bytes(c.byte(a)for a in range(0x9e80,0x9f00))
        stem.with_suffix('.actors').write_bytes(actors);stem.with_suffix('.work').write_bytes(work)
        row=dict(encounter=enc,ticket=ticket,epoch=c.word(0x7ba6),native_frame=c.word(0xfe04),presented=lng(0x7bb4),
                 stage=c.word(0xfe10),camera=[c.word(0xf700),c.word(0xf704)],fault=c.word(0x7bac),
                 bank_sha256=hashlib.sha256(bank).hexdigest(),bank_without_palette_sha256=hashlib.sha256(bank[512:]).hexdigest(),
                 work_sha256=hashlib.sha256(work).hexdigest(),top_colors=colors.most_common(16),screenshot=str(stem.with_suffix('.png')))
        rows.append(row)
    report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),mode=1,entry_request='native callback',no_gameplay_or_render_patches=True,
                no_health_or_phase_edits=True,rows=rows,scope='PicoDrive matched-ticket visual comparison; not a timing result')
    (ROOT/f'TEMPfolder/visual-{label}-boss{enc}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
    os._exit(0)

if __name__=='__main__':main(int(sys.argv[1]),sys.argv[2])
