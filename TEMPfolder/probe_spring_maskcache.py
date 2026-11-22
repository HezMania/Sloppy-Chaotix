import sys,inspect,subprocess,json,re,struct,os
from pathlib import Path
R=Path.cwd();T=R/'TEMPfolder/spring-cache';T.mkdir(exist_ok=True);sys.path.insert(0,str(R/'tools'));import build_32x_objects as ob
source=inspect.getsource(ob.build_objects).replace('frame>=4','frame>=3');scope=dict(ob.__dict__);exec(source,scope);report=json.loads((R/'32x/generated/object-frame-report.json').read_text());scope['build_objects'](R,T,[n for n in report['palette_slots']if n>=100])
s=(R/'32x/sh2.asm').read_text()
s=s.replace("        mov.l #ActorMaskCache,r1\n        mov #-1,r0\n        mov.l r0,@r1\n",'',1)
s=s.replace("DrawActors:\n        sts.l pr,@-r15", """DrawActors:
        sts.l pr,@-r15
        mov.l #ActorMaskCache,r1
        mov #-1,r0
        mov #4,r2
ActorMaskFrameReset:
        mov.l r0,@r1
        add #68,r1
        dt r2
        bf ActorMaskFrameReset""",1)
s=s.replace("        mov.l #ActorMaskCache,r1\n        mov.l @r1,r2", """        mov.l #ActorMaskCache,r1
        mov r0,r7
        and #3,r0
        mov #68,r2
        mulu.w r2,r0
        sts macl,r0
        add r0,r1
        mov r7,r0
        mov.l @r1,r2""",1)
s=s.replace("""        mov r3,r0
        and #240,r0
        shlr2 r0
        add #4,r0
        mov.l #ActorMaskCache,r1
        mov.l r2,@(r0,r1)""", """        mov r4,r0
        shlr2 r0
        shlr2 r0
        and #3,r0
        mov #68,r5
        mulu.w r5,r0
        sts macl,r0
        mov.l #ActorMaskCache,r1
        add r0,r1
        mov r3,r0
        and #240,r0
        shlr2 r0
        add #4,r0
        mov.l r2,@(r0,r1)""",1)
s=s.replace('ActorMaskCache: dcb.l 17,-1','ActorMaskCache: dcb.l 68,-1')
s=s.replace('32x/generated/object-frames.asm','TEMPfolder/spring-cache/object-frames.asm').replace('32x/generated/object-pixels.bin','TEMPfolder/spring-cache/object-pixels.bin');(T/'shader.asm').write_text(s)
p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','TEMPfolder/spring-cache/shader.asm,TEMPfolder/spring-cache/sh2.bin,,TEMPfolder/spring-cache/sh2.lst'],capture_output=True);assert p.returncode==0,(p.stdout,p.stderr)
rom=bytearray((R/'TEMPfolder/spring2-release6.32x').read_bytes());lst=(R/'TEMPfolder/spring2-release6.lst').read_text();at=int(re.search(r'^([0-9A-F]+)[^\n]*\bMars_SH2Program:',lst,re.M)[1],16);data=(T/'sh2.bin').read_bytes();assert len(data)<=258048;rom[at:at+len(data)]=data;tag=rom.index(b'SONIC ENGINE 32X');struct.pack_into('>I',rom,tag+28,len(data));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(T/'cache.32x').write_bytes(rom);print('BYTES',len(data),flush=True)
os.environ.update(ENGINE_TEST_ROM=str(T/'cache.32x'),ENGINE_TEST_LISTING=str(R/'TEMPfolder/spring2-release6.lst'),ENGINE_TEST_SH2_LISTING=str(T/'sh2.lst'));import test_spring2_busy as test;test.scenario('auto',0,int(sys.argv[1])if len(sys.argv)>1 else 3,'launch')
