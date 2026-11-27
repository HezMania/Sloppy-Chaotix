"""Publish the reviewed music/stars ROM with explicit failed timing results."""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TEMP=ROOT/'TEMPfolder'

def main():
 candidate=TEMP/'super-stars-release.32x'
 sha=hashlib.sha256(candidate.read_bytes()).hexdigest()
 def read(name,passed=False):
  data=json.loads((ROOT/name).read_text())
  assert data.get('rom_sha256',data.get('sha256'))==sha,(name,'Different candidate')
  if passed:assert data['passed'],name
  return data
 suites={s:read(f'TEMPfolder/super-stars-suite-{s}.json',s!='timing')for s in ('resources','visuals','gameplay','timing')}
 resources=read('TEMPfolder/super-stars-release-resource-proof.json',True)
 music=read('sound/s3k/generated/test-super-music.json',True)
 stars=[read(f'TEMPfolder/super-stars-{c}-{s}.json',True)for c in (1,2)for s in ('200','501')]
 menu=read('32x/generated/super-stars-release-boss-menu.json')
 assert len(menu['cases'])==28 and all(c['passed']for c in menu['cases'])
 bosses=read('32x/generated/super-stars-release-boss-timing.json')
 assert len(bosses['cases'])==14 and bosses['thresholds_unchanged']
 gameplay=read('TEMPfolder/super-gameplay.json',True)
 timing=[]
 for case in suites['timing']['cases']:
  stage,time,kind,*choice=case['args'];choice=choice[0]if choice else 1
  suffix=''if choice==1 else '-choice'+str(choice)
  result=read(f'TEMPfolder/super-ntsc-{stage}-{time}-{kind}{suffix}.json')
  assert result['passed']==case['passed']
  timing.append(result)
 failures=[r for r in timing if not r['passed']]
 assert len(timing)==33 and len(failures)==2
 assert all(r['kind']=='stars-slope'for r in failures)
 passing=[r for r in timing if r['passed']]
 report=dict(rom_sha256=sha,features=['original Sonic 2 Super music','original 32X-rendered Super stars','seven main-ROM boss menu entries'],
  all_selected_tests_passed=False,build_resources_passed=True,music_passed=True,star_visual_cases=stars,
  visual_regression_cases=len(suites['visuals']['cases']),gameplay_checks=gameplay['checks'],boss_menu_cases=28,
  NTSC=dict(thresholds_unchanged=True,minimum_updates=598,minimum_presentations=598,maximum_hold=1,
    super_windows=len(timing),super_windows_passed=len(passing),passing_minimum_updates=min(r['gameplay_updates']for r in passing),
    passing_minimum_presentations=min(r['physical_presentations']for r in passing),passing_maximum_hold=max(r['longest_hold']for r in passing),
    failed_super_windows=failures,boss_windows=14,boss_windows_passed=sum(r['passed']for r in bosses['cases']),
    failed_boss_windows=[dict(encounter=r['encounter'],busy=bool(r['ring_loss_bursts']),updates=r['gameplay_updates'],presentations=r['framebuffer_bank_switches'],maximum_hold=r['longest_renderer_hold'])for r in bosses['cases']if not r['passed']]),
  limits=['Existing high-speed ring-burst slowdown reproduces on the pre-port ROM; see super-stars-ring-diagnostics.json.',
    'Boss timing failures remain; menu/render checks are not a claim of full-speed boss gameplay.',
    'Runtime checks used PicoDrive NTSC; Fusion, ares and real hardware were not verified.'],
  renderer_bytes=len((ROOT/'32x/generated/sh2.bin').read_bytes()),renderer_limit=0x3f200,
  asset_records=resources['records'],emulator='PicoDrive NTSC 32X',selected_groups=[1,2,3,4])
 (ROOT/'32x/generated/super-music-stars-verification.json').write_text(json.dumps(report,indent=2)+'\n')
 baseline='21cb681ee99feb58466692c44fff3734483ac031f6a46c5926070946da7ac1be'
 primary=ROOT/'sonic-engine.32x'
 current=hashlib.sha256(primary.read_bytes()).hexdigest()
 assert current in (baseline,sha),'Published ROM changed while testing; review before replacing'
 backup=TEMP/'pre-super-music-stars-main.32x'
 if current==baseline and not backup.exists():
  shutil.copyfile(primary,backup)
  shutil.copyfile(ROOT/'sonic32x.lst',TEMP/'pre-super-music-stars-main.lst')
 shutil.copyfile(candidate,primary)
 shutil.copyfile(candidate.with_suffix('.lst'),ROOT/'sonic32x.lst')
 assert hashlib.sha256(primary.read_bytes()).hexdigest()==sha
 print(json.dumps(dict(published=str(primary),rom_sha256=sha,all_selected_tests_passed=False,super_timing_passed=len(passing),super_timing_total=33,boss_timing_passed=report['NTSC']['boss_windows_passed'],boss_timing_total=14)))

if __name__=='__main__':main()
