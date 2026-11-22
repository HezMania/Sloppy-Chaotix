from pathlib import Path
import json,struct,re

def edit(path,old,new):
 p=Path(path);s=p.read_bytes().decode('latin1').replace('\r\n','\n');assert old in s,(path,old);p.write_bytes(s.replace(old,new).encode('latin1'))
edit('sonic.asm','        include "_inc/SSZ Config.asm"\n','')
edit('sonic.asm','        include "_inc/BBZ Zone Config.asm"','        include "_inc/BBZ Zone Config.asm"\n        include "_inc/SSZ Config.asm"\n        include "_inc/SSZ Objects.asm"')
# Compact level list leaves room for all fifteen choices on the 224-line display.
p=Path('_inc/Crackers Frontend.asm');s=p.read_text();a=s.index('        lea (Crackers_TTZ).l,a1',s.index('Crackers_LevelSelect:'));b=s.index('        moveq #0,d6',a)
rows=['Crackers_TTZ','Crackers_Act1','Crackers_Act2','Crackers_Act3',*['Crackers_BBZ'+(str(n) if n>1 else '') for n in range(1,6)],*[f'Crackers_SSZ{n}' for n in range(1,6)],'Crackers_Back']
s=s[:a]+''.join(f'        lea ({name}).l,a1\n        move.w #${0xc414+i*0x80:04X},d0\n        bsr.w Crackers_Text\n' for i,name in enumerate(rows))+s[b:]
s=s.replace('moveq #9,d2','moveq #14,d2').replace('cmpi.w #9,d0','cmpi.w #14,d0').replace('cmpi.w #5,d6','cmpi.w #10,d6').replace('cmpi.w #4,d6','cmpi.w #9,d6')
s=s.replace('        subq.w #4,d0\n        lea (v_bbz_menu_times).w,a0','        subq.w #4,d0\n        lea (v_bbz_menu_times).w,a0\n        cmpi.w #5,d0\n        blo.s @bbzChoice\n        subq.w #5,d0\n        lea (v_ssz_menu_times).w,a0\n        moveq #0,d1\n        move.b (a0,d0.w),d1\n        move.w d1,(v_ssz_time).w\n        ori.w #id_SSZ<<8,d0\n        bra.s @zone\n@bbzChoice:')
s=s.replace('        lea (v_bbz_menu_times).w,a0\n        move.b (a0,d6.w),d1','        lea (v_bbz_menu_times).w,a0\n        move.w d6,d2\n        cmpi.w #5,d2\n        blo.s @timeArray\n        subq.w #5,d2\n        lea (v_ssz_menu_times).w,a0\n@timeArray:\n        move.b (a0,d2.w),d1').replace('move.b d1,(a0,d6.w)','move.b d1,(a0,d2.w)')
s=s.replace('        lsl.w #8,d0\n        addi.w #$C83E,d0','        lsl.w #7,d0\n        addi.w #$C63E,d0')
s=s.replace('        move.b (a0,d6.w),d2','        move.w d6,d2\n        cmpi.w #5,d2\n        blo.s @timePaletteArray\n        subq.w #5,d2\n        lea (v_ssz_menu_times).w,a0\n@timePaletteArray:\n        move.b (a0,d2.w),d2\n        andi.w #6,d2')
s=s.replace('@select:\n        addi.w #$C0,d0','@select:\n        lsr.w #1,d0\n        addi.w #$C0,d0')
s=s.replace("Crackers_Back: dc.b 'BACK',0",''.join(f"Crackers_SSZ{n}: dc.b 'SPEED SLIDER LEVEL {n}',0\n" for n in range(1,6))+"Crackers_Back: dc.b 'BACK',0")
p.write_text(s)
# SSZ unique-object namespace; implementations filled during the object port.
unique=[0x8,0xc8,0x140,0x144,0x158,0x178,0x1e4,0x258,0x264,0x268,0x26c,0x2c0,0x2c8,0x2d8,0x2dc]
slots=[0x43,0x45,0x46,0x47,0x4a,0x4b,0x4c,0x4d,0x4e,0x4f,0x50,0x51,0x52,0x53,0x54];ids=dict(zip(unique,slots))
p=Path('_inc/Object Pointers.asm');s=p.read_text();lines=s.splitlines();num=0
for i,line in enumerate(lines):
 if re.search(r'\bdc.l\b',line):
  num+=1
  if num in slots:
   assert 'NullObject' in line,(num,line);kind=unique[slots.index(num)];lines[i]=line.replace('NullObject',f'SSZ_Obj{kind:03X}')
p.write_text('\n'.join(lines)+'\n')
objects='';archive='';tables='SSZ_ObjectLists:\n'
for n in range(1,6):
 tables+='        dc.l '+','.join(f'SSZ_Objects{n}_{t}' for t in range(4))+'\n'
 for t,name in enumerate(('Morning','Day','Sunset','Night')):
  original=list(struct.iter_unpack('>4H',(Path('../chaotix-master/src/stages/speed_slider')/f'Objects ({n}, {name}).bin').read_bytes()[:-2]));out=[]
  for x,y,k,sub in original:
   if k in ids:obj,st=ids[k],sub&255
   elif k==0x24:obj,st=14+((sub&255)>>4),((sub>>8)<<4)|(sub&15)
   elif k==0x10c:obj,st=0x26,{0:10,1:3,2:4,3:5,4:13,5:11,6:12,8:6}.get(sub&255,6)
   elif k==0x164:obj,st=4,sub>>8
   elif k in (0x54,0x58,0x5c,0x60):obj,st=0x36,0x10 if k in (0x5c,0x60) else 0;y|={0x54:0,0x58:0x8000,0x5c:0,0x60:0x4000}[k]
   elif k==0x30:obj,st=0x79,1
   elif k==0x1c8:obj,st=0x0d,0
   elif k==0x274:obj,st=0x2f,sub&255
   elif k==0x168:continue
   else:raise AssertionError(hex(k))
   out.append((x,y,obj|128,st))
  assert len(out)<=255
  file=f'objpos/ssz{n}-{name.lower()}.bin';Path(file).write_bytes(b''.join(struct.pack('>HHBB',*o) for o in sorted(out))+bytes.fromhex('ffff00000000'))
  archive+=f'SSZ_Objects{n}_{t}: incbin "{file}"\n        even\n'
Path('_inc/SSZ Objects.asm').write_text(''.join(f'SSZ_Obj{k:03X}:\n        rts\n' for k in unique))
p=Path('_inc/SSZ Config.asm');p.write_text(p.read_text()+tables)
p=Path('_inc/SSZ Archive.asm');p.write_text(p.read_text()+archive)
# Track field preserves source kinds for object and rendering validation.
Path('levels/ssz-object-ids.json').write_text(json.dumps({hex(k):v for k,v in ids.items()},indent=2)+'\n')
# Extend ancillary zone tables; diagnostics reveal any missed legacy tables.
edit('sonic.asm','MusicList2:\n\t\tdc.b\tbgm_TTZ,bgm_GHZ,bgm_BBZ','MusicList2:\n\t\tdc.b\tbgm_TTZ,bgm_GHZ,bgm_BBZ,bgm_BBZ')
