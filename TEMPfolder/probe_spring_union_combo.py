import sys,inspect,subprocess,json,re,struct,os
from pathlib import Path
R=Path.cwd();T=R/'TEMPfolder/spring-union';T.mkdir(exist_ok=True);sys.path.insert(0,str(R/'tools'));import build_32x_objects as ob
source=inspect.getsource(ob.build_objects).replace('frame>=4','frame>=3');scope=dict(ob.__dict__);exec(source,scope);report=json.loads((R/'32x/generated/object-frame-report.json').read_text());scope['build_objects'](R,T,[n for n in report['palette_slots']if n>=100])
s=(R/'32x/sh2.asm').read_text().replace('''        bsr RestoreHud
        nop''','''        bsr MergeActorRects
        nop
        bsr RestoreHud
        nop''',1)
helper='''MergeActorRects:
        mov.l #Banks,r4
        mov r13,r0
        shll2 r0
        shll2 r0
        shll2 r0
        add r0,r4
        mov.l @(12,r4),r0
        tst r0,r0
        bt MergeActorReturn
        mov r0,r5
        shlr16 r5
        extu.w r0,r6
        mulu.w r5,r6
        sts macl,r7
        mov.l @(28,r4),r0
        tst r0,r0
        bt MergeActorReturn
        mov r0,r1
        shlr16 r1
        extu.w r0,r0
        mulu.w r1,r0
        sts macl,r0
        add r0,r7
        mov.l @(4,r4),r2
        mov.l @(8,r4),r3
        add r2,r5
        add r3,r6
        mov.l @(20,r4),r0
        cmp/ge r2,r0
        bt MergeActorXMin
        mov r0,r2
MergeActorXMin:
        mov.l @(28,r4),r1
        shlr16 r1
        add r0,r1
        cmp/gt r5,r1
        bf MergeActorXMax
        mov r1,r5
MergeActorXMax:
        mov.l @(24,r4),r0
        cmp/ge r3,r0
        bt MergeActorYMin
        mov r0,r3
MergeActorYMin:
        mov.l @(28,r4),r1
        extu.w r1,r1
        add r0,r1
        cmp/gt r6,r1
        bf MergeActorYMax
        mov r1,r6
MergeActorYMax:
        sub r2,r5
        sub r3,r6
        mulu.w r5,r6
        sts macl,r0
        cmp/hi r7,r0
        bt MergeActorReturn
        mov.l r2,@(4,r4)
        mov.l r3,@(8,r4)
        mov r5,r0
        shll16 r0
        or r6,r0
        mov.l r0,@(12,r4)
        mov #0,r0
        mov.l r0,@(28,r4)
MergeActorReturn:
        rts
        nop
        lits
'''
s=s.replace('RestoreActors:\n',helper+'\nRestoreActors:\n',1).replace('32x/generated/object-frames.asm','TEMPfolder/spring-union/object-frames.asm').replace('32x/generated/object-pixels.bin','TEMPfolder/spring-union/object-pixels.bin');(T/'shader.asm').write_text(s)
s=s.replace("        add #-3,r5\n        bra RestoreTextureWrap","        add #-4,r5\n        tst r5,r5\n        bt RestoreTextureNextRow\n        bra RestoreTextureWrap",1).replace("        add #4,r2\nRestoreTextureWrap:","        add #4,r2\n        add #-1,r5\nRestoreTextureWrap:",1).replace("RestoreTextureCount:\n        dt r5\n        bf RestoreTexturePixel\n        mov.w #512,r0","RestoreTextureCount:\n        tst r5,r5\n        bf RestoreTexturePixel\nRestoreTextureNextRow:\n        mov.w #512,r0",1);(T/'shader.asm').write_text(s)
p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','TEMPfolder/spring-union/shader.asm,TEMPfolder/spring-union/sh2.bin,,TEMPfolder/spring-union/sh2.lst'],capture_output=True);assert p.returncode==0,(p.stdout,p.stderr)
rom=bytearray((R/'TEMPfolder/spring2-release6.32x').read_bytes());lst=(R/'TEMPfolder/spring2-release6.lst').read_text();at=int(re.search(r'^([0-9A-F]+)[^\n]*\bMars_SH2Program:',lst,re.M)[1],16);data=(T/'sh2.bin').read_bytes();assert len(data)<=258048;rom[at:at+len(data)]=data;tag=rom.index(b'SONIC ENGINE 32X');struct.pack_into('>I',rom,tag+28,len(data));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(T/'union.32x').write_bytes(rom);print('BYTES',len(data),flush=True)
os.environ.update(ENGINE_TEST_ROM=str(T/'union.32x'),ENGINE_TEST_LISTING=str(R/'TEMPfolder/spring2-release6.lst'),ENGINE_TEST_SH2_LISTING=str(T/'sh2.lst'));import test_spring2_busy as test;test.scenario('auto',0,int(sys.argv[1])if len(sys.argv)>1 else 3,'launch')
