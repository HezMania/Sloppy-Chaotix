"""Verify shared edits, isolated additions, and filtered normal/XOR stage uploads."""
import contextlib,ctypes as C,hashlib,io,json,os,struct,subprocess,sys,traceback
from pathlib import Path
from build_32x_sonic import nemesis
from import_botanic import nemesis_encode
from build_bbz_shared_terrain import main as compile_shared
from test_32x_sonic import address
import test_sound as emulator
ROOT=Path(__file__).resolve().parents[1]
SPEC=ROOT/'levels/bbz-shared-terrain.json'

def propagation():
    spec=json.loads(SPEC.read_text());stages=spec['levels'];sets=[]
    for stage in stages:
        sets.append({v[0]&2047 for v in struct.iter_unpack('>H',(ROOT/stage['blocks']).read_bytes())})
    animated={e['tile'] for s in stages for g in s['animations'] for e in g['tiles']}
    common=next(i for i in sorted(set.intersection(*sets)) if 0<i<748 and i not in animated)
    private=next(i-911 for i in sorted(sets[3]) if 911<=i<911+252 and i not in animated)
    original_files={ROOT/stages[0]['art'][0]:(ROOT/stages[0]['art'][0]).read_bytes(),ROOT/stages[3]['art'][2]:(ROOT/stages[3]['art'][2]).read_bytes()}
    protected=[p for folder in ('levels','objpos','collide','map128') for p in (ROOT/folder).glob('bbz*' if folder in ('levels','objpos') else 'BBZ*.bin') if p.is_file()]
    protected+=list((ROOT/'map16/BBZ').glob('*.bin'))
    fingerprints={p:hashlib.sha256(p.read_bytes()).digest() for p in protected}
    runtime=[ROOT/f'artunc/BBZ{n if n>1 else ""} Terrain.bin' for n in range(1,6)]
    baseline=[p.read_bytes() for p in runtime]
    try:
        for filename,tile,changed in ((ROOT/stages[0]['art'][0],common,set(range(5))),(ROOT/stages[3]['art'][2],private,{3})):
            raw=bytearray(nemesis(original_files[filename]));raw[tile*32]^=1
            filename.write_bytes(nemesis_encode(raw))
            with contextlib.redirect_stdout(io.StringIO()):compile_shared()
            actual={i for i,p in enumerate(runtime) if p.read_bytes()!=baseline[i]}
            assert actual==changed,('Shared edit propagation',filename.name,actual,changed)
            filename.write_bytes(original_files[filename])
            with contextlib.redirect_stdout(io.StringIO()):compile_shared()
            assert [p.read_bytes() for p in runtime]==baseline
        assert all(hashlib.sha256(p.read_bytes()).digest()==digest for p,digest in fingerprints.items()),'Consolidation modified layout, collision, placement or editable block data'
    finally:
        for p,data in original_files.items():p.write_bytes(data)
        with contextlib.redirect_stdout(io.StringIO()):compile_shared()
    return dict(common_edit_updates_all_five=True,level_four_addition_isolated=True,local_layouts_and_collisions_preserved=True)

def uploads(mode):
    rom=bytearray((ROOT/'sonic-engine.32x').read_bytes())
    table=address('BBZ_SharedArtSets')
    rows=[struct.unpack_from('>4I',rom,table+n*16) for n in range(5)]
    assert len({r[:2] for r in rows})==1 and rows[0][2:]==rows[1][2:]
    spec=json.loads(SPEC.read_text())
    for stage,row in zip(spec['levels'],rows):
        for path,offset in zip(stage['art'],row):
            data=(ROOT/path).read_bytes()
            assert rom[offset:offset+len(data)]==data
            assert rom.count(data)==1,('Shared source appears more than once in cartridge',path)
    if mode=='xor':
        spec=json.loads(SPEC.read_text());raw=bytes(nemesis((ROOT/spec['levels'][0]['art'][0]).read_bytes()))
        previous=0;delta=bytearray()
        for row, in struct.iter_unpack('>I',raw):delta.extend(struct.pack('>I',row^previous));previous=row
        packed=bytearray(nemesis_encode(delta));packed[0]|=128
        assert bytes(nemesis(packed))==raw
        destination=0x1f0000;assert len(packed)<0x10000
        rom[destination:destination+len(packed)]=packed
        table=address('BBZ_SharedArtSets')
        for act in range(5):struct.pack_into('>I',rom,table+act*16,destination)
        struct.pack_into('>H',rom,0x18e,sum(struct.unpack_from('>H',rom,p)[0] for p in range(0x200,len(rom),2))&65535)
    emulator.test_rom=lambda:bytes(rom)
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    core.dll.retro_serialize_size.restype=C.c_size_t;size=core.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
    def vram():
        assert core.dll.retro_serialize(buffer,size);raw=buffer.raw;p=12
        while p+5<size:
            kind,n=struct.unpack_from('<BI',raw,p);p+=5
            if kind==3:
                a=raw[p:p+n];result=bytearray(n);result[::2]=a[1::2];result[1::2]=a[::2];return result
            p+=n
        raise AssertionError('No native VRAM')
    scene=json.loads((ROOT/'artunc/BBZ Scenery/source-report.json').read_text());checked=0
    for level in range(1,6):
        core.word(0xfe10,0x200+level-1);core.word(0xfe02,1);core.run(480)
        zone='BBZ'+(str(level) if level>1 else '');expected=(ROOT/f'artunc/{zone} Terrain.bin').read_bytes();actual=vram()
        dynamic={tile for g in scene['levels'][str(level)] for _,target,count in g['runs'] for tile in range(target,target+count)}
        for tile in range(len(expected)//32):
            if tile in dynamic:continue
            assert actual[tile*32:tile*32+32]==expected[tile*32:tile*32+32],('Filtered shared tile upload',mode,level,tile)
            checked+=1
    return dict(levels=5,static_tile_bytes_checked=checked*32,xor_filter=mode=='xor')

if __name__=='__main__':
    try:
        if len(sys.argv)>1:print('REPORT '+json.dumps(uploads(sys.argv[1])),flush=True);os._exit(0)
        report=propagation()
        for mode in ('normal','xor'):
            result=subprocess.run([sys.executable,__file__,mode],cwd=ROOT,capture_output=True,text=True)
            assert result.returncode==0,result.stdout+result.stderr
            report[mode]=json.loads(next(s[7:] for s in result.stdout.splitlines() if s.startswith('REPORT ')))
        (ROOT/'32x/generated/test-bbz-shared-terrain.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(report,indent=2))
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
