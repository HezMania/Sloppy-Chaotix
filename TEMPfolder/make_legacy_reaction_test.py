from pathlib import Path
s=Path('tools/test_world_protected_ring_candidates.py').read_text()
s=s.replace('World uses the unchanged proven AA broadphase','Legacy Tower uses the unchanged proven AA broadphase').replace('zone=8','zone=0')
s=s.replace("os.environ['WORLD_TEST_ROM']","os.environ['SPRING_TEST_ROM']").replace('zone in(4,8)','zone in(0,4,8)')
s=s.replace('c.word(0xfe10,0x800)','c.word(0xfe10,0)').replace('test-world-protected-ring-candidates-','test-spring2-legacy-reactions-')
Path('tools/test_spring2_legacy_reactions.py').write_text(s)
