from pathlib import Path
p=Path('tools/test_combi_cleanup.py');s=p.read_text().replace("([1,3,6,1,2,3,6,choice]if leader==0 else[7,3,2,7,choice])", "([1,3,6,1,2,3,6,choice]if leader==0 else[n for n in[7,3,2,7,choice]if n!=(leader or 7)])")
p.write_text(s)
p=Path('tools/test_combi_seamless_matrix.py');s=p.read_text().replace("TEMPfolder/combi-seamless-muted.32x", "TEMPfolder/combi-jaws-cleanup.32x").replace("TEMPfolder/combi-seamless-muted.lst", "TEMPfolder/combi-jaws-cleanup.lst");Path('tools/test_combi_jaws_matrix.py').write_text(s.replace('combi-seamless-matrix.json','combi-jaws-matrix.json'))
