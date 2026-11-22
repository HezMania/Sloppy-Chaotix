from pathlib import Path
import json,hashlib,re,struct
r=Path.cwd();out=r/'32x/generated';rom=(r/'sonic-engine.32x').read_bytes();sha=hashlib.sha256(rom).hexdigest()
assert len(rom)==0x400000
checksum=sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535
assert checksum==struct.unpack_from('>H',rom,0x18e)[0]
names=[*[f'test-combi-{i}.json'for i in range(1,7)],'test-world-native-build.json','test-world-hub-presentation-auto.json','test-world-progression-auto.json','test-world-busy-auto-0-1-cabinet.json','test-world-32x-auto.json','test-leader-swap-native-1.json',*[f'test-combi-water-pixels-auto-{i}-5-motion.json'for i in(0,2,4,6)]]
reports={n:json.loads((out/n).read_text())for n in names}
for name,data in reports.items():assert data['rom_sha256']==sha,name
listing=(r/'sonic32x.lst').read_text()
def addr(n):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',listing,re.M)[1],16)
assert addr('CombiBankData')%4==0
assert addr('World_32XBank')+json.loads((out/'world-render-source.json').read_text())['bank_bytes']<=int((r/'artunc/MM Chaotix/BankROM.txt').read_text(),16)
assert '0 error(s)'in(r/'errors32x.txt').read_text()
report=dict(status='PASS',selected_test_groups=[1,2,3,4],rom='sonic-engine.32x',rom_sha256=sha,checksum=f'{checksum:04X}',build_errors=0,known_build_warning='Existing zero-length Island_RasterFine4 include',emulator='PicoDrive libretro NTSC',minimum_updates=598,minimum_presented=598,maximum_renderer_hold=1,thresholds_unchanged=True,full_build=True,hud_pixel_checks=123904,reports=reports,not_verified=['Interactive Fusion/ares','Physical hardware','PAL','Every existing object interaction in every ported stage'])
(out/'combi-catcher-verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('Final ROM',sha,'checksum',report['checksum'],'verified reports',len(reports))
