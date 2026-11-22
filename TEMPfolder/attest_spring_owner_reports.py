import hashlib,json
from pathlib import Path
r=Path.cwd();p=r/'32x/generated/test-spring2-final-affected-levels.json';d=json.loads(p.read_text());assert d['all_pass']
transfers=valid=stale=0
for region in('auto','pal'):
 q=r/f'32x/generated/test-spring2-ownership-{region}.json';v=json.loads(q.read_text());assert v['rom_sha256']==d['rom_sha256']
 assert v['actual_legacy_solid_used']and v['actor_other_actor_and_new_platform_all74bytes_unchanged_after_release']and v['all15_registers_preserved']
 transfers+=v['actual_native_transfer_cases'];valid+=v['valid_existing_owner_source_rides'];stale+=v['confirmed_legacy_partner_stale_bits_released']
 d['reports'].append(dict(path=str(q.relative_to(r)),sha256=hashlib.sha256(q.read_bytes()).hexdigest()))
negative=r/'TEMPfolder/spring2-owner-baseline7.log';assert 'Old spring stole new platform rider'in negative.read_text()
d.update(actual_native_spring_to_legacy_transfer_cases=transfers,valid_existing_owner_rides=valid,actual_stale_partner_bits_released=stale,baseline7_same_regression_fails=True,baseline_failure_log=dict(path=str(negative.relative_to(r)),sha256=hashlib.sha256(negative.read_bytes()).hexdigest()))
d['runtime_sources']=[dict(path=str(q),sha256=hashlib.sha256((r/q).read_bytes()).hexdigest())for q in(Path('_inc/Sonic 2 Springs.asm'),Path('_inc/Sonic 2 Spring Collision.asm'))]
p.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps({k:v for k,v in d.items()if k not in('cases','reports','runtime_sources')},indent=2))
