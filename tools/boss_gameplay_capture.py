"""Optional gameplay-only screenshots; never used by strict timing fixtures."""
import hashlib,json,os,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

class Capture:
 def __init__(self,c,encounter,mode):
  self.c=c;self.enc=encounter;self.mode=mode;self.rows=[];self.prefix=os.environ.get('BOSS_COMBAT_CAPTURE_PREFIX')
  self.sha=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest()if self.prefix else None
 def take(self,tag,**metadata):
  if not self.prefix:return
  c=self.c;name=re.sub('[^a-zA-Z0-9_-]','_',str(tag));stem=ROOT/f'{self.prefix}-boss{self.enc}-mode{self.mode}-{len(self.rows):03d}-{name}'
  c.save_frame(str(stem.with_suffix('.png')))
  self.rows.append(dict(tag=str(tag),screenshot=str(stem.with_suffix('.png')),native_frame=c.word(0xfe04),
                       presented_ticket=c.word(0x7ba4),epoch=c.word(0x7ba6),camera=[c.word(0xf700),c.word(0xf704)],**metadata))
  (ROOT/f'{self.prefix}-boss{self.enc}-mode{self.mode}.json').write_text(json.dumps(dict(sha256=self.sha,encounter=self.enc,mode=self.mode,
    no_gameplay_or_render_patches=True,guided_fight=True,no_timing_claim=True,rows=self.rows),indent=2)+'\n')
