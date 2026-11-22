"""Actual SH2 mesh wire regression against the previous safe-color packet.

Both paths share immutable original geometry but use independent native packet
senders. A contrasting original-color underlay makes transparent color255 and
clipped/degenerate meshes testable without accepting vacuous framebuffer equality.
This stationary fixture disables frame discard only in memory; no timing claim.
"""
import hashlib,json,os,re,struct,subprocess,sys,traceback
import test_egg_barrier as t
from test_ring_loss import RenderState
from test_boss_compact_rect import read_frame

CASES={'cttz':(5,0x604),'final':(6,0x800)}
POSES=((160,112,0,0,0,0),(160,160,17,33,65,1),(160,48,224,13,91,2),
       (2,112,0,0,0,3),(318,112,0,0,128,0),(160,2,25,0,0,1),
       (160,222,0,29,0,2),(160,112,31,47,89,3),
       (160,112,128,0,0,1),(160,112,0,128,0,2),(160,112,0,0,128,3))

def open_fixture(name, visible_255_slot=None):
    stem=t.ROOT/f'TEMPfolder/mesh-wire-{name}-{os.getpid()}'
    stem.with_suffix('.asm').write_text(f''' org $95000
Hook:
 movem.l d7/a6,-(sp)
 lea 8(a0),a6
 move.l a6,-(sp)
 lea -64(sp),sp
 movea.l sp,a6
 clr.w $38(a6)
 clr.w $3A(a6)
 move.w #319,$3C(a6)
 move.w #223,$3E(a6)
 move.b #4,$13(a6)
 move.w #$3800,d3
 jsr (${t.addr('CB_QueueRect'):X}).l
 lea 64(sp),sp
 movea.l (sp)+,a6
 tst.b ($FFFF9CB7).w
 beq.s Done
 move.w #$2000,d3
 tst.b ($FFFF9CB6).w
 beq.s Legacy
 jsr (${t.addr('CB_ProjectMesh'):X}).l
 bra.s Done
Legacy:
 moveq #0,d0
 move.b $36(a6),d0
 lea ($FFFF9C80).w,a3
 move.b (a3,d0.w),d0
 subq.b #1,d0
 move.w $37(a6),d4
 moveq #0,d5
 move.b $39(a6),d5
 lsl.w #8,d5
 move.b d0,d5
 move.w #$C001,d2
 jsr (${t.addr('EB_Record'):X}).l
 moveq #0,d2
 move.b $20(a6),d2
 ori.w #$C700,d2
 or.w d3,d2
 move.w 8(a6),d4
 move.w $C(a6),d5
 jsr (${t.addr('EB_Record'):X}).l
Done:
 movem.l (sp)+,d7/a6
 rts
''')
    p=subprocess.run([str(t.ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
    assert not p.returncode,p.stdout+p.stderr
    image=bytearray(t.ROM.read_bytes());code=stem.with_suffix('.bin').read_bytes()
    assert image[0x95000:0x95c00]==b'\xff'*0xc00
    image[0x95000:0x95000+len(code)]=code
    if visible_255_slot is not None:
        bank=t.addr('CB_Bank_'+name)
        color_offset=struct.unpack_from('>I',image,bank+48)[0]
        assert color_offset<64576
        image[bank+color_offset+255]=visible_255_slot
    struct.pack_into('>HI',image,t.addr('CB_Actor'),0x4ef9,0x95000)
    shared=t.Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
    discard=int(re.search(r'^([0-9A-F]+)[^\n]*\bFrameStillCurrent:',shared,re.M)[1],16)
    at=0xa0000+discard-0x06000000;image[at:at+6]=bytes.fromhex('e001000b0009')
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    t.em.test_rom=lambda:bytes(image);c=t.em.Core(t.ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);t.press(c,3);c.run(480)
    enc,stage=CASES[name]
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    c.byte(0xff8d,enc);c.byte(0xffcd,0);c.word(0xff00,0);c.word(0xfe10,stage);c.word(0xfe02,1)
    settled=0
    for _ in range(1800):
        c.word(t.P+0x34,127);c.run(1)
        settled=settled+1 if c.byte(0xf600)==12 and c.byte(t.P+5)==2 else 0
        if settled==4:break
    assert settled==4
    t.lng(c,t.P,t.addr('TTZ_Return'));t.lng(c,t.Q,0);t.lng(c,t.Q+74,0);c.byte(0xf744,1)
    for a in range(0xd940,0xf500,74):
        for off in range(74):c.byte(a+off,0)
    c.byte(0xa272,0)
    camx,camy=c.word(0xf700),c.word(0xf704)
    for label in('v_limitleft1','v_limitright1','v_limitleft2','v_limitright2'):c.word(t.addr(label),camx)
    for label in('v_limittop1','v_limitbtm1','v_limittop2','v_limitbtm2'):c.word(t.addr(label),camy)
    c.word(t.P+16,0);c.word(t.P+20,0);c.byte(0xfe1e,0);t.lng(c,0xfe22,0);c.word(0xfe20,1)
    obj=0xd940;a=obj+8;t.lng(c,obj,t.addr('CB_Actor'));c.byte(0x9cb7,0)
    c.run(30)
    return c,a,RenderState(c)

def main(name):
    symbols=t.Path(os.environ.get('BOSS_PROFILE_SYMBOLS',str(t.OUT)))
    report_source=json.loads((symbols/f'boss-{name}-render-source.json').read_text())
    meshes=report_source['meshes'];color_map=dict(report_source['source_color_map'])
    natural_255=color_map['255'];color_map['255']=color_map['3']
    c,a,state=open_fixture(name,color_map['3'])
    def draw(mesh,pose,color,new,enabled=True):
        x,y,ax,ay,az,flags=pose
        for off in range(64):c.byte(a+off,0)
        c.word(a+4,0x8080);c.byte(a+0x12,4);c.byte(a+0x20,color);c.byte(a+0x21,flags)
        c.word(a+8,c.word(0xf700)+x);c.word(a+12,c.word(0xf704)+y)
        c.byte(a+0x36,14);c.byte(0x9c80+14,mesh+1)
        c.byte(a+0x37,ax);c.byte(a+0x38,ay);c.byte(a+0x39,az)
        c.byte(0x9cb6,int(new));c.byte(0x9cb7,int(enabled))
        first=state.sample()[0]
        for n in range(120):
            c.run(1);now=state.sample()[0]
            if n>=5 and (now-first)&0xffffffff>=3:break
        else:raise AssertionError(('Mesh fixture stalled',name,mesh,pose,color,new))
        return read_frame(c)
    baseline,baseline_palette=draw(0,POSES[0],2,True,False)
    assert color_map['4'] not in(color_map['1'],color_map['2'],color_map['3']) and color_map['2']!=0
    checked=0;rows=[];catalog_visible=[0]*len(meshes);halves=[0,0]
    for mesh in range(len(meshes)):
        for pose in POSES:
            reference,old_palette=draw(mesh,pose,2,False)
            current,new_palette=draw(mesh,pose,2,True)
            assert old_palette==new_palette==baseline_palette,('Mesh packet mutated CLUT',name,mesh,pose,2)
            assert reference==current,('Mesh geometry differs',name,mesh,pose,2,sum(x!=y for x,y in zip(reference,current)))
            mask=[i for i,(x,y)in enumerate(zip(reference,baseline))if x!=y]
            assert all(reference[i]==color_map['2']for i in mask),('Nonmesh framebuffer changes',name,mesh,pose)
            catalog_visible[mesh]=max(catalog_visible[mesh],len(mask))
            for i in mask:halves[int(i//320>=112)]+=1
            old3,pal3=draw(mesh,pose,3,False);new3,newpal3=draw(mesh,pose,3,True)
            assert old3==new3 and pal3==newpal3==baseline_palette,('Safe color3 mesh differs',name,mesh,pose)
            for color in(34,255):
                actual,palette=draw(mesh,pose,color,True)
                expected=bytearray(baseline)
                for i in mask:expected[i]=color_map[str(color)]
                assert palette==baseline_palette,('Reserved mesh color changed CLUT',name,mesh,pose,color)
                assert actual==expected,('Reserved mesh color misdispatch/silhouette',name,mesh,pose,color,sum(x!=y for x,y in zip(actual,expected)))
            checked+=len(current)*4;rows.append(dict(mesh=mesh,pose=list(pose),visible_pixels=len(mask)))
    for i,m in enumerate(meshes):
        v=m['vertices'];area=sum(x*v[(j+1)%len(v)][1]-y*v[(j+1)%len(v)][0]for j,(x,y)in enumerate(v))
        assert not area or catalog_visible[i]>0,('Vacuous mesh comparison',name,i,m)
    assert all(halves),('Both CPU bands not exercised',name,halves)
    # Unmodified color255 remains transparent. Geometry coverage for255 above
    # is nonvacuous because its test-only map entry points to existing color3.
    c,a,state=open_fixture(name)
    natural_cases=0
    for pose in(POSES[0],POSES[3],POSES[7]):
        old_zero,old_clut=draw(0,pose,0,False)
        natural,new_clut=draw(0,pose,255,True)
        assert old_zero==natural and old_clut==new_clut,('Natural transparent255 differs',name,pose)
        natural_cases+=1
    result=dict(passed=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),encounter=name,catalogs=len(meshes),poses_per_catalog=len(POSES),cases=len(rows)*4,framebuffer_pixel_checks=checked,source_colors=[2,3,34,255],diagnostic_map255_to_existing_visible_slot=color_map['3'],natural_color255_slot=natural_255,natural_transparent_cases=natural_cases,catalog_peak_visible_pixels=catalog_visible,visible_pixels_by_half=halves,reference='Independent legacy C001 + C700|safeColor native sender; new CB_ProjectMesh uses C201 metadata + C42A; all original catalog IDs, XYZ rotations/mirrors/viewport clips',scope='Actual two-CPU stationary raster and complete CLUT comparison, obsolete discard disabled in memory; no timing conclusion')
    (t.OUT/f'test-boss-mesh-wire-{name}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
    try:main(sys.argv[1]);sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
