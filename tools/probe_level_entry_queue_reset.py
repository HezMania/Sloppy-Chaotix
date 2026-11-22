"""ROM-only causal control for ownership of the native stage-entry pose queue."""
import json,os,struct,subprocess,sys
from pathlib import Path
import test_32x_sonic as player
import test_egg_barrier as t
ROOT=t.ROOT;original_init=player.emulator.Core.__init__;instances=[]
def init(core,*args,**kwargs):
 image=bytearray(player.emulator.test_rom());entry=t.addr('GM_Level');prefix=bytes(image[entry:entry+6]);assert prefix[:2]==bytes.fromhex('4eb9'),prefix.hex()
 stem=ROOT/'TEMPfolder/level-entry-queue-reset';origin=0xdfb00
 stem.with_suffix('.asm').write_text(f''' org ${origin:X}
 dc.b {','.join('$%02X'%v for v in prefix)}
 addq.w #1,($FFFFF5AC).w
 clr.w ($FFFFF590).w
 move.w #-1,($FFFFF592).w
 clr.w (${t.addr('v_mars_shieldpose')&0xffffffff:X}).w
 jmp (${entry+6:X}).l
''')
 r=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
 body=stem.with_suffix('.bin').read_bytes();assert len(body)<128
 image[origin:origin+len(body)]=body;struct.pack_into('>HI',image,entry,0x4ef9,origin)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 player.emulator.test_rom=lambda:bytes(image);original_init(core,*args,**kwargs);instances.append(core)
player.emulator.Core.__init__=init
try:
 result=player.scenario('auto');print('LEVEL_QUEUE_RESET_PASS '+json.dumps(result),flush=True)
 (ROOT/'TEMPfolder/level-entry-queue-reset-proof.json').write_text(json.dumps(result,indent=2)+'\n')
except BaseException:
 __import__('traceback').print_exc()
 if instances:print('GM_RESET_EXECUTIONS',instances[0].word(0xf5ac),flush=True)
 sys.stdout.flush();sys.stderr.flush();os._exit(1)
sys.stdout.flush();os._exit(0)
