"""Link a source-derived RV0 fixed-code cartridge; never writes the published ROM."""
from pathlib import Path
import argparse,json,hashlib,struct,shutil,re
import build_32x_rv0_layout as layout
import rv0_assets as assets
ROOT=layout.ROOT

def run(stem,preview=False,refresh_archives=False):
    # Canonical source staging is regenerated, not copied from an old ROM.
    if refresh_archives:
        import subprocess
        assets.stage(discover=True)
        subprocess.run(['python','tools/build_cb_archive_packing.py','--listing','TEMPfolder/rv0-assets-discovery.lst','--high-start',hex(assets.CB_HIGH_START)],cwd=ROOT,check=True)
    image,listing,oldsymbols,labels=assets.stage()
    expressions=json.loads((ROOT/'TEMPfolder/rv0-asset-equates.json').read_text())
    probe=ROOT/'TEMPfolder/rv0-link-probe'
    layout.generate(probe,asset_symbols=oldsymbols,preview=preview)
    _,probe_listing=assets.assemble(probe);native=assets.syms(probe_listing);codeend=native['RV0_PhysicalCodeEnd']
    final_listing='';plan=None
    for iteration in range(4):
        plan=assets.plan(image,listing,oldsymbols,labels,codeend)
        values=assets.linked_symbols(oldsymbols,labels,plan,native);assets.update_equates(values,expressions)
        blob=bytearray(b'\xff'*(plan['hot_end']-codeend))
        for r in plan['hot']:
            offset=r['new']-codeend;blob[offset:offset+r['size']]=image[r['old']:r['old']+r['size']]
        hot=Path(str(stem)+'-hot.bin');hot.write_bytes(blob)
        layout.generate(stem,asset_symbols=values,hot_blob=hot,preview=preview)
        fixed,final_listing=assets.assemble(stem);native=assets.syms(final_listing)
        if native['RV0_PhysicalCodeEnd']==codeend:break
        codeend=native['RV0_PhysicalCodeEnd']
    else:raise RuntimeError('RV0 fixed layout failed to converge')
    values=assets.linked_symbols(oldsymbols,labels,plan,native);assets.update_equates(values,expressions)
    relocated,changes=assets.relocate(image,listing,oldsymbols,values,plan)
    final=bytearray(relocated)
    # Retired native/audio regions are free; remove stale originals before reuse.
    config=json.loads((ROOT/'32x/rv0-preserved-origins.json').read_text())
    clear=[(0x80000,0x88c00),(0x8f200,0x9f0b8),(0x1172aa,0x1181d6),(0x154700,0x15b100),(0x1bb58c,0x1bc486),(config['CTTZ_VariantOffsetImpl'],config['CTTZ_SharedArt']),(0x3a0000,assets.CB_HIGH_START),(config['World_LaunchWaitImpl'],0x3d3b00),(0x3f8000,0x3f8000+((ROOT/'sound/s3k/generated/bossmusic.bin').stat().st_size+1&~1))]
    clear +=[(r['old'],r['end'])for r in plan['hot']+plan['moved']if r['old']>=0x80000]
    for a,b in clear:final[a:b]=b'\xff'*(b-a)
    final[:0x80000]=fixed
    for r in plan['hot']+plan['moved']:
        at=r['new'];data=relocated[r['old']:r['old']+r['size']]
        if r.get('prefix'):final[at-6:at]=bytes.fromhex('FFFF00000000')
        final[at:at+len(data)]=data
    assert len(final)==0x400000 and final[0x57000:0x58000]==b'\xff'*0x1000
    checksum=sum(struct.unpack('>'+str((len(final)-0x200)//2)+'H',final[0x200:]))&65535
    struct.pack_into('>H',final,0x18e,checksum);struct.pack_into('>I',final,0x1a4,0x3fffff)
    stem.with_suffix('.32x').write_bytes(final)
    shutil.copyfile(ROOT/'32x/generated/sh2.lst',str(stem)+'-sh2.lst')
    stagefile=Path(str(stem)+'-assets.bin');stagefile.write_bytes(image);stagefile.with_suffix('.lst').write_text(listing,encoding='utf-8')
    plan.update(asset_stage=str(stagefile.relative_to(ROOT)),rom_sha256=hashlib.sha256(final).hexdigest(),source_derived=True,no_baseline_ROM_binary=True,fixed_code_end=codeend,diagnostic_physical=[0x57000,0x58000],diagnostic_CPU=[0x8d7000,0x8d8000],pointer_relocations=changes,build_only_not_gameplay_validated=True)
    Path(str(stem)+'-manifest.json').write_text(json.dumps(plan,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:plan[k]for k in ['rom_sha256','fixed_code_end','hot_end','free_bytes','source_derived']}))
    return plan

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--preview',action='store_true');ap.add_argument('--refresh-archives',action='store_true');ap.add_argument('--stem',type=Path,default=ROOT/'TEMPfolder/boss-rv0-fixed-base');a=ap.parse_args();run(a.stem.resolve(),a.preview,a.refresh_archives)
if __name__=='__main__':main()
