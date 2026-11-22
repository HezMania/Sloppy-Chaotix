from pathlib import Path
p=Path('tools/test_32x_explosions.py');s=p.read_text().replace("('Explosion foreground pixel',zone,mapping,frame,x,y)","('Explosion foreground pixel',zone,mapping,frame,x,y,hex(actual[120+y][160+x]),hex(color))")
import sys
sys.path.insert(0,str(Path('tools').resolve()));g={'__name__':'__main__','__file__':str(p.resolve())};exec(compile(s,str(p),'exec'),g)
