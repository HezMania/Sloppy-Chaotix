from pathlib import Path
import sys
src=Path('TEMPfolder/probe-chaotix-debug.py').read_text();src=src.replace("print('Right',before,pos(),flush=True)","print('Right',before,pos(),flush=True);c.buttons.update((7,1,0,8));c.run(40);c.buttons.clear();print('Fast pan',pos(),c.word(0xc1de),c.word(0xdfe8),flush=True)")
exec(compile(src,'pan','exec'))
