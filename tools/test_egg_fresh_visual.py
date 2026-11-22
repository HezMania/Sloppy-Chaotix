"""Selected visual diagnostic: fresh entry, no debug and no actor fixture changes."""
import sys,os,json,hashlib
from pathlib import Path
sys.path.insert(0,'tools')
import test_egg_barrier as t
from test_mm_32x import pixels,rgb
c=t.boot(1);t.press(c,3);c.run(480)
c.byte(0xff8d,1);c.byte(0xffcd,0);c.byte(0xf76c,0);c.word(0xfe30,0);c.word(0xff00,0x504);c.word(0xff8e,2);c.word(0xfe02,1)
out=Path(os.environ.get('ENGINE_EGG_FRESH_OUT',str(t.OUT/'egg-fresh-visual'))).resolve();out.mkdir(parents=True,exist_ok=True)
source=json.loads((t.OUT/'egg-render-source.json').read_text());blues={rgb(p[i])for p in source['source_palettes']for i in range(111,119)}
rows=[];suspects=[];previous=None;visible=0
for tick in range(2400):
 c.run(1);root=c.word(t.WORK)
 if c.byte(0xf600)!=12 or not root:continue
 phase=c.byte(root+0x25);count=sum(v in blues for row in pixels(c)for v in row);row=dict(tick=tick,phase=phase,blue_pixels=count,debug=c.word(0xfe08))
 rows.append(row)
 if previous and phase==previous['phase'] and min(count,previous['blue_pixels'])>200 and abs(count-previous['blue_pixels'])>max(count,previous['blue_pixels'])*0.45:
  suspects.append([previous,row]);c.save_frame(str(out/f'suspect-{tick:04d}.png'))
 if tick%120==0:c.save_frame(str(out/f'frame-{tick:04d}.png'))
 previous=row
report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),scope='Visual observations only; no gameplay or timing assertions',rows=rows,large_same_phase_coverage_changes=suspects)
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(dict(frames=len(rows),suspects=suspects[:15],total_suspects=len(suspects))),flush=True)
sys.stdout.flush();os._exit(0)
