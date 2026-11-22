from pathlib import Path
p=Path('tools/test_mm_protected_ring_candidates.py');s=p.read_text();s=s.replace(" path=t.ROM.resolve();image=path.read_bytes();prior=", " zone=int(os.environ.get('PROTECTED_TEST_ZONE','5'),0);assert zone in(4,5)\n path=t.ROM.resolve();image=path.read_bytes();prior=")
s=s.replace("first,last=oldaddr('MM_BuildCollisionCandidates'),oldaddr('MM_GetScenery');", "builder_name='BuildCollisionCandidatesAA'if zone==4 else'MM_BuildCollisionCandidates'\n first,last=oldaddr(builder_name),oldaddr('Obj10'if zone==4 else'MM_GetScenery');")
s=s.replace("c=t.core(region,1,0,2);t.ROM=saved", "c=t.core(region,1,0,2);t.ROM=saved\n if zone==4:\n  c.word(0xfe10,0x400);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12 and c.byte(P+5)==2")
s=s.replace("c.byte(0xfe10,5);", "c.byte(0xfe10,zone);").replace("else t.address('MM_BuildCollisionCandidates')", "else t.address(builder_name)")
s=s.replace("report=dict(region=region,rom_path", "report=dict(zone=zone,region=region,rom_path")
s=s.replace("f'32x/generated/test-mm-protected-ring-candidates-{region}.json'", "f'32x/generated/test-\u007b\u0027aa\u0027if zone==4 else\u0027mm\u0027\u007d-protected-ring-candidates-{region}.json'")
# Avoid nested single quote f-string syntax by choosing the report basename.
s=s.replace("(ROOT/f'32x/generated/test-{'aa'if zone==4 else'mm'}-protected-ring-candidates-{region}.json')", "(ROOT/f\"32x/generated/test-{'aa'if zone==4 else'mm'}-protected-ring-candidates-{region}.json\")")
s=s.replace("stem=ROOT/f'TEMPfolder/mm-protected-ring-oracle-{region}'", "stem=ROOT/f'TEMPfolder/protected-ring-oracle-zone{zone}-{region}'")
p.write_text(s)
