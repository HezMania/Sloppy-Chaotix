from pathlib import Path
p=Path('tools/test_world_objects.py');s=p.read_text().replace("out=ROOT/f'32x/generated/test-world-objects-{region}-{mode}-time{time}{'-mask'+str(completed)if completed else''}.json'",'out=ROOT/f"32x/generated/test-world-objects-{region}-{mode}-time{time}{\'-mask\'+str(completed)if completed else\'\'}.json"');p.write_text(s)
