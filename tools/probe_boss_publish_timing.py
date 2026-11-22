"""Record native HV counters at physics completion and pose publication."""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]

def main(encounter):
    path=Path(os.environ['ENGINE_TEST_ROM']);image=bytearray(path.read_bytes())
    hot=os.environ.get('BOSS_DIAGNOSTIC_HOT_QUEUE')=='1';hot_blob=None;hot_info=None
    slots=8 if hot else 32;base=0x7b80 if hot else 0x7c00;start_base=0x7bc0 if hot else 0x7d00
    if hot:
        from hot_boss_queue import build
        image,hot_blob,hot_info=build(bytes(image),thunk_address=0x95400);image=bytearray(image)
    publish=address('Mars_Publish');site=address('Level_FramePublished')-6
    assert image[site:site+6]==struct.pack('>HI',0x4eb9,publish)
    # Both normal DeformLayers early publication and its fallback must be
    # observed. Instrumenting only Level_FramePublished misses the hot path.
    publish_call=struct.pack('>HI',0x4eb9,publish);publish_sites=[]
    for at in range(0,len(image)-6,2):
        if image[at:at+6]==publish_call:
            image[at:at+6]=struct.pack('>HI',0x4eb9,0x95000);publish_sites.append(at)
    assert site in publish_sites and len(publish_sites)>=2,publish_sites
    endframe=address('CB_EndFrame');needle=struct.pack('>HI',0x4ef9,endframe)
    start=address('ExecuteObjects');sites=[]
    for at in range(start,start+4096,2):
        if image[at:at+6]==needle:image[at:at+6]=struct.pack('>HI',0x4ef9,0x95080);sites.append(at)
    assert sites
    execute=struct.pack('>HI',0x4eb9,start)
    main=address('Level_MainLoop');execute_site=image.find(execute,main,main+128)
    assert execute_site>=0
    image[execute_site:execute_site+6]=struct.pack('>HI',0x4eb9,0x95100)
    if os.environ.get('BOSS_DIAGNOSTIC_NO_QUEUE')=='1':
        image[address('CB_Queue'):address('CB_Queue')+2]=bytes.fromhex('4e75')
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    framebyte=address('v_framebyte')|0xffff0000;published=address('v_mars_publishcount')|0xffff0000
    stem=ROOT/f'TEMPfolder/boss-native-hv-probe-{encounter}-{os.getpid()}'
    index=f''' moveq #0,d1
 move.b (${framebyte:X}).w,d1
 andi.w #{slots-1},d1
 lsl.w #3,d1
 lea (${0xffff0000+base:X}).l,a0
 adda.w d1,a0
'''
    stem.with_suffix('.asm').write_text(f''' org $95000
 movem.l d0-d1/a0,-(sp)
{index} move.w ($C00008).l,2(a0)
 jsr (${publish:X}).l
 move.w ($C00008).l,4(a0)
 move.w (${published:X}).w,6(a0)
 movem.l (sp)+,d0-d1/a0
 rts
 org $95080
 jsr (${endframe:X}).l
 movem.l d0-d1/a0,-(sp)
{index} move.w ($C00008).l,(a0)
 movem.l (sp)+,d0-d1/a0
 rts
 org $95100
 movem.l d0-d1/a0,-(sp)
 moveq #0,d1
 move.b (${framebyte:X}).w,d1
 andi.w #{slots-1},d1
 lsl.w #2,d1
 lea (${0xffff0000+start_base:X}).l,a0
 adda.w d1,a0
 move.w ($C00008).l,(a0)
 move.w ($FFFFFE0E).w,2(a0)
 movem.l (sp)+,d0-d1/a0
 jmp (${start:X}).l
''')
    p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
    assert p.returncode==0,p.stdout+p.stderr
    code=stem.with_suffix('.bin').read_bytes()
    assert len(code)<=512 and image[0x95000:0x95200]==b'\xff'*512
    image[0x95000:0x95000+len(code)]=code
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720)
    c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,1);c.byte(0xffcd,0);c.word(0xff00,0)
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    c.byte(0xff8d,encounter);c.word(0xfe10,(0x504,0x204,0x304,0x404,0x604,0x800,0x800)[encounter-1]);c.word(0xfe02,1)
    settled=0
    for _ in range(1800):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
        if settled==120:break
    assert settled==120
    # Native chunk IDs248..250 are unreferenced by all complete boss FG/BG
    # layouts (including selector mutable remaps). The source chunk mirror ends
    # at7B80. Initialize only after transition chunk clear/load has finished.
    if hot:
        from hot_boss_queue import install
        install(c,hot_blob)
    for a in range(base,start_base+slots*4):c.byte(a,0)
    for _ in range(600):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
    rows=[]
    for i in range(slots):
        physics,before,after,count=(c.word(base+i*8+j)for j in(0,2,4,6))
        rows.append(dict(slot=i,execute_start_HV=hex(c.word(start_base+i*4)),execute_start_vint=c.word(start_base+2+i*4),physics_HV=hex(physics),before_publish_HV=hex(before),after_publish_HV=hex(after),published_count=count))
    report=dict(rom_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),encounter=encounter,main_publish_site=hex(site),all_publish_sites=list(map(hex,publish_sites)),endframe_sites=list(map(hex,sites)),rows=rows,diagnostic_only=True,boss_queue_disabled=os.environ.get('BOSS_DIAGNOSTIC_NO_QUEUE')=='1',diagnostic_RAM_queue=hot_info)
    (ROOT/f'TEMPfolder/boss-publish-hv-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
    assert c.byte(0xf600)==12 and c.byte(0xff8d)==encounter,'Timing probe did not retain its encounter'

if __name__=='__main__':
    try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
