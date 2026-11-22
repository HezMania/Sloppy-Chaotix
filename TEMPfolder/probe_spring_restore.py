import sys,subprocess,re,struct,os
from pathlib import Path
R=Path.cwd();T=R/'TEMPfolder/spring-restore';T.mkdir(exist_ok=True);s=(R/'32x/sh2.asm').read_text();s=s.replace('''        add #-3,r5
        bra RestoreTextureWrap''','''        add #-4,r5
        tst r5,r5
        bt RestoreTextureNextRow
        bra RestoreTextureWrap''',1);s=s.replace('''        add #4,r2
RestoreTextureWrap:''','''        add #4,r2
        add #-1,r5
RestoreTextureWrap:''',1);s=s.replace('''RestoreTextureCount:
        dt r5
        bf RestoreTexturePixel
        mov.w #512,r0''','''RestoreTextureCount:
        tst r5,r5
        bf RestoreTexturePixel
RestoreTextureNextRow:
        mov.w #512,r0''',1);(T/'shader.asm').write_text(s)
p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',(T/'shader.asm').relative_to(R).as_posix()+','+(T/'sh2.bin').relative_to(R).as_posix()+',,'+(T/'sh2.lst').relative_to(R).as_posix()],capture_output=True);assert p.returncode==0,(p.stdout,p.stderr)
rom=bytearray((R/'TEMPfolder/spring2-release6.32x').read_bytes());lst=(R/'TEMPfolder/spring2-release6.lst').read_text();at=int(re.search(r'^([0-9A-F]+)[^\n]*\bMars_SH2Program:',lst,re.M)[1],16);data=(T/'sh2.bin').read_bytes();assert len(data)<=258048;rom[at:at+len(data)]=data;tag=rom.index(b'SONIC ENGINE 32X');struct.pack_into('>I',rom,tag+28,len(data));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(T/'restore.32x').write_bytes(rom);print('BYTES',len(data),flush=True)
os.environ.update(ENGINE_TEST_ROM=str(T/'restore.32x'),ENGINE_TEST_LISTING=str(R/'TEMPfolder/spring2-release6.lst'),ENGINE_TEST_SH2_LISTING=str(T/'sh2.lst'));sys.path.insert(0,str(R/'tools'));import test_spring2_busy as test;test.scenario('auto',0,3,'launch')
