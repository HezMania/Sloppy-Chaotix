from pathlib import Path
p=Path('TEMPfolder/ssz-final-render-tests.py');s=p.read_text().replace("cases=[['auto'],['pal']]+", "cases=[['auto'],['pal']]+[['children-'+r,str(m)] for r in ('auto','pal') for m in (1,3)]+");p.write_text(s)
