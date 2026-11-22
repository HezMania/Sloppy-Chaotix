from pathlib import Path
import struct,sys
B=Path('../chaotix-master/src/mars/sh2_program.bin').read_bytes()
def sx(v,b):return v-(1<<b)if v>>(b-1)else v
def dec(pc):
 w=int.from_bytes(B[pc:pc+2],'big');h=w>>12;n=w>>8&15;m=w>>4&15;l=w&15
 if w in {9:0,11:0,8:0,0x18:0,0x19:0,0x28:0,0x2B:0}:return {9:'nop',11:'rts',8:'clrt',0x18:'sett',0x19:'div0u',0x28:'clrmac',0x2B:'rte'}[w]
 if h==0xD:
  a=((pc+4)&~3)+(w&255)*4;v=int.from_bytes(B[a:a+4],'big');return f'mov.l @({a:04X},pc),r{n} ; ${v:08X}'
 if h==9:
  a=pc+4+(w&255)*2;return f'mov.w @({a:04X},pc),r{n} ; ${int.from_bytes(B[a:a+2],"big"):04X}'
 if h==0xE:return f'mov #{sx(w&255,8)},r{n}'
 if h==7:return f'add #{sx(w&255,8)},r{n}'
 if h in (0xA,0xB):return f'{"bra"if h==10 else"bsr"} ${pc+4+sx(w&4095,12)*2:04X}'
 if h==8 and n in (9,11,13,15):return f'{ {9:"bt",11:"bf",13:"bt/s",15:"bf/s"}[n]} ${pc+4+sx(w&255,8)*2:04X}'
 if h==6:return f'{["mov.b @r","mov.w @r","mov.l @r"][l]}{m},r{n}'if l<3 else f'mov r{m},r{n}'if l==3 else f'mov.{"bwl"[l-4]} @r{m}+,r{n}'if l<7 else f'{ {7:"not",8:"swap.b",9:"swap.w",10:"negc",11:"neg",12:"extu.b",13:"extu.w",14:"exts.b",15:"exts.w"}[l]} r{m},r{n}'
 if h==2:
  if l<3:return f'mov.{"bwl"[l]} r{m},@r{n}'
  if 4<=l<=6:return f'mov.{"bwl"[l-4]} r{m},@-r{n}'
  return f'{ {7:"div0s",8:"tst",9:"and",10:"xor",11:"or",12:"cmp/str",13:"xtrct",14:"mulu.w",15:"muls.w"}.get(l,"???")} r{m},r{n}'
 if h in (1,5):return f'mov.l r{m},@({l*4},r{n})'if h==1 else f'mov.l @({l*4},r{m}),r{n}'
 if h==3:return f'{ {0:"cmp/eq",2:"cmp/hs",3:"cmp/ge",4:"div1",5:"dmulu.l",6:"cmp/hi",7:"cmp/gt",8:"sub",10:"subc",11:"subv",12:"add",13:"dmuls.l",14:"addc",15:"addv"}.get(l,"???")} r{m},r{n}'
 if h==4:
  k=w&255;op={0:"shll",1:"shlr",4:"rotl",5:"rotr",8:"shll2",9:"shlr2",0x18:"shll8",0x19:"shlr8",0x28:"shll16",0x29:"shlr16",0x10:"dt",0x11:"cmp/pz",0x15:"cmp/pl",0x20:"shal",0x21:"shar",0x24:"rotcl",0x25:"rotcr",0x0B:"jsr @",0x2B:"jmp @",0x0E:"ldc sr,",0x2E:"ldc vbr,"}.get(k)
  if op:return f'{op}r{n}'
  if k in (2,0x12,0x22):return f'sts.l { {2:"mach",0x12:"macl",0x22:"pr"}[k]},@-r{n}'
  if k in (6,0x16,0x26):return f'lds.l @r{n}+, { {6:"mach",0x16:"macl",0x26:"pr"}[k]}'
 if h==0:
  if l in (4,5,6):return f'mov.{"bwl"[l-4]} r{m},@(r0,r{n})'
  if l in (12,13,14):return f'mov.{"bwl"[l-12]} @(r0,r{m}),r{n}'
  if w&255==0x29:return f'movt r{n}'
  if w&255 in (0x0A,0x1A,0x2A):return f'sts { {0xA:"mach",0x1A:"macl",0x2A:"pr"}[w&255]},r{n}'
 if h==0xC:
  if n in (8,9,10,11):return f'{ {8:"tst",9:"and",10:"xor",11:"or"}[n]} #${w&255:X},r0'
  if n==7:return f'mova ${((pc+4)&~3)+(w&255)*4:04X},r0'
 if h==8 and n in (0,1,4,5):return f'mov.{"b"if n%4==0 else"w"} '+(f'r0,@({l*(1 if n%4==0 else 2)},r{m})'if n<4 else f'@({l*(1 if n%4==0 else 2)},r{m}),r0')
 if h==8 and n==8:return f'cmp/eq #{sx(w&255,8)},r0'
 return f'dc.w ${w:04X}'
if __name__=='__main__':
 a=int(sys.argv[1],16);b=int(sys.argv[2],16)
 for p in range(a,b,2):print(f'{p:04X}: {B[p:p+2].hex()} {dec(p)}')

