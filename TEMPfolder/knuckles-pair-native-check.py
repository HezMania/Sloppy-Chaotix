import sys
from pathlib import Path
sys.path.insert(0,'tools')
import test_sound
from test_level_entry import enter_stage
run=test_sound.Core.run
def step(self,frames):
 run(self,frames)
 if not getattr(self,'fixture_stage_entered',False)and frames>=400 and self.byte(0xf600)==12 and self.word(0xfe10)==0x800:
  self.fixture_stage_entered=True;enter_stage(self,0)
test_sound.Core.run=step
script=Path('tools/test_32x.py').resolve();source=script.read_text().replace("(ROOT/('sonic-engine.32x' if hybrid else 's1built.bin')).read_bytes()","(ROOT/'TEMPfolder/knuckles-pair-native.bin').read_bytes()")
sys.argv=[str(script),'md'];exec(compile(source,str(script),'exec'),{'__name__':'__main__','__file__':str(script)})
