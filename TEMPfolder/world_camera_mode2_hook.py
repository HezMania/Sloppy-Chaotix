from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace(' move.b #1,(World_CameraActive).w\n rts',' move.b #1,(World_CameraActive).w\n move.b #2,(f_nobgscroll).w\n rts',1).replace('World_CameraEnd:\n clr.b (World_CameraActive).w','World_CameraEnd:\n clr.b (World_CameraActive).w\n clr.b (f_nobgscroll).w',1);p.write_text(s)
