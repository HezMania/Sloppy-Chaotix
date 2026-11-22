import os,sys,struct,shutil,types,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-partner34';t.LIST=base.with_suffix('.lst');raw=base.with_suffix('.32x').read_bytes();ring=t.address('RingLoss');bounce=t.address('RLoss_Bounce');pattern=struct.pack('>HI',0x203c,ring);start=t.address('RLoss_Count');at=raw.find(pattern,start,start+128);assert at>=0
s=(root/'sonic.asm').read_text();i=s.index('ExecuteObjects:');s=s[i:s.index('; End of function ExecuteObjects',i)];s=s.replace('bsr.w DisplaySprite','jsr (DisplaySprite).l');equ='Hybrid32X equ 1\nv_mars_objectcount equ $FFFFF590\nv_mars_shieldpose equ $FFFFF596\nv_mars_earlypublished equ $FFFFF598\nv_zone equ $FFFFFE10\nv_bbz_effects equ $FFFFF560\nv_objspace equ $FFFFD000\nv_player equ $FFFFD000\nobRoutine equ 5\nobRender equ 4\nobject_size equ 74\nobject_count equ 128\nid_BBZ equ 2\nDisplaySprite equ $'+format(t.address('DisplaySprite'),'X')+'\n'
t._profile_bounce=bounce;t._profile_ringloss=ring
def template():
 c=None
 def pointer(a):
  v=c.word(a)<<16|c.word(a+2)
  return _profile_ringloss if v==_profile_bounce else v
 return pointer
consts=list(t.busy.__code__.co_consts);matches=[i for i,v in enumerate(consts)if isinstance(v,types.CodeType)and v.co_name=='pointer'];assert len(matches)==1;consts[matches[0]]=template().__code__;busy=types.FunctionType(t.busy.__code__.replace(co_consts=tuple(consts)),t.busy.__globals__)
for kind,n,direct in(('partner4',4,False),('combo8',8,True)):
 body=s
 if n==8:
  a,z=body.index('@run:'),body.index('@frozen:');loop='@run:\n'
  for j in range(8):
   loop+=f' move.l (a0),d0\n beq.s @next{j}\n movea.l d0,a1\n jsr (a1)\n@next{j}:\n lea object_size(a0),a0\n'
   loop+=' subq.w #1,d7\n'if j<7 else' dbf d7,@run\n rts\n'
  body=body[:a]+loop+body[z:]
 stem=root/f'TEMPfolder/mm-combo-{kind}34';stem.with_suffix('.asm').write_text(equ+' org $7F000\n'+body);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(raw);payload=stem.with_suffix('.bin').read_bytes();assert set(b[0x7f000:0x7f000+len(payload)])=={255};b[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',b,t.address('ExecuteObjects'),0x4ef9,0x7f000)
 if direct:struct.pack_into('>I',b,at+2,bounce)
 struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x');out=root/f'TEMPfolder/mm-combo-{kind}34';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 for time in(0,2):
  for mode in(1,3):
   try:print(kind,time,mode,busy('auto',0,mode,False,30,time),flush=True)
   except AssertionError as e:print(kind,time,mode,'RESULT',e,flush=True)
os._exit(0)
