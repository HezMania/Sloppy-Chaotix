"""Run one existing shipping-ROM check against an immutable staged build.

Set ENGINE_TEST_ROM and ENGINE_TEST_LISTING, then pass a test filename and its
explicit region/case arguments. No shipping files or test assertions change.
"""
import os
import re
import sys
from pathlib import Path

script = Path(__file__).resolve().parent / sys.argv[1]
assert script.is_file() and script.parent == Path(__file__).resolve().parent
assert os.environ.get('ENGINE_TEST_ROM'), 'Set ENGINE_TEST_ROM to the staged cartridge'
# Legacy zone fixtures must load the same immutable candidate as their listing.
for key in ('SSZ_TEST_ROM','MM_TEST_ROM','CTTZ_TEST_ROM','BBZ_TEST_ROM','ISLAND_TEST_ROM','WORLD_TEST_ROM'):
    os.environ.setdefault(key,os.environ['ENGINE_TEST_ROM'])
source = script.read_text()
# Legacy renderer fixtures explicitly request their stage; the shipping title
# now starts in World Entrance. This uses the production restart transaction.
if 'ENGINE_TEST_EXPLICIT_START' in os.environ:
    import test_sound
    from test_level_entry import enter_stage
    original_run=test_sound.Core.run
    def fixture_run(self, frames):
        original_run(self, frames)
        if not getattr(self,'fixture_stage_entered',False) and frames>=400 and self.byte(0xf600)==12 and self.word(0xfe10)==0x800:
            self.fixture_stage_entered=True
            enter_stage(self,int(os.environ['ENGINE_TEST_EXPLICIT_START'],0))
    test_sound.Core.run=fixture_run
source = re.sub(r"\(ROOT\s*/\s*(['\"])sonic-engine\.32x\1\)\.read_bytes\(\)",
                "Path(os.environ['ENGINE_TEST_ROM']).read_bytes()", source)
source = source.replace("(ROOT/('sonic-engine.32x' if hybrid else 's1built.bin')).read_bytes()",
                        "(Path(os.environ['ENGINE_TEST_ROM']) if hybrid else ROOT/'s1built.bin').read_bytes()")
source = re.sub(r"\(ROOT\s*/\s*(['\"])sonic32x\.lst\1\)\.read_text\(\)",
                "Path(os.environ.get('ENGINE_TEST_LISTING', str(ROOT/'sonic32x.lst'))).read_text()", source)
# Renderer addresses must come from the same immutable cartridge bundle too.
source = re.sub(r"\(OUT\s*/\s*(['\"])sh2\.lst\1\)\.read_text\(\)",
                "Path(os.environ.get('ENGINE_TEST_SH2_LISTING', str(OUT/'sh2.lst'))).read_text()", source)
sys.argv = [str(script), *sys.argv[2:]]
exec(compile(source, str(script), 'exec'), {'__name__': '__main__', '__file__': str(script), 'Path': Path, 'os': os})
