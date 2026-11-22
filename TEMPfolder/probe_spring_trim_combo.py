import sys,inspect,subprocess,json,re,struct,os
from pathlib import Path
R=Path.cwd();T=R/'TEMPfolder/spring-trim';T.mkdir(exist_ok=True);sys.path.insert(0,str(R/'tools'));import build_32x_objects as ob
source=inspect.getsource(ob.build_objects).replace('frame>=4','frame>=1');scope=dict(ob.__dict__);exec(source,scope);report=json.loads((R/'32x/generated/object-frame-report.json').read_text());scope['build_objects'](R,T,[n for n in report['palette_slots']if n>=100])
def unpack(data,count):
 out=bytearray();i=0
 while len(out)<(count+1)//2:
  t=data[i];i+=1
  if t<128:n=t+1;out.extend(data[i:i+n]);i+=n
  elif t<192:n=(t&63)+3;out.extend([data[i]]*n);i+=1
  else:
   n=(t&63)+4;d=int.from_bytes(data[i:i+2],'big');i+=2
   for j in range(n):out.append(out[-d])
 return bytes(v for b in out for v in(b>>4,b&15))[:count]
for who,ids in [('sonic',{64}),('tails',{89,90})]:
 text=(R/f'32x/generated/{who}-frames.asm').read_text();data=(R/f'32x/generated/{who}-pixels.bin').read_bytes();records=list(re.finditer(r'dc.l '+who.capitalize()+r'Pixels\+(\d+)\s+dc.w (-?\d+),(-?\d+),(\d+),(\d+)\s+dc.l 0',text));assert len(records)>=max(ids)+1
 edits=[];extra=''
 for frame in ids:
  m=records[frame];offset,x,y,w,h=map(int,m.groups());raw=unpack(data[offset:],w*h);bounds=[]
  for row in range(h):
   ink=[i for i,v in enumerate(raw[row*w:(row+1)*w])if v];bounds.extend((min(ink),max(ink)-min(ink)+1)if ink else(0,w))
  normal=[];mirror=[]
  for i in range(0,len(bounds),2):
   left,count=bounds[i:i+2];assert 0<count<=w and 0<=left<128;other=w-left-count;normal.extend((left,left,count));mirror.extend((other,(-other)&255,count))
  bounds=normal+mirror
  label='SpringTrim'+who.capitalize()+str(frame);edits.append((m.start(),m.end(),m[0][:-1]+label));extra+='\n'+label+':\n'+''.join('        dc.b '+','.join(map(str,bounds[i:i+16]))+'\n'for i in range(0,len(bounds),16))+'        cnop 0,4\n';print(who,frame,w,h,'outeralpha',sum(w-bounds[i+1]for i in range(0,len(bounds),2)),flush=True)
 for start,end,value in sorted(edits,reverse=True):text=text[:start]+value+text[end:]
 (T/f'{who}-frames.asm').write_text(text+extra)
