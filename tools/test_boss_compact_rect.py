"""Compare compact mode2 against the unchanged four-vertex source packet.

Uses the actual native queue and both private SH2 kernels. Frame discard is
disabled only in this stationary pixel fixture; this establishes no timing pass.
"""
import hashlib,json,os,re,struct,subprocess,sys,traceback
import test_egg_barrier as t
from test_32x_sonic import patch_rom,physical_rom_offset,wait_mapped_title
from test_ring_loss import RenderState
from test_level_entry import request_stage

CASES={'bbz':(2,0x204),'ssz':(3,0x304),'aa':(4,0x404),'cttz':(5,0x604),'final':(6,0x800),'kai':(7,0x800)}

def open_fixture(name, original_rect_reference=True):
    image=bytearray(t.ROM.read_bytes());patch_rom(image,t.addr('CB_Actor'),struct.pack('>HI',0x4ef9,0xffffa300))
    alias=re.search(r'^([0-9A-F]{8})[^\n]*\bCB_SSZPanelActor:',t.LIST.read_text(),re.M)
    if alias:patch_rom(image,t.addr('CB_SSZPanelActor'),struct.pack('>HI',0x4ef9,0xffffa300))
    listing=t.Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
    discard=int(re.search(r'^([0-9A-F]+)[^\n]*\bFrameStillCurrent:',listing,re.M)[1],16)
    at=physical_rom_offset(t.addr('Mars_SH2Program'),image=image,size=discard-0x06000000+6)+discard-0x06000000;image[at:at+6]=bytes.fromhex('e001000b0009')
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    t.em.test_rom=lambda:bytes(image);c=t.em.Core(t.ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);wait_mapped_title(c);t.press(c,3);c.run(480);c.word(0xa300,0x4e75)
    encounter,stage=CASES[name]
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    c.byte(0xffcd,0);c.word(0xff00,0)
    request_stage(c,stage,encounter=encounter)
    settled=0
    for _ in range(1800):
        c.word(t.P+0x34,127);c.run(1)
        settled=settled+1 if c.byte(0xf600)==12 and c.byte(t.P+5)==2 else 0
        if settled==4:break
    assert settled==4
    t.lng(c,t.P,t.addr('TTZ_Return'));t.lng(c,t.Q,0);t.lng(c,t.Q+74,0);c.byte(0xf744,1)
    for a in range(0xd940,0xf500,74):
        for off in range(74):c.byte(a+off,0)
    c.word(t.P+16,0);c.word(t.P+20,0);c.byte(0xfe1e,0);t.lng(c,0xfe22,0);c.word(0xfe20,1)
    stem=t.ROOT/f'TEMPfolder/compact-rect-{name}-{os.getpid()}'
    # New native mode3 also compacts exact rectangles. Bypass only that detector
    # for the independent reference; retain the unchanged four-vertex sender.
    original=''
    if original_rect_reference and 'CB_QueuePolygonOriginal' in t.LIST.read_text():
        original_at=int(re.search(r'^([0-9A-F]{8})[^\n]*\bCB_QueuePolygonOriginal\b',t.LIST.read_text(),re.M)[1],16)
        original=f' tst.b ($FFFF9CB6).w\n bne.s compact\n cmpi.b #3,$12(a6)\n bne.s compact\n moveq #4,d6\n move.w #$2000,d3\n jsr (${original_at:X}).l\n bra.s done\ncompact:\n'
    stem.with_suffix('.asm').write_text(f' org $FFFFA300\n movem.l d7/a6,-(sp)\n lea 8(a0),a6\n{original} jsr (${t.addr("CB_Queue"):X}).l\ndone: movem.l (sp)+,d7/a6\n rts\n')
    result=subprocess.run([str(t.ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
    assert not result.returncode,result.stdout+result.stderr
    for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,b)
    obj=0xd940;a=obj+8;t.lng(c,obj,t.addr('CB_Actor'));state=RenderState(c)
    return c,a,state


def read_frame(c):
    chunks=t.state_chunks(c);fb=t.swapped(chunks[37]);display=(struct.unpack_from('<H',chunks[32],0x4a)[0]&1)*131072
    return b''.join(fb[display+512+y*512:display+512+y*512+320]for y in range(224)),chunks[38]


def main(name):
    c,a,state=open_fixture(name)
    source_map=json.loads((t.OUT/f'boss-{name}-render-source.json').read_text())['source_color_map']
    def draw(bounds,color,compact):
        x1,y1,x2,y2=bounds
        for off in range(64):c.byte(a+off,0)
        c.word(a+4,0x8080);c.byte(a+0x12,2 if compact is True else 3);c.byte(a+0x13,color)
        c.byte(0x9cb6,int(compact=='detected'))
        if compact is True:
            for off,v in zip((0x38,0x3a,0x3c,0x3e),bounds):c.word(a+off,v)
        else:
            c.byte(a+0x21,3)
            for i,(x,y) in enumerate(((x1,y1),(x2,y1),(x2,y2),(x1,y2))):c.word(a+0x30+i*4,x);c.word(a+0x32+i*4,y)
        first=state.sample()[0]
        for n in range(240):
            c.run(1);current=state.sample()[0]
            if n>=12 and (current-first)&0xffffffff>=3:break
        else:raise AssertionError(('Rectangle fixture stalled',name,bounds,color,compact))
        return read_frame(c)
    bounds=((20,30,300,210),(120,90,190,140),(-20,10,60,70),(260,180,350,240),(100,-20,200,30),(190,140,120,90),(40,40,40,100),(310,210,330,230))
    colors=(0,1,16,34,60,96,121,127,128,159,255);checked=0
    for rectangle in bounds:
        for color in colors:
            old,old_palette=draw(rectangle,color,False);new,new_palette=draw(rectangle,color,True)
            assert old_palette==new_palette,('Rectangle metadata changed the CLUT',name,rectangle,color)
            assert old==new,(name,rectangle,color,sum(a!=b for a,b in zip(old,new)),[(i%320,i//320,a,b)for i,(a,b)in enumerate(zip(old,new))if a!=b][:16])
            detected,detected_palette=draw(rectangle,color,'detected')
            assert detected_palette==old_palette and detected==old,('Mode3 rectangle detection changed pixels/palette',name,rectangle,color)
            slot=source_map[str(color)]
            left,right=max(0,min(rectangle[0],rectangle[2])),min(319,max(rectangle[0],rectangle[2]))
            top,bottom=max(0,min(rectangle[1],rectangle[3])),min(223,max(rectangle[1],rectangle[3]))
            if slot and left<=right and top<=bottom:
                # Equality alone can hide both paths being clipped away by a
                # malformed control tag. Demand actual original-color support
                # at a guaranteed interior point outside the HUD.
                points=[(x,y)for x in(left,(left+right)//2,right)for y in(top,(top+bottom)//2,bottom)if x>=128 or 72<=y<184]
                if points:
                    x,y=points[0]
                    assert old[y*320+x]==new[y*320+x]==detected[y*320+x]==slot,('Rectangle disappeared on all paths',name,rectangle,color,(x,y),slot,old[y*320+x],new[y*320+x],detected[y*320+x])
            checked+=len(new)
    report=dict(passed=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),encounter=name,cases=len(bounds)*len(colors),framebuffer_pixel_checks=checked*2,palette_word_checks=len(bounds)*len(colors)*256*2,mode2_and_detected_mode3=True,full_source_color_byte=True,reference='Unchanged source mode3 four ordered vertices, actual native queue and SH2 raster',scope='Stationary pixel proof only, obsolete-frame discard disabled in memory; no timing conclusion')
    (t.OUT/f'test-boss-compact-rect-{name}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)

if __name__=='__main__':
    try:main(sys.argv[1]);sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
