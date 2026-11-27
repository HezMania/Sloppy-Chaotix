"""ROM-only late native phase timing; preserves original routine ABI."""
import os,struct,subprocess
from pathlib import Path
from test_32x_sonic import address,rom_bytes,patch_rom,pack_rom,diagnostic_rom_address
R=Path(__file__).resolve().parents[1]
def patch(image,label):
 image=bytearray(image);base=diagnostic_rom_address(offset=0x400,size=512,legacy=0x95000);target=address(label)
 assert rom_bytes(image,base,512)==b'\xff'*512
 opcode=0x4ef9 if label=='CB_EndFrame' else 0x4eb9
 needle=struct.pack('>HI',opcode,target)
 nested=label in('CB_EndFrame','CB_FlushPalette','CB_QueueParticleTick')
 begin=address('ExecuteObjects')if nested else address('Level_MainLoop')
 end=begin+4096 if nested else address('Level_ChkDemo')
 entry=label in('CB_Actor','Mars_Publish','BPN_UploadSlot','CBMD_MainCapture')
 stolen=10 if label=='Mars_Publish'else 6 if label in('BPN_UploadSlot','CBMD_MainCapture')else 8
 sites=[target]if entry else[i for i in range(begin,end,2) if rom_bytes(image,i,6)==needle]
 assert len(sites)==1,(label,sites)
 if label=='CB_Actor':
  if rom_bytes(image,target,6)==bytes.fromhex('48e701824eb9'):
   assert rom_bytes(image,target+4,6)==struct.pack('>HI',0x4eb9,address('BPN_TryServiceReady'))
   stolen=10
  else:assert rom_bytes(image,target,8)==bytes.fromhex('48e701824de80008')
 if label=='Mars_Publish':assert rom_bytes(image,target,10) in (bytes.fromhex('48e7fff80c380001ff8d'),bytes.fromhex('48e7fff80c380002ff8d'))
 if label=='BPN_UploadSlot':assert rom_bytes(image,target,6)==bytes.fromhex('48e7ffe02448')
 if label=='CBMD_MainCapture':assert rom_bytes(image,target,6)==struct.pack('>HI',0x4eb9,address('BPN_MainCaptureEnabled'))
 def stamp(off):return f''' move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,(${0xffff7ff0+off:X}).l
 move.w ($C00008).l,d0
 move.w d0,(${0xffff7ff2+off:X}).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
'''
 if os.environ.get('BOSS_PROFILE_ATOMIC')=='1':
  def stamp(off):
   source=f''' move.w sr,-(sp)
 ori.w #$700,sr
 movem.l d0-d1/a0-a1,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,(${0xffff7f70+off:X}).l
 move.w ($C00008).l,d0
 move.w d0,(${0xffff7f72+off:X}).l
'''
   if off:
    source+=''' move.w ($FFFF7FC0).l,d1
 eori.w #8,d1
 lea ($FFFF7FA0).l,a1
 adda.w d1,a1
 lea ($FFFF7F70).l,a0
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.w d1,($FFFF7FC0).l
'''
   return source+''' movem.l (sp)+,d0-d1/a0-a1
 move.w (sp)+,sr
'''
 guard=''' move.w sr,-(sp)
 cmpi.w #$110,14(a0)
 beq.s measured
 move.w (sp)+,ccr
 jmp trampoline
measured:
 move.w (sp)+,ccr
'''if label=='CB_Actor'else''
 destination='trampoline'if entry else f'(${target:X}).l'
 trampoline=f'''trampoline:
 dc.b {','.join('$'+format(b,'02X')for b in rom_bytes(image,target,stolen))}
 jmp (${target+stolen:X}).l
'''if entry else''
 source=f''' org ${base:X}
{guard}{stamp(0)} jsr {destination}
{stamp(4)} rts
{trampoline}
'''
 stem=R/f'TEMPfolder/pipeline-phase-hv-{os.getpid()}';stem.with_suffix('.asm').write_text(source)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout
 code=stem.with_suffix('.bin').read_bytes()
 assert len(code)<=512 and rom_bytes(image,base,len(code))==b'\xff'*len(code),'Native observer exceeds its audited ROM gap'
 patch_rom(image,base,code);pack_rom('>HI',image,sites[0],0x4ef9 if entry else opcode,base)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);return bytes(image)
