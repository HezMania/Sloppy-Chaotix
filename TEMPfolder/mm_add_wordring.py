from pathlib import Path
p=Path('TEMPfolder/mm_wordpixels_native31.py');s=p.read_text();s=s.replace("for kind in('wordpixelsnative',):","for kind in('wordringnative',):").replace("if kind=='wordpixelsnative':","if kind=='wordringnative':")
s=s.replace("w=wrappers;src=sensors","w=wrappers;src=sensors\n rings=(root/'_inc/MM Ring Floor.asm').read_text();rings=rings.replace('lea (v_lvllayout+8).w,a3','lea ($FFFFBB48).w,a3').replace('lea (v_lvllayout+10).w,a3','lea ($FFFFBB4A).w,a3').replace('move.w -4(a3),d0\\n        lsl.w #7,d0','move.w -4(a3),d0').replace('lsr.w #7,d0','lsr.w #6,d0').replace('andi.w #$FF,d0','andi.w #$1FE,d0').replace('move.b (a1,d0.w),d4','move.w (a1,d0.w),d4').replace('        bpl.s MM_RingHeightBlank','        btst #14,d4\\n        beq.s MM_RingHeightBlank').replace('        lsl.w #7,d4\\n','')")
s=s.replace("asm=equ+f''' org $7F000", "asm=equ+' include \"_inc/MM Collision Flags.asm\"\\n'+f''' org $7F000")
s=s.replace(' jmp (NativeLoadLayouts).l\n',' jmp (NativeLoadLayouts).l\n jmp (MM_RingFloorDist).l\n')
s=s.replace("'''+w+src+f'''", "'''+w+src+rings+f'''")
s=s.replace("struct.pack_into('>HI',b,t.address('MM_LoadLayouts'),0x4ef9,0x7f00c);", "struct.pack_into('>HI',b,t.address('MM_LoadLayouts'),0x4ef9,0x7f00c);struct.pack_into('>HI',b,t.address('MM_RingFloorDist'),0x4ef9,0x7f012);")
s=s.replace('mm-wordpixels-native-','mm-wordring-native-');Path('TEMPfolder/mm_wordring_native31.py').write_text(s)
