from pathlib import Path
r=Path.cwd();o=r/'TEMPfolder/checkpoint-fullblue'
p=r/'tools/build_32x_objects.py';s=(o/'generator.py').read_text();compile(s,str(p),'exec');p.write_bytes(s.encode('utf-8'))