s=(R/'32x/sh2.asm').read_text();s=s.replace('DrawFlat:\n',"""DrawFlat:
        mov.l @(56,r6),r0
        mov.l @(12,r0),r12
        tst r12,r12
        bt SpringTrimPrepared
        mov.l #Command,r1
        mov.w @(2,r1),r0
        tst #33,r0
        bf SpringTrimDisabled
        mov.l @(40,r6),r0
        cmp/pz r0
        bf SpringTrimDisabled
        mov.l @(52,r6),r1
        add r1,r0
        mov.w #320,r1
        cmp/gt r1,r0
        bt SpringTrimDisabled
        mov.l @(44,r6),r0
        cmp/pz r0
        bf SpringTrimDisabled
        mov.l @(36,r6),r1
        add r1,r0
        mov.w #224,r1
        cmp/gt r1,r0
        bf SpringTrimPrepared
SpringTrimDisabled:
        mov #0,r12
SpringTrimPrepared:
        mov.l #SpringTrimCursor,r0
        mov.l r12,@r0
""",1)
s=s.replace('        mov r9,r11\n        ; Clip once per row.', '        mov r9,r11\n        tst r12,r12\n        bt SpringTrimRowReady\n        mov.b @r12+,r0\n        extu.b r0,r0\n        add r0,r11\n        add r0,r13\n        add r0,r8\n        mov.b @r12+,r0\n        extu.b r0,r7\n        tst r7,r7\n        bf SpringTrimRowReady\n        bra FlatNextRow\n        nop\nSpringTrimRowReady:\n        ; Clip once per row.',1)
s=s.replace('        mov r9,r11\n        tst r12,r12','        mov r9,r11\n        mov.l #SpringTrimCursor,r0\n        mov.l @r0,r12\n        tst r12,r12',1)
s=s.replace('        extu.b r0,r7\n        tst r7,r7','        extu.b r0,r7\n        mov.l #SpringTrimCursor,r0\n        mov.l r12,@r0\n        tst r7,r7',1)
s=s.replace('        mov.l #SpringTrimCursor,r0\n        mov.l r12,@r0\n','',1)
s=s.replace('        add r0,r9\n        mov.l @(4,r6),r3','        add r0,r9\n        mov.l r12,@(12,r6) ; flat U-start is consumed; now the row-alpha cursor.\n        mov.l @(4,r6),r3',1)
s=s.replace('        mov.l #SpringTrimCursor,r0\n        mov.l @r0,r12','        mov.l @(12,r6),r12',1)
s=s.replace('        mov.l #SpringTrimCursor,r0\n        mov.l r12,@r0','        mov.l r12,@(12,r6)',1)
s=s.replace('        mov.w @(2,r1),r0\n        tst #33,r0\n        bf SpringTrimDisabled','        mov.w @(2,r1),r0\n        extu.w r0,r0\n        mov r0,r1\n        shlr8 r1\n        tst r1,r1\n        bf SpringTrimDisabled\n        tst #33,r0\n        bf SpringTrimDisabled',1)

