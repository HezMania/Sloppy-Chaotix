from pathlib import Path
import re
root=Path.cwd();src=(root/'../Sonic 2/s2.asm').read_text()
def section(a,b):return src[src.index(a+'\n'):src.index(b+'\n')]
parts=[]
parts.append(section('SolidObject_Always_SingleCharacter:','; unused/dead code for some SolidObject check'))
# The two-character convenience entry is deliberately excluded: A1 is explicit.
parts[0]=re.sub(r'SlopedSolid:\n.*?SlopedSolid_SingleCharacter:', 'SlopedSolid_SingleCharacter:',parts[0],flags=re.S)
parts.append(section('SlopedSolid_cont:','; unused/dead code\n; loc_19988: SolidObject_Unk_cont:'))
parts.append(section('SolidObject_cont:','; unused/dead code.\n; loc_19C0E:'))
body='\n'.join(parts)
# Springs do not use the launcher's extra four-pixel landing tolerance.
body=re.sub(r'\tcmpi.b\t#ObjID_LauncherSpring,id\(a0\).*?\tbra.s\tSolidObject_TestClearPush', '\tbra.w\tSolidObject_TestClearPush',body,flags=re.S)
body=body.replace('\tmvabs.w\td0,d4','\tmove.w d0,d4\n\tbpl.w Spring2_AbsDone\n\tneg.w d4\nSpring2_AbsDone:')
replacements={'x_pos':'obX','y_pos':'obY','x_vel':'obVelX','y_vel':'obVelY','inertia':'obInertia','y_radius':'obHeight','render_flags':'obRender','status':'obStatus','routine':'obRoutine','anim':'obAnim','width_pixels':'obActWid','obj_control':'$33','Debug_placement_mode':'v_debuguse','KillCharacter':'KillSonic','pushing_bit_delta':'2','p1_standing_bit':'3','p1_touch_side_bit':'0','p1_touch_bottom_bit':'2','p1_touch_top_bit':'4','AniIDSonAni_Roll':'id_Roll','AniIDSonAni_Run':'id_Run','RideObject_SetRide':'Spring2_SetRide'}
for a,b in replacements.items():body=re.sub(r'\b'+a+r'\b',b,body)
# All original helper symbols receive a private prefix; external calls are absolute.
labels=set(re.findall(r'^([A-Za-z_]\w*):',body,re.M))
for label in sorted(labels,key=len,reverse=True):body=re.sub(r'\b'+label+r'\b','Spring2_'+label,body)
# Ride helper is supplied below, not accidentally prefixed twice.
body=body.replace('Spring2_Spring2_AbsDone','Spring2_AbsDone')
body=body.replace('jsr\t(KillSonic).l','jsr\t(KillSonic).l')
# Anonymous forward labels are resolved so the legacy assembler needs no +/- dialect.
lines=body.splitlines();n=0
for i,line in enumerate(lines):
 if line.strip()=='+':
  n+=1;name=f'Spring2_Forward{n}';lines[i]=name+':'
  for j in range(i-1,-1,-1):
   if lines[j].strip()=='+':break
   lines[j]=re.sub(r'([,\s])\+(?=\s*(?:;.*)?$)',r'\1'+name,lines[j])
body='\n'.join(lines)
# Conservative word branches prevent growth from overflowing old short branches.
body=re.sub(r'\b(b(?:ra|sr|eq|ne|mi|pl|hi|hs|lo|ls|cc|cs|ge|gt|le|lt))\.s\b',r'\1.w',body)
(root/'_inc/Sonic 2 Spring Collision.asm').write_text('; Sonic2 SolidObject_Always_SingleCharacter and SlopedSolid_SingleCharacter.\n; Explicit A1; independent standing bits3/4 and pushing bits5/6.\n; Source: s2.asm 32214..32760. Only engine field/ride/reset interfaces adapted.\n'+body+'\n')
