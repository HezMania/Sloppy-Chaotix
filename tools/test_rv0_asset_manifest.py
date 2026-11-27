"""Independent final-ROM resource placement/opaque-byte and relocation-bound audit."""
import argparse,hashlib,json,zlib,re
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--manifest',type=Path,required=True)
    ap.add_argument('--stage',type=Path,required=True)
    ap.add_argument('--rom',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    a=ap.parse_args();m=json.loads(a.manifest.read_text());source=a.stage.read_bytes()[:0x400000];rom=a.rom.read_bytes()
    assert len(source)==len(rom)==0x400000
    sha=hashlib.sha256(rom).hexdigest()
    if m.get('rom_sha256'):assert sha==m['rom_sha256']
    listing=a.stage.with_suffix('.lst').read_text(errors='replace')
    root=Path(__file__).resolve().parents[1]
    incbins={int(x,16):(root/name.replace('\\','/')).stat().st_size for x,name in re.findall(r'^([0-9A-F]{8})[^\n]*?\bincbin\s+["\']([^"\']+)["\']',listing,re.M|re.I)}
    changes=m.get('pointer_relocations',[]);excluded=set()
    padding=[]
    for start,end in re.findall(r'^([0-9A-F]{8})[^\n]*?\bdcb\.b\s+\$([0-9A-F]+)-\*',listing,re.M|re.I):
        start,end=int(start,16),int(end,16)
        if 0<=start<=end<=0x400000:padding.append((start,end))
    for c in changes:
        old,new,n=c['stage'],c['final'],c['bytes']
        assert n in (2,4) and c['expression'] and 0<=old<=0x400000-n and 0<=new<=0x400000-n,c
        excluded.update(range(old,old+n))
    records=m['records'];results=[];prefixes=bounded=0
    for r in records:
        old,size=r['old'],r['size'];new=r.get('new',old)
        if 'BossMusicROM'in r['names']:
            bank=(root/'sound/s3k/generated/bossmusic.bin').read_bytes()
            assert source[old:old+len(bank)]==bank and rom[0x58000:0x58000+len(bank)]==bank,'Boss sound-bank relocation differs'
            results.append(dict(name='BossMusicROM',old=old,new=0x58000,size=len(bank),opaque_crc32=f'{zlib.crc32(bank):08x}'))
            continue
        # An atom's next-label extent may include reclaimed ORG/DCB padding.
        # The incbin file itself supplies an independent exact opaque extent.
        size=min(size,incbins.get(old,size))
        assert 0<=old<=len(source)-size and 0<=new<=len(rom)-size,r
        # Only hot/moved records have new locations; retained far opaque records
        # must also survive verbatim outside declared pointer-metadata bytes.
        omit={p-old for p in excluded if old<=p<old+size}
        for lo,hi in padding:omit.update(range(max(old,lo)-old,min(old+size,hi)-old))
        expected=source[old:old+size];actual=rom[new:new+size]
        assert all(x==y or i in omit for i,(x,y)in enumerate(zip(expected,actual))),('Opaque asset mismatch',r['names'],hex(old),hex(new))
        if r.get('hot'):
            assert r['CPU']==0x880000+new and new+size<=0x57000,r
        elif 'new'in r:
            prefix=r.get('prefix',0);start=new-prefix
            assert start//0x20000==(new+size-1)//0x20000,('MD DMA128KB crossing',r['names'])
            assert start//0x100000==(new+size-1)//0x100000,('Compressed1MB crossing',r['names'])
            bounded+=1
            if prefix:
                assert prefix==8 and rom[new-6:new]==bytes.fromhex('FFFF00000000'),('Object reverse sentinel',r['names'])
                assert rom[new-8:new-6]==b'\xff\xff',('Object prefix alignment padding',r['names'])
                prefixes+=1
        expected_opaque=bytes(x for i,x in enumerate(expected)if i not in omit)
        actual_opaque=bytes(x for i,x in enumerate(actual)if i not in omit)
        results.append(dict(name=r['names'][0],old=old,new=new,size=size,excluded_metadata_bytes=len(omit),opaque_crc32=f'{zlib.crc32(actual_opaque):08x}'))
        assert zlib.crc32(expected_opaque)==zlib.crc32(actual_opaque)
    assert rom[0x57000:0x58000]==b'\xff'*0x1000
    report=dict(passed=True,sha256=sha,stage_sha256=hashlib.sha256(source).hexdigest(),records=len(results),
                bounded_moved_records=bounded,object_prefixes=prefixes,pointer_relocation_entries=len(changes),
                excluded_pointer_metadata_bytes=len(excluded),explicit_source_padding_ranges=padding,all_other_asset_bytes_exact=True,
                diagnostic_reservation_FF=True,rows=results,scope='Resource/build audit only; no gameplay, audio or NTSC claim')
    a.output.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='rows'}))

if __name__=='__main__':main()