s=s.replace('        tst #33,r0\n        bf SpringTrimDisabled','        tst #32,r0\n        bf SpringTrimDisabled\n        tst #1,r0\n        bt SpringTrimViewReady\n        mov.l @(8,r6),r0\n        mov r0,r1\n        shll r0\n        add r1,r0\n        add r0,r12\nSpringTrimViewReady:',1)
s=s.replace('        mov.b @r12+,r0\n        extu.b r0,r0\n        add r0,r11\n        add r0,r13\n        add r0,r8\n        mov.b @r12+,r0\n        extu.b r0,r7','        mov.b @r12+,r0\n        add r0,r13\n        add r0,r8\n        mov.b @r12+,r0\n        add r0,r11\n        mov.b @r12+,r7',1)
s=s.replace('        tst r7,r7\n        bf SpringTrimRowReady\n        bra FlatNextRow\n        nop\nSpringTrimRowReady:','SpringTrimRowReady:',1)
s=s.replace('        bf FlatClearBytes\n        mov r11,r0','        bf FlatReverseBytes\n        mov r11,r0',1)
s=s.replace('FlatClearBytes:\n',"""FlatReverseBytes:
        mov r8,r0
        tst #1,r0
        bt FlatReversePairs
        mov.b @r11,r0
        mov.b r0,@r8
        add #-1,r11
        add #1,r8
        add #-1,r5
FlatReversePairs:
        mov r5,r4
        shlr r4
        tst r4,r4
        bt FlatClearByteTail
        mov r11,r0
        tst #1,r0
        bt FlatReverseEven
        add #-1,r11
FlatReverseWord:
        mov.w @r11,r0
        swap.b r0,r0
        mov.w r0,@r8
        add #-2,r11
        add #2,r8
        dt r4
        bf FlatReverseWord
        add #1,r11
        bra FlatClearByteTail
        nop
FlatReverseEven:
        mov.b @r11,r0
        shll8 r0
        mov r0,r3
FlatReverseCarry:
        add #-2,r11
        mov.w @r11,r0
        mov r0,r2
        extu.b r0,r0
        or r3,r0
        mov.w r0,@r8
        mov r2,r3
        shlr8 r3
        shll8 r3
        add #2,r8
        dt r4
        bf FlatReverseCarry
        bra FlatClearByteTail
        nop
FlatClearBytes:
""",1)
s=s.replace('        bsr RestoreHud\n        nop','        bsr MergeActorRects\n        nop\n        bsr RestoreHud\n        nop',1)
s=s.replace('RestoreActors:\n','MergeActorRects:\n        mov.l #Banks,r4\n        mov r13,r0\n        shll2 r0\n        shll2 r0\n        shll2 r0\n        add r0,r4\n        mov.l @(12,r4),r0\n        tst r0,r0\n        bt MergeActorReturn\n        mov r0,r5\n        shlr16 r5\n        extu.w r0,r6\n        mulu.w r5,r6\n        sts macl,r7\n        mov.l @(28,r4),r0\n        tst r0,r0\n        bt MergeActorReturn\n        mov r0,r1\n        shlr16 r1\n        extu.w r0,r0\n        mulu.w r1,r0\n        sts macl,r0\n        add r0,r7\n        mov.l @(4,r4),r2\n        mov.l @(8,r4),r3\n        add r2,r5\n        add r3,r6\n        mov.l @(20,r4),r0\n        cmp/ge r2,r0\n        bt MergeActorXMin\n        mov r0,r2\nMergeActorXMin:\n        mov.l @(28,r4),r1\n        shlr16 r1\n        add r0,r1\n        cmp/gt r5,r1\n        bf MergeActorXMax\n        mov r1,r5\nMergeActorXMax:\n        mov.l @(24,r4),r0\n        cmp/ge r3,r0\n        bt MergeActorYMin\n        mov r0,r3\nMergeActorYMin:\n        mov.l @(28,r4),r1\n        extu.w r1,r1\n        add r0,r1\n        cmp/gt r6,r1\n        bf MergeActorYMax\n        mov r1,r6\nMergeActorYMax:\n        sub r2,r5\n        sub r3,r6\n        mulu.w r5,r6\n        sts macl,r0\n        cmp/hi r7,r0\n        bt MergeActorReturn\n        mov.l r2,@(4,r4)\n        mov.l r3,@(8,r4)\n        mov r5,r0\n        shll16 r0\n        or r6,r0\n        mov.l r0,@(12,r4)\n        mov #0,r0\n        mov.l r0,@(28,r4)\nMergeActorReturn:\n        rts\n        nop\n        lits\n\nRestoreActors:\n',1)
s=s.replace('32x/generated/object-frames.asm','TEMPfolder/spring-trim/object-frames.asm').replace('32x/generated/object-pixels.bin','TEMPfolder/spring-trim/object-pixels.bin').replace('32x/generated/sonic-frames.asm','TEMPfolder/spring-trim/sonic-frames.asm').replace('32x/generated/tails-frames.asm','TEMPfolder/spring-trim/tails-frames.asm');(T/'shader.asm').write_text(s)
p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','TEMPfolder/spring-trim/shader.asm,TEMPfolder/spring-trim/sh2.bin,,TEMPfolder/spring-trim/sh2.lst'],capture_output=True);assert p.returncode==0,(p.stdout,p.stderr)
rom=bytearray((R/'TEMPfolder/spring2-release6.32x').read_bytes());lst=(R/'TEMPfolder/spring2-release6.lst').read_text();at=int(re.search(r'^([0-9A-F]+)[^\n]*\bMars_SH2Program:',lst,re.M)[1],16);data=(T/'sh2.bin').read_bytes();assert len(data)<=258048;rom[at:at+len(data)]=data;tag=rom.index(b'SONIC ENGINE 32X');struct.pack_into('>I',rom,tag+28,len(data));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(T/'trim.32x').write_bytes(rom);print('BYTES',len(data),flush=True)
os.environ.update(ENGINE_TEST_ROM=str(T/'trim.32x'),ENGINE_TEST_LISTING=str(R/'TEMPfolder/spring2-release6.lst'),ENGINE_TEST_SH2_LISTING=str(T/'sh2.lst'));import test_spring2_busy as test;test.scenario('auto',0,int(sys.argv[1])if len(sys.argv)>1 else 3,'launch')
