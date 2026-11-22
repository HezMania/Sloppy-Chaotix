from pathlib import Path
p=Path('tools/test_world_protected_ring_candidates.py');s=p.read_text().replace('t.address(builder_name)','t.address(\'BuildCollisionCandidates\')').replace('(ROOT/f"32x/generated/test-{\'aa\'if zone in(4,8) else\'mm\'}-protected-ring-candidates-{region}.json")','(ROOT/f"32x/generated/test-world-protected-ring-candidates-{region}.json")');p.write_text(s)
