"""Independent expanded-table and canvas proof for data-only AA/SSZ funding."""
from pathlib import Path
import json,struct
R=Path(__file__).resolve().parents[1];G=R/'32x/generated';OLD=R/'TEMPfolder/ssz-offload-funding-source-control'
def main():
    old=(OLD/'boss-aa-row-limits.bin').read_bytes();new=(G/'boss-aa-row-limits.bin').read_bytes();report=json.loads((G/'boss-aa-render-source.json').read_text());rows=0
    for i,f in enumerate(report['frames'].values()):
        a=struct.unpack_from('>I',old,i*4)[0];b=struct.unpack_from('>I',new,i*4)[0];n=f['height']*4
        assert b>=len(report['frames'])*4 and b+n<=len(new)
        assert old[a:a+n]==new[b:b+n];rows+=f['height']
    oldbank=(OLD/'boss-ssz-object-bank.bin').read_bytes();bank=(G/'boss-ssz-object-bank.bin').read_bytes();before=json.loads((OLD/'boss-ssz-render-source.json').read_text());after=json.loads((G/'boss-ssz-render-source.json').read_text());mono_rows=0;saved=0
    for key,f in before['frames'].items():
        if not f.get('mono_runs'):continue
        nf=after['frames'][key];a=before['pixel_base']+f['offset'];b=after['pixel_base']+nf['offset'];la=struct.unpack_from('>H',oldbank,a)[0];lb=struct.unpack_from('>H',bank,b)[0];saved+=la-lb
        assert (f['width'],f['height'],f['x'],f['y'])==(nf['width'],nf['height'],nf['x'],nf['y'])
        assert oldbank[a+2]==bank[b+2]
        for y in range(f['height']):
            oa=struct.unpack_from('>H',oldbank,a+4+2*y)[0];ob=struct.unpack_from('>H',bank,b+4+2*y)[0];n=oldbank[a+oa]*2+1
            assert 4+2*f['height']<=ob and ob+n<=lb
            assert oldbank[a+oa:a+oa+n]==bank[b+ob:b+ob+n];mono_rows+=1
    out=dict(passed=True,aa_models=len(report['frames']),aa_expanded_rows=rows,aa_saved=len(old)-len(new),ssz_mono_rows=mono_rows,ssz_prefix_saved=saved,original_canvas_unchanged=True,format_unchanged=True,gameplay_or_speed_proof=False)
    print(json.dumps(out));(G/'test-boss-immutable-tables.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
