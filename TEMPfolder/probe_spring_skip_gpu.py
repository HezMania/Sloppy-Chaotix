import sys,os,re,struct,json
from pathlib import Path
R=Path.cwd();name=sys.argv[1];T=R/'TEMPfolder/spring-gpu-diag';T.mkdir(exist_ok=True);rom=bytearray((R/'TEMPfolder/spring2-release6.32x').read_bytes());txt=(R/'TEMPfolder/spring2-release6-sh2.lst').read_text();pc=int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',txt,re.M)[1],16);rom[0xa0000+(pc&0x3ffff):0xa0004+(pc&0x3ffff)]=bytes.fromhex('000b0009');path=T/(name+'.32x');struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);path.write_bytes(rom);os.environ.update(ENGINE_TEST_ROM=str(path),ENGINE_TEST_LISTING=str(R/'TEMPfolder/spring2-release6.lst'),ENGINE_TEST_SH2_LISTING=str(R/'TEMPfolder/spring2-release6-sh2.lst'));sys.path.insert(0,str(R/'tools'));import test_spring2_busy as t
try:t.scenario('auto',0,3,'launch')
except AssertionError:pass
r=json.loads((R/'32x/generated/test-spring2-busy-auto-0-3-launch.json').read_text());(T/(name+'.json')).write_text(json.dumps(r));print(name,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],r['submitted_both_visible'],r['decoded_both_visible'],flush=True);os._exit(0)
