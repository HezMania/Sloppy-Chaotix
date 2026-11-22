"""Observe original source carries without changing player movement."""
import os,struct,subprocess,sys
from pathlib import Path
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
asm=ROOT/'TEMPfolder/ssz-carry-trace.asm';binary=asm.with_suffix('.bin')
asm.write_text(''' org $FFFFA600
 movem.l d2/a1,-(sp)
 addq.w #1,($FFFFA700).w
 move.w a0,($FFFFA714).w
 move.w $C(a0),($FFFFA702).w
 move.l d0,($FFFFA704).w
 move.l d1,($FFFFA708).w
 move.l 8(sp),($FFFFA70C).w
apply:
 add.l d0,8(a0)
 add.l d1,$C(a0)
 move.w sr,-(sp)
 move.w $C(a0),($FFFFA710).w
 move.w 8(a0),($FFFFA712).w
done:
 move.w (sp)+,ccr
 movem.l (sp)+,d2/a1
 rts
''')
subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(asm)+','+str(binary)],check=True,capture_output=True)
code=binary.read_bytes()
s=(ROOT/'tools/probe_ssz_left.py').read_text()
s=s.replace('em.test_rom=lambda:image',"modified=bytearray(image);hook=image.find(bytes([255])*256,0x3A0000);assert hook>=0;modified[hook:hook+len(TRACE_CODE)]=TRACE_CODE;at=address('CB_ShiftPlayer');modified[at:at+6]=bytes.fromhex('4EF9')+struct.pack('>I',hook);struct.pack_into('>H',modified,0x18E,sum(struct.unpack('>'+str((len(modified)-512)//2)+'H',modified[512:]))&65535);em.test_rom=lambda:bytes(modified)")
s=s.replace('import hashlib,json,os,sys,traceback','import hashlib,json,os,sys,traceback,struct')
s=s.replace('ssz-left-blocked-native.ram','ssz-carry-trace-native.ram')
s=s.replace("ROOT/f'32x/generated/test-boss-arena-edges-{encounter}-{mode}.json'", "ROOT/'TEMPfolder/ssz-carry-trace-observations.json'")
s=s.replace('result=dict(passed=True,', 'result=dict(passed=None,')
s=s.replace('position_not_pinned=True', 'position_not_pinned=None')
s=s.replace("if frame%120==0:print('PROBE'", "if frame%20==0:print('CARRY',direction,frame,[hex(c.word(a))for a in range(0xA700,0xA714,2)],'PROBE'")
s=s[:s.index("if __name__=='__main__':")]
scope={'__name__':'trace','__file__':str(ROOT/'tools/probe_ssz_left.py'),'TRACE_CODE':code}
exec(compile(s,scope['__file__'],'exec'),scope)
try:scope['main'](3,1)
finally:sys.stdout.flush();os._exit(0)
