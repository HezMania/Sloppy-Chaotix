"""Causal control: do not publish a newly selected zone before its restart.

ROM-only test wrapper; keeps all ordinary player/motion/occlusion assertions.
"""
import json,os,struct,subprocess,sys
from pathlib import Path
import test_32x_sonic as player
import test_egg_barrier as t
ROOT=t.ROOT;original_init=player.emulator.Core.__init__;instances=[]
def init(core,*args,**kwargs):
 image=bytearray(player.emulator.test_rom());entry=t.addr('Mars_Publish');prefix=bytes(image[entry:entry+10]);assert prefix[:4]==bytes.fromhex('48e7fff8'),prefix.hex()
 stem=ROOT/'TEMPfolder/restart-publish-guard';origin=0xdfb00
 stem.with_suffix('.asm').write_text(f''' org ${origin:X}
 dc.b {','.join('$%02X'%v for v in prefix[:4])}
 tst.w ($FFFFFE02).w
 bne.s guard_return
 dc.b {','.join('$%02X'%v for v in prefix[4:])}
 jmp (${entry+10:X}).l
 guard_return:
 addq.w #1,($FFFFF5AC).w
 movem.l (sp)+,d0-d7/a0-a4
 rts
''')
 r=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
 body=stem.with_suffix('.bin').read_bytes();assert len(body)<128
 image[origin:origin+len(body)]=body;struct.pack_into('>HI',image,entry,0x4ef9,origin)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 player.emulator.test_rom=lambda:bytes(image);original_init(core,*args,**kwargs);instances.append(core)
player.emulator.Core.__init__=init
try:
 result=player.scenario('auto');print('RESTART_GUARD_PASS '+json.dumps(result),flush=True)
 (ROOT/'TEMPfolder/restart-publish-guard-proof.json').write_text(json.dumps(result,indent=2)+'\n')
except BaseException:
 __import__('traceback').print_exc()
 if instances:print('GUARD_SKIPS',instances[0].word(0xf5ac),flush=True)
 sys.stdout.flush();sys.stderr.flush();os._exit(1)
sys.stdout.flush();os._exit(0)
