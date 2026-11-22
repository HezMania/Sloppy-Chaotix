"""Diagnostic-only exact physical MD commit event logger for Kai.

FF2000..2440 is audited unused by the standalone Kai arena. The logger must not
be used in other scenes or for final performance acceptance.
"""
import os,struct,subprocess
from pathlib import Path
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
BASE=0x95400

def patch(image):
 image=bytearray(image);start=address('BPN_CommitPhysical');end=address('BPN_CopyPoses')
 original=bytes.fromhex('52B9FFFF7BB4');at=image.find(original,start,end)
 assert at>=0 and image.find(original,at+1,end)<0,'Presented increment site'
 assert image[BASE:BASE+768]==bytes([255])*768,'Commit trace ROM gap occupied'
 stem=R/f'TEMPfolder/commit-events-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f''' include "Constants.asm"
 include "Variables.asm"
 org ${BASE:X}
 move.w sr,-(sp)
 movem.l d0-d2/a1-a2,-(sp)
 move.w d0,d2
 lea ($FFFF2000).l,a2
 move.w (a2),d0
 addq.w #1,(a2)
 andi.w #31,d0
 lsl.w #5,d0
 lea ($FFFF2040).l,a1
 adda.w d0,a1
 move.w d2,(a1)
 move.w ($A1518A).l,2(a1)
 move.w ($C00008).l,4(a1)
 move.w (v_vbla_count).w,6(a1)
 move.w 4(a0),8(a1)
 move.w 2(a0),10(a1)
 move.w ($FFFF7BA0).l,12(a1)
 move.w ($FFFF7BA2).l,14(a1)
 move.w ($FFFF7B96).l,16(a1)
 move.w ($FFFF7BCE).l,18(a1)
 move.w ($A1512A).l,20(a1)
 move.w ($FFFF7BB6).l,22(a1)
 move.w ($FFFF7FF2).l,24(a1)
 move.w ($FFFF7FF0).l,26(a1)
 move.w (v_gamemode).w,28(a1)
 move.w (v_framecount).w,30(a1)
 movem.l (sp)+,d0-d2/a1-a2
 move.w (sp)+,sr
 dc.b {','.join('$%02X'%b for b in original)}
 jmp (${at+6:X}).l
''')
 result=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<=768
 image[BASE:BASE+len(code)]=code;struct.pack_into('>HI',image,at,0x4ef9,BASE)
 return image

def decode(native_ram):
 total=struct.unpack_from('>H',native_ram,0x2000)[0];rows=[]
 names=('commit_FS','after_replay_FS','HV','native_VBlank','ticket','epoch','armed_ticket','armed_epoch','armed_bank','command','ACK','presented_before','observer_FS','observer_sample','gamemode','native_frame')
 for number in range(max(0,total-32),total):
  values=struct.unpack_from('>16H',native_ram,0x2040+(number&31)*32)
  rows.append(dict(number=number,**dict(zip(names,values))))
 return dict(total_commit_events=total,rows=rows)
