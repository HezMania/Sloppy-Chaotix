import os,sys,re,struct,subprocess,shutil,json
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();t.LIST=root/'TEMPfolder/mm-integration26.lst';raw=(root/'TEMPfolder/mm-integration26.32x').read_bytes();src=(root/'_inc/MM Objects.asm').read_text();body=src[src.index('MM_Obj0E0:'):src.index('MM_Obj1DC:')].replace('bsr.w MM_Init','jsr (MM_Init).l').replace('bsr.w MM_FaceRight','jsr (MM_FaceRight).l').replace('bra.w MM_Display','jmp (MM_Display).l')
equs='\n'.join(f'{n}: equ ${t.address(n):X}' for n in('MM_Init','MM_FaceRight','SpeedToPos','MM_Display','MM_Frame_0E0_0'))+'\n'
equs+='obRoutine equ 5\nobWidth equ $1F\nobHeight equ $1E\nobColType equ $28\nobVelX equ $18\nobX equ $10\nobFrame equ $22\nv_player equ $FFFFD000\n'
for kind in('base','cached'):
 s=body
 if kind=='cached':
  s=s.replace('@facing:jsr (MM_FaceRight).l','''@facing:jsr (MM_FaceRight).l
 move.w obVelX(a0),d0
 asr.w #8,d0
 move.w d0,$3E(a0)
 moveq #0,d0
 move.w $30(a0),d0
 divu.w #20,d0
 swap d0
 andi.l #$FFFF,d0
 divu.w #5,d0
 addi.b #MM_Frame_0E0_0,d0
 move.b d0,$3C(a0)
 swap d0
 moveq #5,d1
 sub.b d0,d1
 move.b d1,$3D(a0)''')
  start=s.index('@move:');s=s[:start]+'''@move:
 move.w $3E(a0),d0
 add.w d0,obX(a0)
 move.b $3C(a0),obFrame(a0)
 addq.w #1,$30(a0)
 beq.s @reset
 subq.b #1,$3D(a0)
 bne.s @draw
 move.b #5,$3D(a0)
 addq.b #1,$3C(a0)
 cmpi.b #MM_Frame_0E0_0+4,$3C(a0)
 blo.s @draw
@reset:
 move.b #MM_Frame_0E0_0,$3C(a0)
 move.b #5,$3D(a0)
@draw:
 jmp (MM_Display).l
'''
 stem=root/f'TEMPfolder/mm0E0-{kind}26';stem.with_suffix('.asm').write_text(equs+' org $7F000\n'+s);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(raw);payload=stem.with_suffix('.bin').read_bytes();assert set(b[0x7f000:0x7f000+len(payload)])=={255};b[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',b,t.address('MM_Obj0E0'),0x4ef9,0x7f000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b)
 t.ROM=stem.with_suffix('.32x');out=root/f'TEMPfolder/mm0E0-{kind}26';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 try:print(kind,t.busy('auto',0,1,False,30,2),flush=True)
 except AssertionError as e:print(kind,'RESULT',e,flush=True)
os._exit(0)
