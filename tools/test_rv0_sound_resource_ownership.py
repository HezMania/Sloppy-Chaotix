"""Prove fixed sound streams survive the explicitly owned terrain-code hole."""
import argparse, hashlib, json, re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BASE=0x60000
START,END=0x68C00,0x6F200

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--rom',type=Path)
    ap.add_argument('--listing',type=Path)
    ap.add_argument('--output',type=Path,default=ROOT/'32x/generated/test-rv0-sound-resource-ownership.json')
    a=ap.parse_args()
    original=(ROOT/'TEMPfolder/rv0-sound-original/rom.bin').read_bytes()
    source=(ROOT/'sound/s3k/generated/rom.bin').read_bytes()
    assert len(source)==len(original)==0x20000
    assert source==original,'Relocation changed original sound-container bytes'
    lo,hi=START-BASE,END-BASE
    assert source[lo:hi]==b'\xff'*(hi-lo),'Terrain ownership is not unused FF source padding'
    report=dict(passed=True,source_sound_bytes=len(source),original_sound_container_identical=True,
                allowed_native_overlay_physical=[START,END],allowed_native_overlay_CPU=[0x880000+START,0x880000+END],
                source_owned_hole_all_FF=True,source_sha256=hashlib.sha256(source).hexdigest(),
                audio_playback_not_established=True)
    if a.rom:
        assert a.listing,'A matching listing is required for a code-overlay ROM'
        image=a.rom.read_bytes();text=a.listing.read_text(errors='replace')
        def label(name):
            m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+name+r':',text,re.M)
            assert m,name
            value=int(m[1],16)
            return value-0x880000 if 0x880000<=value<0x900000 else value
        begin,finish=label('RV0_terrain_wrappers_Start'),label('RV0_terrain_wrappers_End')
        assert START<=begin<finish<=END,('Terrain code exceeds approved sound hole',hex(begin),hex(finish))
        sound=image[BASE:BASE+len(source)]
        assert len(sound)==len(source)
        assert sound[:lo]==source[:lo] and sound[hi:]==source[hi:],'Sound stream/sample bytes outside owned hole changed'
        assert image[START:begin]==b'\xff'*(begin-START)
        assert image[finish:END]==b'\xff'*(END-finish),'Code-hole trailing padding changed'
        report.update(rom=str(a.rom.resolve()),sha256=hashlib.sha256(image).hexdigest(),
                      terrain_code_physical=[begin,finish],terrain_code_bytes=finish-begin,
                      all_sound_stream_and_sample_bytes_unchanged=True,
                      changed_sound_bytes=sum(x!=y for x,y in zip(source,sound)))
    a.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))

if __name__=='__main__':main()
