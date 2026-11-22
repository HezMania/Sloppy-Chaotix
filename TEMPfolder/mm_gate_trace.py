import sys,os,re,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();t.LIST=root/'TEMPfolder/mm-queue14.lst';raw=bytearray((root/'TEMPfolder/mm-queue14.32x').read_bytes());addr=t.address('Sonic_WalkSpeed')
s=f''' org $7F000
 pea after(pc)
 move.l $10(a0),d3
 move.l $14(a0),d2
 jmp (${addr+8:X}).l
after:
 cmpa.w #$D4A0,a0
 bne.s done
 tst.w d1
 bpl.s done
 movem.l d0/a1,-(sp)
 addq.w #1,($FFFFA3C0).w
 move.w d1,($FFFFA3C2).w
 move.w $10(a0),($FFFFA3C4).w
 move.w $14(a0),($FFFFA3C6).w
 move.w $18(a0),($FFFFA3C8).w
 move.w $1C(a0),($FFFFA3CA).w
 move.w $26(a0),($FFFFA3CC).w
 move.w $2A(a0),($FFFFA3CE).w
 movem.l (sp)+,d0/a1
done:rts
'''
stem=root/'TEMPfolder/mm-gate-walkspeed';stem.with_suffix('.asm').write_text(s);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
payload=stem.with_suffix('.bin').read_bytes();raw[0x7f000:0x7f000+len(payload)]=payload;raw[addr:addr+8]=struct.pack('>HIH',0x4ef9,0x7f000,0x4e71);struct.pack_into('>H',raw,0x18e,sum(struct.unpack('>'+str((len(raw)-512)//2)+'H',raw[512:]))&65535);stem.with_suffix('.32x').write_bytes(raw)
