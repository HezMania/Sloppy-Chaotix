"""Causal control: stage writes occur in a real native object callback."""
import json,os,struct,sys
import test_32x_sonic as player
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
word=player.emulator.Core.word;pending={}
def atomic_word(c,a,value=None):
 if value is not None and (a&65535)==0xfe10 and c.byte(0xf600)==12:
  pending[id(c)]=value;return
 if value==1 and (a&65535)==0xfe02 and id(c)in pending:
  target=pending.pop(id(c));original=(word(c,0xd000)<<16)|word(c,0xd002)
  assert original,'Stage request has no live native callback owner'
  code=struct.pack('>HIHHHHHHH',0x20bc,original,0x31fc,target,0xfe10,0x31fc,1,0xfe02,0x4e75)
  assert len(code)==20
  for i,b in enumerate(code):c.byte(0xf5e8+i,b)
  word(c,0xd000,0xff);word(c,0xd002,0xf5e8);return
 return word(c,a,value)
player.emulator.Core.word=atomic_word
try:
 result=player.scenario('auto');print('ATOMIC_STAGE_PASS '+json.dumps(result),flush=True)
 (ROOT/'TEMPfolder/atomic-stage-entry-proof.json').write_text(json.dumps(result,indent=2)+'\n')
except BaseException:__import__('traceback').print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
sys.stdout.flush();os._exit(0)
