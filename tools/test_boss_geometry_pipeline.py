"""Independent Q16 convex-polygon pixels for parallel geometry scheduling.

The baseline may only be captured from the named immutable pre-change ROM.
Includes convex source polygons, clipping, winding, and overlapping sprites at
different priorities. Stationary fixture: no NTSC performance conclusions.
"""
import base64,hashlib,json,os,struct,sys,traceback,zlib
import test_boss_compact_rect as fixture
t=fixture.t
BASELINE='c737e8fa393ad2577a54bbcc7ef83aea6ec822f09062d6a9beb2a65e327e132f'

def main(name):
    capture=os.environ.get('BOSS_GEOMETRY_CAPTURE')=='1'
    sha=hashlib.sha256(t.ROM.read_bytes()).hexdigest()
    path=t.OUT/f'boss-geometry-reference-{name}.json'
    if capture:assert sha==BASELINE,'Only the reviewed pre-change pipeline can create baseline pixels'
    expected=None if capture else json.loads(path.read_text())
    c,a,state=fixture.open_fixture(name,original_rect_reference=False)
    polygons=(((30,80),(200,40),(280,200)),((20,90),(270,60),(290,170),(50,200)),((20,110),(90,30),(250,60),(300,180),(100,210)),((10,110),(80,20),(230,20),(310,110),(230,220),(80,220)))
    inputs=[]
    for points in polygons:
        for reverse in(False,True):
            for dx,dy in((0,0),(-80,-80),(160,100)):
                for color in(0,16,121,255):
                    inputs.append(dict(points=[(x+dx,y+dy)for x,y in (points[::-1]if reverse else points)],color=color))
    for i in range(8):inputs.append(dict(layered=i))
    source=json.loads((t.ROOT/f'exports/Chaotix Bosses/{name}-sprites.json').read_text())
    raw_bank,raw_frame=next((int(bank),i)for bank,frames in source['banks'].items()for i,frame in enumerate(frames)if frame['width']and frame['height'])
    def clear():
        for obj in range(0xd940,0xda68+1,74):
            for off in range(74):c.byte(obj+off,0)
    def actor(index,points,color,depth):
        obj=0xd940+index*74;data=obj+8;t.lng(c,obj,t.addr('CB_Actor'));c.word(data+4,(depth<<8)|128)
        c.byte(data+0x12,3);c.byte(data+0x13,color);c.byte(data+0x21,len(points)-1)
        for j,(x,y)in enumerate(points):c.word(data+0x40-len(points)*4+j*4,x);c.word(data+0x42-len(points)*4+j*4,y)
    def raw_actor(variant):
        obj=0xd940+3*74;data=obj+8;t.lng(c,obj,t.addr('CB_Actor'));c.word(data+4,((0x80 if variant&1 else 0x8c)<<8)|128)
        c.byte(data+0x13,raw_bank);c.byte(data+0x20,raw_frame);c.byte(data+0x21,(variant>>1)&3)
        c.word(data+8,c.word(0xf700)+160);c.word(data+12,c.word(0xf704)+112)
    def frame():
        first=state.sample()[0]
        for elapsed in range(240):
            c.run(1);current=state.sample()[0]
            if elapsed>=12 and (current-first)&0xffffffff>=3:break
        else:raise AssertionError(('Geometry fixture stalled',name))
        pixels,palette=fixture.read_frame(c);colors=struct.unpack('<256H',palette)
        return b''.join(struct.pack('>H',(colors[p]&0x7fff)|0x8000 if p else 0)for p in pixels),colors
    clear();blank,colors=frame()
    source_map=json.loads((t.OUT/f'boss-{name}-render-source.json').read_text())['source_color_map']
    def polygon(canvas,points,color):
        slot=source_map[str(color)]
        if not slot:return
        value=struct.pack('>H',(colors[slot]&0x7fff)|0x8000)
        # Native six-vertex source packets split into these two convex quads.
        if len(points)==6:
            polygon(canvas,points[:4],color);polygon(canvas,[points[0],*points[3:]],color);return
        top=min(range(len(points)),key=lambda i:points[i][1])
        lo=max(0,points[top][1]);hi=min(223,max(y for x,y in points))
        def edge_x(y,direction):
            index=top
            for _ in range(len(points)*2):
                following=(index+direction)%len(points)
                x0,y0=points[index];x1,y1=points[following]
                if y1>y0 and y<=y1:
                    return ((x0<<16)+(y-y0)*(x1-x0)*(65536//(y1-y0)))>>16
                index=following
            raise AssertionError(('No convex ascending edge',points,y,direction))
        for y in range(lo,hi+1):
            left,right=sorted((edge_x(y,1),edge_x(y,-1)))
            left=max(0,left);right=min(319,right)
            if left<=right:canvas[(y*320+left)*2:(y*320+right+1)*2]=value*(right-left+1)
    def hud(canvas):
        for i in range(0,len(blank),2):
            if blank[i:i+2]!=b'\0\0':canvas[i:i+2]=blank[i:i+2]
    retail_ssz=os.environ.get('BOSS_GEOMETRY_RETAIL_SSZ')=='1'
    assert not retail_ssz or name=='ssz'
    raw_images={}
    if capture or retail_ssz:
        for flip in range(4):
            clear();raw_actor(flip<<1);raw_images[flip]=frame()[0]
            support=sum(raw_images[flip][i:i+2]!=b'\0\0' and blank[i:i+2]==b'\0\0'for i in range(0,len(blank),2))
            assert support>50,('Layer fixture has no visible raw sprite',name,raw_bank,raw_frame,flip,support)
    rows=[];checked=0;old_math_differences=0
    for number,case in enumerate(inputs):
        clear()
        if 'layered'in case:
            variant=case['layered']
            for i in range(3):actor(i,polygons[i],(16,121,34)[i],(0x80,0x8c,0x74)[(i+variant)%3])
            raw_actor(variant)
        else:actor(0,case['points'],case['color'],0x80)
        rgb,colors=frame()
        if capture:
            canonical=bytearray(len(blank))
            if 'layered'in case:
                variant=case['layered'];depths=[(0x80,0x8c,0x74)[(i+variant)%3]for i in range(3)]+[0x80 if variant&1 else 0x8c]
                order=sorted(range(4),key=lambda i:((0x90-depths[i])//4,i),reverse=True)
                for i in order:
                    if i<3:polygon(canonical,polygons[i],(16,121,34)[i])
                    else:
                        raw=raw_images[(variant>>1)&3]
                        for at in range(0,len(raw),2):
                            if raw[at:at+2]!=b'\0\0':canonical[at:at+2]=raw[at:at+2]
            else:polygon(canonical,case['points'],case['color'])
            hud(canonical)
            old_math_differences+=sum(canonical[i:i+2]!=rgb[i:i+2]for i in range(0,len(rgb),2))
            rows.append(dict(input=case,pixels=base64.b64encode(zlib.compress(canonical,9)).decode()))
        else:
            baseline=zlib.decompress(base64.b64decode(expected['cases'][number]['pixels']))
            if retail_ssz and 'layered'in case:
                # Retail prepends commands after ascending layer enumeration;
                # the SH2 consumes wire records forwards: higher depths first.
                canonical=bytearray(len(blank));variant=case['layered']
                depths=[(0x80,0x8c,0x74)[(i+variant)%3]for i in range(3)]+[0x80 if variant&1 else 0x8c]
                # Ties retain the engine's established bucket LIFO; this
                # selected fix changes the distinct layer direction only.
                for i in sorted(range(4),key=lambda i:(depths[i],i),reverse=True):
                    if i<3:polygon(canonical,polygons[i],(16,121,34)[i])
                    else:
                        raw=raw_images[(variant>>1)&3]
                        for at in range(0,len(raw),2):
                            if raw[at:at+2]!=b'\0\0':canonical[at:at+2]=raw[at:at+2]
                hud(canonical);baseline=bytes(canonical)
            if baseline!=rgb:
                (t.OUT/f'boss-geometry-failed-{name}-expected.rgb555').write_bytes(baseline)
                (t.OUT/f'boss-geometry-failed-{name}-actual.rgb555').write_bytes(rgb)
                differences=[(i//2%320,i//640,struct.unpack_from('>H',baseline,i)[0],struct.unpack_from('>H',rgb,i)[0])for i in range(0,len(rgb),2)if baseline[i:i+2]!=rgb[i:i+2]]
                raise AssertionError((name,number,case,len(differences),differences[:16]))
        checked+=320*224
    if capture:
        path.write_text(json.dumps(dict(reference_rom_sha256=sha,reference='Independent source Q16 reciprocal/floor/inclusive span math, original native six-vertex split and priority/LIFO composition; only raw sprite/HUD colors captured from validated old build',cases=rows),separators=(',',':'))+'\n')
    result=dict(passed=True,retail_SSZ_depth_order=retail_ssz,capture=capture,rom_sha256=sha,encounter=name,cases=len(inputs),rgb555_pixel_checks=checked,baseline_sha256=BASELINE,layering_cases=8,known_old_pipeline_pixels_differing_from_canonical_math=old_math_differences,scope='Independent Q16 geometry/sprite pixels with obsolete-frame discard disabled; no timing pass')
    (t.OUT/f'test-boss-geometry-pipeline-{name}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main(sys.argv[1]);sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
