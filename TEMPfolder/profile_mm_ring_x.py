import os,sys,re,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
from build_ring_loss_velocities import velocities
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());text=Path('_incObj/25 & 37 Rings.asm').read_text();code='RLoss_Count:'+text.split('RLoss_Count:',1)[1].split('RLoss_Collect:',1)[0]
code=code.replace('        lea RLoss_LaunchVelocities(pc),a3','        lea RLoss_LaunchVelocities(pc),a3\n        lea RLoss_LaunchXVelocities(pc),a4')
code=code.replace('        move.l (a3)+,obVelX(a1)','        move.l (a3)+,obVelX(a1)\n        move.l (a4)+,$30(a1)')
code=code.replace('        move.w obVelX(a0),d0\n        ext.l d0\n        asl.l #8,d0','        move.l $30(a0),d0')
code=code.replace('sfx\tsfx_RingLoss,0,0,0','move.w #sfx_RingLoss,d0\n        jsr (PlaySound_Special).l')
code=code.replace('beq.s\tRLoss_Delete','bne.s @aliveTime\n        jmp (RLoss_Delete).l\n@aliveTime:').replace('bcs.s\tRLoss_Delete','bcc.s @aliveBounds\n        jmp (RLoss_Delete).l\n@aliveBounds:')
asm=' org $7F000\nHybrid32X equ 1\n'
for token in sorted(set(re.findall(r'\b(v_\w+|f_ringcount|v_lifecount|ob\w+|object_size|RingLoss|Map_Ring|sfx_RingLoss|PlaySound_Special|RLoss_FloorDist|RLoss_Delete|Mars_QueueLostRing|DisplaySprite)\b',code))):asm+=f'{token} equ ${address(token):X}\n'
asm+=code+'\nRLoss_LaunchVelocities:\n'+''.join(' dc.w $%04X,$%04X\n'%v for v in velocities())+'RLoss_LaunchXVelocities:\n'+''.join(' dc.l $%08X\n'%(((x if x<32768 else x-65536)<<8)&0xffffffff)for x,y in velocities())
name='TEMPfolder/mm-ring-x-cache';Path(name+'.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin,,'+name+'.lst'],capture_output=True);assert not p.returncode,p.stdout
raw=Path(name+'.bin').read_bytes();assert len(raw)<0xf00;assert image[0x7f000:0x7f000+len(raw)]==b'\xff'*len(raw);image[0x7f000:0x7f000+len(raw)]=raw;listing=Path(name+'.lst').read_text();newbounce=int(re.search(r'^([0-9A-F]{8})[^\n]*\bRLoss_Bounce:',listing,re.M)[1],16)
struct.pack_into('>HI',image,address('RLoss_Count'),0x4ef9,0x7f000);struct.pack_into('>HI',image,address('RLoss_Bounce'),0x4ef9,newbounce);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image);print(len(raw),hex(newbounce))
