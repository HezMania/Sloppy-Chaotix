from pathlib import Path
s=Path('tools/test_combi_repeated.py').read_text().replace("([1,3,6,choice]if leader==0 else[7,3,choice])", "([1,3,6,1,2,3,6,choice]if leader==0 else[7,3,choice])")
s=s.replace('  repeated.append(next_choice)', "  repeated.append(next_choice)\n  c.save_frame(str(ROOT/f'TEMPfolder/combi-baseline-repeat-{len(repeated)}.png'))")
Path('TEMPfolder/probe_repeated_artifacts.py').write_text(s)
