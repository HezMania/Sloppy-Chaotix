from pathlib import Path
r=Path.cwd()
s=(r/'tools/audit_marina_madness.py').read_text().split('def main():')[0]
s=s.replace('Marina Madness','Chaotix Techno Tower').replace('SOURCE_ATTRACTION=4','SOURCE_ATTRACTION=3').replace("f'MarinaMadness{level}Layout'","f'TechnoTower{level}Layout'")
(r/'tools/audit_cttz.py').write_text(s)
s=(r/'tools/import_marina_madness.py').read_text().replace('Marina Madness','Chaotix Techno Tower').replace('audit_marina_madness','audit_cttz')
s=s.replace("stem=f'MM{n}'","stem=f'CTTZ{n}'").replace("f'collide/MM{n}-'","f'collide/CTTZ{n}-'")
s=s.replace('palette/Chaotix Techno Tower','palette/Chaotix Techno Tower').replace("exports/Chaotix Techno Tower/import","exports/Chaotix Techno Tower/import")
(r/'tools/import_cttz.py').write_text(s)
