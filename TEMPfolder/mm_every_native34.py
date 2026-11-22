import os,sys,re,struct,subprocess,types,shutil
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();t.LIST=root/'TEMPfolder/mm-partner34.lst';oldlist=root/'TEMPfolder/mm-unroll31.lst';src=(root/'TEMPfolder/mm-wordring-native-wordringnative31.asm').read_text()
def addr(lst,name):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+name+':',lst.read_text(),re.M)[1],16)
for name in('AngleMap','CollArray1','CollArray2'):src=re.sub(r'^'+name+r' equ \$[0-9A-F]+',name+' equ $'+format(t.address(name),'X'),src,flags=re.M)
src=src.replace(f'${addr(oldlist,"MM_UnpackWords"):X}',f'${t.address("MM_UnpackWords"):X}')
stem=root/'TEMPfolder/mm-every-native34';stem.with_suffix('.asm').write_text(src);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
b=bytearray((root/'TEMPfolder/mm-partner34.32x').read_bytes());cache=stem.with_suffix('.bin').read_bytes();assert len(cache)<0xc00 and set(b[0x7f000:0x80000])=={255};b[0x7f000:0x7f000+len(cache)]=cache
for name,target in(('MM_FindFloorDual',0x7f000),('MM_FindWallDual',0x7f006),('MM_LoadLayouts',0x7f00c),('MM_RingFloorDist',0x7f012)):struct.pack_into('>HI',b,t.address(name),0x4ef9,target)
execsrc=(root/'TEMPfolder/mm-combo-combo834.asm').read_text().replace('org $7F000','org $7FC00');p2=root/'TEMPfolder/mm-every-native-executor34';p2.with_suffix('.asm').write_text(execsrc);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(p2.with_suffix('.asm'))+','+str(p2.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr;payload=p2.with_suffix('.bin').read_bytes();assert len(payload)<0x400;b[0x7fc00:0x7fc00+len(payload)]=payload;struct.pack_into('>HI',b,t.address('ExecuteObjects'),0x4ef9,0x7fc00)
ring=t.address('RingLoss');bounce=t.address('RLoss_Bounce');a=b.find(struct.pack('>HI',0x203c,ring),t.address('RLoss_Count'),t.address('RLoss_Count')+128);assert a>=0;struct.pack_into('>I',b,a+2,bounce);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x');t._profile_ringloss=ring;t._profile_bounce=bounce

def template():
 c=None
 def pointer(a):
  v=c.word(a)<<16|c.word(a+2)
  return _profile_ringloss if v==_profile_bounce else v
 return pointer
consts=list(t.busy.__code__.co_consts);match=[i for i,v in enumerate(consts)if isinstance(v,types.CodeType)and v.co_name=='pointer'];assert len(match)==1;consts[match[0]]=template().__code__;busy=types.FunctionType(t.busy.__code__.replace(co_consts=tuple(consts)),t.busy.__globals__);out=root/'TEMPfolder/mm-every-native34';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
for time in(0,2):
 for mode in(1,3):
  try:print(time,mode,busy('auto',0,mode,False,30,time),flush=True)
  except AssertionError as e:print(time,mode,'RESULT',e,flush=True)
os._exit(0)
