import sys,os,struct,subprocess,shutil
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();t.LIST=root/'TEMPfolder/mm-integration26.lst';raw=(root/'TEMPfolder/mm-integration26.32x').read_bytes();src=(root/'_inc/MM Objects.asm').read_text();old=src[src.index('MM_Unload:'):src.index('MM_ChildDisplay:')].replace('bpl.w MM_Delete','bpl.w @delete')+'@delete: jmp (MM_Delete).l\n'
new='''MM_Unload:
 move.w (v_screenposx).w,d1
 addi.w #160,d1
 move.w d1,d2
 addi.w #320,d2
 subi.w #320,d1
 bcc.s @left
 moveq #0,d1
@left:
 sub.w d1,d2
 move.w (v_screenposy).w,d3
 addi.w #112,d3
 move.w d3,d4
 addi.w #224,d4
 subi.w #224,d3
 bcc.s @top
 moveq #0,d3
@top:
 sub.w d3,d4
 move.w $34(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s @current
 move.w $36(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bls.s @keep
@current:
 move.w obX(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s @delete
 move.w obY(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.s @delete
@keep:rts
@delete:jmp (MM_Delete).l
'''
(root/'TEMPfolder/mm-unload-source.asm').write_text(new)
for kind,body in(('base',old),('exact',new)):
 stem=root/f'TEMPfolder/mm-unload-{kind}26';equ='obX equ $10\nobY equ $14\nobRender equ 4\nv_screenposx equ $FFFFF700\nv_screenposy equ $FFFFF704\nMM_Delete equ $'+format(t.address('MM_Delete'),'X')+'\n';stem.with_suffix('.asm').write_text(equ+' org $7F000\n'+body);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(raw);payload=stem.with_suffix('.bin').read_bytes();b[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',b,t.address('MM_Unload'),0x4ef9,0x7f000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x');out=root/f'TEMPfolder/mm-unload-{kind}26';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 for mode in(1,3):
  try:print(kind,mode,t.busy('auto',0,mode,False,30,2),flush=True)
  except AssertionError as e:print(kind,mode,'RESULT',e,flush=True)
os._exit(0)
