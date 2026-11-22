"""Private direct-render prototype; never modifies production sources/generated data."""
import inspect,json,re,struct,types,os,sys
from pathlib import Path
import build_32x_world as builder
import build_world_thumbnails as thumbs
R=builder.ROOT;T=R/'TEMPfolder/world-thumb-direct';T.mkdir(exist_ok=True)
k=(R/'32x/world-kernel.asm').read_text();old='''        mov.l @(r0,r1),r1
        rts
        add r2,r1
WorldThumbnailInvalid:''';new='''        mov.l @(r0,r1),r1
        add r2,r1
        bra WorldThumbnailDirect
        nop
WorldThumbnailInvalid:''';assert old in k;k=k.replace(old,new,1)
k+='''
WorldThumbnailDirect:
        mov.l r1,@-r15
        mov.l r6,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov r3,r8
        mov.l @(28,r6),r3
        mov.l @(40,r6),r4
        mov.l @(44,r6),r5
        mov.w #170,r0
        cmp/hs r0,r7
        bf WorldDirectBaseIndex
        sub r0,r7
WorldDirectBaseIndex:
        mov #0,r1
        mov #34,r0
WorldDirectKind:
        cmp/hs r0,r7
        bf WorldDirectKindReady
        sub r0,r7
        add #1,r1
        bra WorldDirectKind
        nop
WorldDirectKindReady:
        mova WorldThumbDirectInfo,r0
        mov.l @r0,r9
        add r2,r9
        mov.l @r9,r10
        add r2,r10
        mov r1,r0
        shll2 r0
        mov.l @(r0,r10),r10
        add r2,r10
        mov.l @(4,r9),r9
        add r2,r9
        mov #36,r0
        mulu.w r7,r0
        sts macl,r0
        add r0,r9
        mov.w @r9,r0
        extu.w r0,r6
        mov.w @(10,r9),r0
        sub r0,r6
        mov.w @(2,r9),r0
        extu.w r0,r7
        mov.l @(12,r9),r13
        mov.l @(16,r9),r14
        mov r3,r0
        tst #1,r0
        bt WorldDirectNormalX
        mov.w @(4,r9),r0
        neg r0,r0
        sub r6,r0
        add r0,r4
        mov r6,r0
        add #-1,r0
        dmuls.l r13,r0
        sts macl,r0
        add r0,r14
        neg r13,r13
        bra WorldDirectXReady
        nop
WorldDirectNormalX:
        mov.w @(4,r9),r0
        add r0,r4
WorldDirectXReady:
        mov r3,r0
        tst #2,r0
        bt WorldDirectNormalY
        mov.w @(8,r9),r0
        neg r0,r0
        sub r7,r0
        add r0,r5
        mov.l @(28,r9),r11
        mov.l @(32,r9),r12
        mov r7,r0
        add #-1,r0
        dmuls.l r11,r0
        sts macl,r0
        add r0,r12
        neg r11,r11
        bra WorldDirectYReady
        nop
WorldDirectNormalY:
        mov.w @(6,r9),r0
        add r0,r5
        mov.l @(20,r9),r11
        mov.l @(24,r9),r12
WorldDirectYReady:
        mov r4,r0
        add r6,r0
        cmp/pl r0
        bf WorldDirectExitNear
        mov.w #320,r0
        cmp/ge r0,r4
        bt WorldDirectExitNear
        cmp/pz r4
        bt WorldDirectLeftReady
        neg r4,r0
        dmuls.l r13,r0
        sts macl,r0
        add r0,r14
        add r4,r6
        mov #0,r4
WorldDirectLeftReady:
        mov r4,r1
        add r6,r1
        mov.w #320,r0
        cmp/gt r0,r1
        bf WorldDirectRightReady
        mov r0,r6
        sub r4,r6
WorldDirectRightReady:
        mov r5,r0
        add r7,r0
        cmp/pl r0
        bf WorldDirectExitNear
        mov.w #224,r0
        cmp/ge r0,r5
        bt WorldDirectExitNear
        bra WorldDirectClipY
        nop
WorldDirectExitNear:
        bra WorldDirectDone
        nop
WorldDirectClipY:
        cmp/pz r5
        bt WorldDirectTopReady
        neg r5,r0
        dmuls.l r11,r0
        sts macl,r0
        add r0,r12
        add r5,r7
        mov #0,r5
WorldDirectTopReady:
        mov r5,r1
        add r7,r1
        mov.w #224,r0
        cmp/gt r0,r1
        bf WorldDirectBottomReady
        mov r0,r7
        sub r5,r7
WorldDirectBottomReady:
        mov r5,r0
        shll8 r0
        shll r0
        add r4,r0
        add r0,r8
        mov.w #512,r3
        sub r6,r3
WorldDirectRow:
        mov r12,r0
        shlr16 r0
        mov #72,r1
        mulu.w r1,r0
        sts macl,r9
        add r10,r9
        mov r14,r2
        mov r6,r4
        mov r8,r0
        tst #1,r0
        bt WorldDirectPairsStart
        mov r2,r0
        shlr16 r0
        mov.b @(r0,r9),r0
        mov.b r0,@r8
        add #1,r8
        add r13,r2
        add #-1,r4
WorldDirectPairsStart:
        mov r4,r1
        shlr r1
        tst r1,r1
        bt WorldDirectTail
WorldDirectPair:
        mov r2,r0
        shlr16 r0
        mov.b @(r0,r9),r0
        shll8 r0
        mov r0,r5
        add r13,r2
        mov r2,r0
        shlr16 r0
        mov.b @(r0,r9),r0
        extu.b r0,r0
        or r5,r0
        mov.w r0,@r8
        add #2,r8
        add r13,r2
        dt r1
        bf WorldDirectPair
WorldDirectTail:
        mov r4,r0
        tst #1,r0
        bt WorldDirectNextRow
        mov r2,r0
        shlr16 r0
        mov.b @(r0,r9),r0
        mov.b r0,@r8
        add #1,r8
WorldDirectNextRow:
        add r3,r8
        add r11,r12
        dt r7
        bf WorldDirectRow
WorldDirectDone:
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r6
        mov.l @r15+,r1
        rts
        nop
        align 4
WorldThumbDirectInfo: dc.l THUMBINFO
        lits
'''
info=json.loads((R/'32x/generated/world-render-source.json').read_text())['thumbnail_info'];k=k.replace('THUMBINFO',str(info));(T/'kernel.asm').write_text(k)
# All special thumbnail models keep their full original bounds but no generic
# second bitmap blit. The direct PIC renders before returning this dummy view.
f=inspect.getsource(thumbs.append_thumbnails);old="0,x,y,primitive['primitive_id']|0x8000,0";assert old in f;f=f.replace(old,"0,-32768,-32768,0x8000,0");fs=dict(thumbs.__dict__);exec(compile(f,'<private-direct-models>','exec'),fs)
s=Path(builder.__file__).read_text();s=s.replace("OUT=ROOT/'32x/generated'","OUT=ROOT/'TEMPfolder/world-thumb-direct'");s=s.replace('scope=dict(ss.__dict__,SLOTS=', 'scope=dict(ss.__dict__,OUT=OUT,SLOTS=');s=s.replace("ROOT/'artunc/World Entrance Chaotix/Source.json'","ROOT/'TEMPfolder/world-thumb-direct/Source.json'");s=s.replace('32x/world-kernel.asm','TEMPfolder/world-thumb-direct/kernel.asm').replace('32x/generated/world-kernel.bin','TEMPfolder/world-thumb-direct/world-kernel.bin').replace('32x/generated/world-kernel.lst','TEMPfolder/world-thumb-direct/world-kernel.lst');scope=dict(builder.__dict__,__name__='private_world_direct');exec(compile(s,'<private-world-builder>','exec'),scope);scope['append_thumbnails']=fs['append_thumbnails'];report=scope['main']();assert report['thumbnail_info']==info
rom=bytearray((R/'TEMPfolder/world-release6.32x').read_bytes());listing=(R/'TEMPfolder/world-release6.lst').read_text();at=int(re.search(r'^([0-9A-F]+)[^\n]*\bWorld_32XBank:',listing,re.M)[1],16);packed=(T/'world-object-bank-packed.bin').read_bytes();oldlen=int.from_bytes(rom[at+28:at+32],'big');assert all(v==255 for v in rom[at+oldlen:at+len(packed)]);rom[at:at+len(packed)]=packed;struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);path=T/'direct.32x';path.write_bytes(rom);print('PRIVATE',path,'bank',len(packed),flush=True)
os.environ['WORLD_TEST_ROM']=str(path);os.environ['ENGINE_TEST_LISTING']=str(R/'TEMPfolder/world-release6.lst');os.environ['ENGINE_TEST_SH2_LISTING']=str(R/'TEMPfolder/world-release6-sh2.lst')
if '--busy'in sys.argv:
 import test_world_busy as t
 t.scenario('auto',2,1,'roulette')
else:
 import test_world_objects as t
 t.scenario('auto',1)
sys.stdout.flush();os._exit(0)
