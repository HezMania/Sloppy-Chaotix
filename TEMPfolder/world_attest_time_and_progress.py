from pathlib import Path
p=Path('tools/attest_world_objects.py');s=p.read_text();a=s.index("  for time in(0,2,4,6):");s=s[:a]+'''  for time in(0,2,4,6):
   for mode in(1,3):
    d=take(f'test-world-objects-{region}-{mode}-time{time}.json');active=max(int(v)for k,v in d['phase_renderer_holds'].items()if int(k)<15);assert active<=1 and d['actual_physical_bumper_stop']and d['normal_actual_destination_entry'];routes.append(dict(region=region,mode=mode,time=time,max_active_hold=active,destination=d['destination_engine_zone']))
  for mask in(27,23):
   for mode in(1,3):
    d=take(f'test-world-objects-{region}-{mode}-time4-mask{mask}.json');assert not mask>>d['destination_source_index']&1 and d['normal_actual_destination_entry'];active=max(int(v)for k,v in d['phase_renderer_holds'].items()if int(k)<15);assert active<=1;routes.append(dict(region=region,mode=mode,time=4,completed_mask=mask,max_active_hold=active,destination=d['destination_engine_zone']))
'''+s[a:];p.write_text(s)
