"""Import the original Egg Barrier controller; engine adapters live separately.

The 64-byte Chaotix record occupies bytes8..71 of an S3K74-byte slot.
Source labels remain recognizable for comparison with the reference listing.
"""
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REF=ROOT.parent/'chaotix-master'

def main():
 s=(REF/'src/main.asm').read_text()
 body=s[s.index('\noff_8B88F4:'):s.index('\noff_8BA896:')]
 # These resource declarations describe the same triangle/quad handled by
 # our resident rasterizer; no reference command queue or mesh allocator.
 a=body.index('\tclr.w\t4(a6)',body.index('loc_8B8974:'))
 b=body.index('\tmove.w\tcam_x_target,8(a6)',a)
 body=body[:a]+'\tclr.w\t4(a6)\n'+body[b:]
 body=body.replace('blt.s\tloc_8B8E7C','blt.w\tloc_8B8E7C')
 body=body.replace('\taddi.l\t#$2710,score','\tmove.w\t#1000,d0\n\tjsr\tAddPoints')
 body=body.replace('\tbtst\t#4,$25(a0)','\tbsr.w\tEB_IsAttacking')
 # Adapt only the player-side overlap routine. All boss states, motions,
 # angular steps, original frame scripts and shield topology are retained.
 body+='\n'+s[s.index('\nsub_9D1F6C:'):s.index('\nsub_9D1FF2:')]
 labels=set(re.findall(r'^(\w+):',body,re.M))
 external=set(re.findall(r'\b(?:word|byte|unk|off)_[A-F0-9]+\b',body))-labels
 aliases={'cam_x_target':'v_screenposx','cam_y_target':'v_screenposy',
  'time_of_day':'v_mm_time','p1_object':'EB_PlayerPointer','p2_object':'EB_PartnerPointer',
  'byte_FFE004':'v_framecount','SFX_31':'sfx_HitBoss','SFX_BOSS_HIT':'sfx_HitBoss',
  'AllocateObject':'EB_Allocate','DeleteObject':'EB_Delete','GetFreeObjectsLeft':'EB_FreeCount',
  'MoveObject':'EB_Move','CalcSine':'EB_Sine','PlaySound':'EB_Sound',
  'LoadMarsPalette':'EB_NoOp','sub_882EF8':'EB_NoOp','sub_882F1C':'EB_NoOp',
  'sub_8B4B36':'EB_NoOp','sub_8B4B6C':'EB_NoOp','sub_891058':'EB_Finish',
  'sub_8B4AB8':'EB_OverlapBounce','sub_88FBB2':'EB_Hurt',
  'sub_8905FA':'RandomNumber','sub_8F5558':'EB_Floor',
  'sub_9D1FF2':'EB_PointOverlap','sub_9D1F6C':'EB_Animate'}
 aliases.update({name:'EB_'+name for name in labels|external if name not in ('byte_FFE004','sub_9D1F6C')})
 body=body.replace('moveq\t#SFX_31,d0','moveq\t#-84,d0').replace('moveq\t#SFX_BOSS_HIT,d0','moveq\t#-84,d0')
 for old,new in sorted(aliases.items(),key=lambda x:-len(x[0])):
  body=re.sub(r'\b'+old+r'\b',new,body)
 # Relocated geometry pointer records originally contain absolute RAM words.
 body=body.replace('EB_unk_8B99D0:\n'+body.split('EB_unk_8B99D0:\n',1)[1].split('; ===============',1)[0],
  'EB_unk_8B99D0:\n'+''.join(' dc.w '+','.join(f'EB_Work+${a-0xFBC0:X}' for a in row)+'\n'for row in (
   (0xFBE8,0xFC10,0xFC14,0xFBEC),(0xFC10,0xFBF0,0xFBF4,0xFC14),
   (0xFBF0,0xFC00,0xFC04,0xFBF4),(0xFBE8,0xFC08,0xFC0C,0xFBEC),
   (0xFC08,0xFBF8,0xFBFC,0xFC0C),(0xFBF8,0xFC00,0xFC04,0xFBFC))))
 lines=['; Derived from Chaotix main.asm off_8B88F4..off_8BA896.',
  '; Regenerate with tools/import_egg_barrier.py; adapters: Egg Barrier.asm.']
 for line in body.splitlines():
  if line.strip() and not line.lstrip().startswith(';'):lines.append(line)
 for name in sorted(external):
  if name=='byte_FFE004':continue
  address=int(name.split('_')[1],16)
  if 0xFFFBC0<=address<=0xFFFC32:lines.append(f'EB_{name}: equ EB_Work+${address-0xFFFBC0:X}')
 # Original pointer-relative animation and palette tables, byte-for-byte.
 rom=(REF/'out/chaotix.32x').read_bytes()
 for start,end,names in ((0x9D38EA,0x9D3B06,['off_9D38EA','unk_9D3AF2']),
  (0x9D3B50,0x9D3C1E,['unk_9D3B50','off_9D3B6A','off_9D3B9A','off_9D3BC4','off_9D3BE8']),
  (0x892F92,0x892FF6,['unk_892F92'])):
  filename=f'egg-source-{start:X}.bin';(ROOT/'32x/generated'/filename).write_bytes(rom[start-(0x880000 if start<0x900000 else 0x700000):end-(0x880000 if end<0x900000 else 0x700000)])
  lines+=[' even',f'EB_Data_{start:X}: incbin "32x/generated/{filename}"']
  lines += [f'EB_{n}: equ EB_Data_{start:X}+${int(n.split("_")[1],16)-start:X}'for n in names]
 for name in ('word_881BDE','word_881C1E','word_881C5E','word_881C9E','unk_9D8A6C','unk_9D8ACA'):
  lines.append(f'EB_{name}: equ EB_NoOp')
 (ROOT/'_inc/Egg Barrier Source.asm').write_text('\n'.join(lines)+'\n')

if __name__=='__main__':main()
