import os,re,sys,struct,subprocess,json
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
root=Path.cwd();image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());base=0x7f000;assert image[base:0x7ff00]==b'\xff'*(0x7ff00-base)
source=json.load(open('artunc/MM Scenery/source.json'));maps=json.load(open('levels/mm-runtime-tile-remaps.json'))['variants'];remap={int(k):v for k,v in next(iter(maps.values())).items()}
asm=' org $7F000\n';code=Path('_inc/MM Scenery.asm').read_text().split('MM_AnimateEarly:',1)[1];code='MM_FastAnimate:'+code
code=code.replace('        stopZ80\n        waitZ80','        move.w #$100,($A11100).l\n@wait:\n        btst #0,($A11100).l\n        bne.s @wait')
code=code.replace('        bsr.w MM_GetScenery\n        movea.l 4(a6),a6','        lea (MM_FastSet0).l,a6\n        tst.b (v_act).w\n        beq.s @setReady\n        lea (MM_FastSet1).l,a6\n@setReady:')
code=code.replace('        lea (v_lani0_frame).w,a5','        lea (v_lani0_frame).w,a5\n        lea ($C00004).l,a3')
code=code.replace('MM_AnimationSet','MM_FastSet')
for token in sorted(set(re.findall(r'\b(v_\w+|f_pause|id_Level|MM_DrawPendingRow)\b',code))):
 if token=='id_Level':value=12
 elif token in ('v_lani0_frame',):value=0xfffff7b0
 else:value=address(token)
 asm+=f'{token} equ ${value:X}\n'
code=code.replace('vdp_control_port','$C00004')
asm+=code
for g,group in enumerate(source['animation_groups']):
 labels=[]
 for p,pose in enumerate(group['poses']):
  label=f'MM_FastPose{g}_{p}';labels.append(label);runs=[]
  previous=group['poses'][(p-1)%len(group['poses'])];atlas=Path('artunc/MM Scenery/Animation Pixels.bin').read_bytes()
  changed=[k for k in range(pose['bytes']//32) if atlas[pose['source_offset']+k*32:pose['source_offset']+(k+1)*32]!=atlas[previous['source_offset']+k*32:previous['source_offset']+(k+1)*32]]
  for tile in range(min(changed),max(changed)+1):
   at=pose['source_offset']+tile*32;src=0xffff9000+at if at<3072 else 0xffffb000+at-3072;dst=remap[pose['destination']+tile]*32
   if runs and runs[-1][0]+runs[-1][2]==src and runs[-1][1]+runs[-1][2]==dst:runs[-1][2]+=32
   else:runs.append([src,dst,32])
  asm+=f'{label}: dc.w {pose["duration"]},{len(runs)}\n'
  for src,dst,size in runs:
   wordsrc=(src&0xffffff)>>1;length=size//2;words=[0x9300|(length&255),0x9400|(length>>8),0x9500|(wordsrc&255),0x9600|((wordsrc>>8)&255),0x9700|((wordsrc>>16)&127),0x4000|(dst&0x3fff),0x80|(dst>>14)]
   asm+=' dc.w '+','.join(f'${v:04X}'for v in words)+'\n'
 asm+=f'MM_FastGroup{g}: dc.w {len(labels)}\n dc.l '+','.join(labels)+'\n'
sets=[]
for stage in source['stages']:
 key=stage['animation_groups']
 if key not in sets:sets.append(key);asm+=f'MM_FastSet{len(sets)-1}: dc.w {len(key)}\n dc.l '+','.join(f'MM_FastGroup{i}'for i in key)+'\n'
Path('TEMPfolder/mm-animation-trim-candidate.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-','TEMPfolder/mm-animation-trim-candidate.asm,TEMPfolder/mm-animation-trim-candidate.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path('TEMPfolder/mm-animation-trim-candidate.bin').read_bytes();assert len(raw)<0xf00;image[base:base+len(raw)]=raw;struct.pack_into('>HI',image,address('MM_AnimateEarly'),0x4ef9,base);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path('TEMPfolder/mm-animation-trim-candidate.32x').write_bytes(image);print('candidate bytes',len(raw))
