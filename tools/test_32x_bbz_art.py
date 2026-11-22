"""Original Chaotix pixels, stage-bank transitions and foreground shield checks."""
import ctypes as C
import json,os,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address,pixels
from build_title_art import png_pixels

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'


def scenario(region):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    reference=json.loads((ROOT/'artunc/BBZ Chaotix/sprites.json').read_text())
    # The original capture used morning; the engine now selects the source
    # day's stage colors explicitly, leaving the global colors unchanged.
    from test_bbz_times import apply_source_colors
    apply_source_colors(reference)
    def rgb(p):
        r,g,b=p[:3]
        return ((r*31+127)//255)<<11|(((g*31+127)//255)*2+1)<<5|((b*31+127)//255)
    def compose(parts):
        result={}
        for bank,index,dx,dy,flags in parts:
            source=reference['banks'][str(bank)][index];raw=bytes.fromhex(source['pixels'])
            for y in range(source['height']):
                for x in range(source['width']):
                    value=raw[y*source['width']+x]
                    if not value:continue
                    sx,sy=source['x']+x,source['y']+y
                    if flags&1:sx=-sx-1
                    if flags&2:sy=-sy-1
                    if flags&4:value|=128
                    result[sx+dx,sy+dy]=rgb(reference['palette'][value])
        return result
    compounds=reference['compounds'];gate=compose(compounds['gate'])
    frames=[]
    for scale in (0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800):
        frames.append({(x,y):gate[x,y*scale//256] for y in range(73*256//scale+1)
                       for x in range(-16,17) if (x,y*scale//256) in gate})
    platform=compose([[37,20,0,0,0]])
    frames += [platform,platform,compose(compounds['wall']),compose(compounds['wall_fade'])]
    frames += [compose([[27,n,0,0,0]]) for n in range(4)]
    frames += [compose(compounds[f'fly{leaf}']+[[20,face,0,0,0]]) for face in range(4) for leaf in range(3)]
    frames += [compose(compounds[f'punch{n}']) for n in range(25)]
    frames += [compose([[36,n,0,0,0]]) for n in (23,24)]
    for key in ('door','ring_gate'):
        original=compose(compounds[key]);top=min(y for x,y in original);bottom=max(y for x,y in original)
        for scale in (0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800):
            frames.append({(x,y):original[x,top+(y-top)*scale//256]
                           for y in range(top,top+(bottom-top)*256//scale+1)
                           for x in range(-32,33) if (x,top+(y-top)*scale//256) in original})
    frames += [compose(compounds[key]) for key in ('marker0','marker1','lift','pincer')]
    frames += [compose(compounds[f'bee{n}']) for n in range(6)]
    frames += [compose([[37,0,0,0,0]])]+[compose([[36,n,0,0,2]]) for n in (21,22)]
    frames += [compose(compounds[f'bumper{n}']) for n in range(6)]
    frames += [compose(compounds[f'spider{n}']) for n in range(5)]
    lift_gate=compose([[37,17,0,0,0]])
    shell=compose(compounds['lift']+[[37,14,0,-74,0],[37,14,0,-74,1]])
    for scale in reference['lift_scales']:
        image=dict(shell)
        for y in range(-64*256//scale,0):
            for x in range(-46,0):
                if (x,y*scale//256) in lift_gate:
                    image[x,y-7]=image[-1-x,y-7]=lift_gate[x,y*scale//256]
        frames.append(image)
    frames.append(lift_gate)
    frames += [compose(compounds[f'control{n}']) for n in range(12)]
    for row in range(2):
        for column in range(8):
            left,top=-64+column*16,-18+row*18
            frames.append({(x-left-8,y-top-9):v for (x,y),v in platform.items()
                           if left<=x<left+16 and top<=y<top+18})
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    def blank(a):
        for i in range(0x4a):core.byte(a+i,0)
    display=address('DisplaySprite');obj=0xd000+40*0x4a;shield=0xd000+6*0x4a
    def freeze():
        core.word(0xff84,0);long(0xd000,display);core.byte(0xd022,0);core.run(8)
        core.byte(0xf744,1)
        for slot in (6,16,17,19,*range(32,128)):blank(0xd000+slot*0x4a)
        core.run(8)
    def pose(frame,flip=0,x=160,y=112):
        blank(obj);long(obj,display);long(obj+12,address('Map_BBZObjects' if frame<53 else 'Map_BBZZoneObjects'))
        core.byte(obj+4,0x44|(flip if frame>=53 else 0));core.byte(obj+7,80);core.word(obj+8,3*0x80)
        core.byte(obj+0x22,frame if frame<53 else frame-53);core.byte(obj+0x2a,flip)
        core.word(obj+16,core.word(0xf700)+x);core.word(obj+20,core.word(0xf704)+y)
    checked=0;colors=set()
    def verify(frame,flip=0):
        nonlocal checked
        pose(frame,flip);core.run(8);image=pixels(core)
        for (x,y),color in frames[frame].items():
            if flip&1:x=-x-1
            if flip&2:y=-y-1
            px,py=160+x,112+y
            if 0<=px<320 and 0<=py<224:
                assert image[py][px]==color,('Original Chaotix pixel',frame,flip,x,y,hex(image[py][px]),hex(color))
                checked+=1;colors.add(color)
        assert core.byte(0xf62c)==0,'BBZ sprites leaked into the native sprite table'
    def bank_bytes(count):
        core.dll.retro_serialize_size.restype=C.c_size_t
        size=core.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
        assert core.dll.retro_serialize(buffer,size)
        chunks={};offset=12
        while offset+5<size:
            kind,length=struct.unpack_from('<BI',buffer.raw,offset);offset+=5
            if not length:break
            chunks[kind]=buffer.raw[offset:offset+length];offset+=length
        raw=chunks[36];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2]
        listing=(OUT/'sh2.lst').read_text()
        start=int(re.search(r'^([0-9A-F]+)[^\n]*\bBGTexture:',listing,re.M)[1],16)&0x3ffff
        return bytes(ram[start:start+count]),list(struct.unpack('<256H',chunks[38]))
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    core.word(0xfe10,0x200);core.word(0xfe02,1);core.run(480);freeze()
    atlas,palette=bank_bytes(json.loads((OUT/'object-frame-report.json').read_text())['bbz']['pixel_bytes'])
    report=json.loads((OUT/'object-frame-report.json').read_text())
    assert atlas==(OUT/'bbz-32x-pixels.bin').read_bytes()[:len(atlas)]
    assert palette[:64]==report['bbz']['palette']
    for n in range(len(frames)):verify(n)
    for n in (1,4,7,8,9,10,11,13,20,36,52):
        for flip in (1,2,3):verify(n,flip)
    # Every original tall-door inverse scale uses its one resident source image.
    original=reference['banks']['37'][0];source_pixels=bytes.fromhex(original['pixels'])
    for phase in range(193):
        pose(81,y=160);long(obj+12,address('Map_BBZTallDoor'));core.byte(obj+0x22,phase)
        core.run(4);image=pixels(core)
        sx,sy=256-phase,256+phase*4;width,height=8192//sx,32768//sy
        for dy in range(height):
            source_y=(32768-height*sy+dy*sy)>>8
            for dx in range(width):
                value=source_pixels[source_y*32+(dx*sx>>8)]
                if value:
                    assert image[160-height+dy][160+dx]==rgb(reference['palette'][value]),('Tall door scale',phase,dx,dy)
                    checked+=1
    # The rope's two endpoint records preserve arbitrary lengths and angles.
    head=obj+0x4a;blank(head);long(head,address('TTZ_Return'))
    for dx,dy in ((80,40),(80,-40),(-80,40),(-80,-40),(0,70),(0,-50),(100,0),(-100,0)):
        pose(0);long(obj,address('Mars_QueueRope'));long(obj+0x40,0xffff0000|head)
        core.word(obj+16,core.word(0xf700)+160+dx);core.word(obj+20,core.word(0xf704)+112+dy)
        core.word(head+16,core.word(0xf700)+160);core.word(head+20,core.word(0xf704)+120)
        core.run(8);image=pixels(core)
        x,y=160,112;ex,ey=x+dx,y+dy;ax,ay=abs(dx),-abs(dy);sx=1 if dx>=0 else -1;sy=1 if dy>=0 else -1;error=ax+ay
        while True:
            assert image[y][x]==rgb(reference['palette'][5]),('Rope source color/line',dx,dy,x,y,hex(image[y][x]),hex(rgb(reference['palette'][5])),[hex(core.word(0xc800+k*2)) for k in range(12)],hex(core.word(obj+0x40)<<16|core.word(obj+0x42)),hex(head),hex(core.word(head)<<16|core.word(head+2)),core.word(head+16),core.word(head+20))
            if (x,y)==(ex,ey):break
            doubled=2*error
            if doubled>=ay:error+=ay;x+=sx
            if doubled<=ax:error+=ax;y+=sy
    long(obj,0);blank(head);core.run(8)
    for timer in (0xf7b1,0xf7b3,0xf7b5,0xf7b7):core.byte(timer,127)
    long(obj,0);core.run(8);empty=pixels(core)
    verify(10);pose(11);core.run(8);long(obj,0);core.run(8);restored=pixels(core)
    assert all(empty[y][x]==restored[y][x] for y in range(80,176) for x in range(96,224))
    core.save_frame(f'bbz-original-colors-{region}.png')
    # Restore the TTZ texture and palette, then load BBZ again. This also checks
    # slave cache invalidation after the same SDRAM addresses change ownership.
    core.word(0xfe10,0);core.word(0xfe02,1);core.run(480)
    atlas,palette=bank_bytes(46080)
    assert atlas==(OUT/'ttz-texture.bin').read_bytes()
    assert palette[:64]==list(struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes()))[:64]
    core.word(0xfe10,0x200);core.word(0xfe02,1);core.run(480);freeze();verify(13)
    # Six real source frames must draw over Sonic, including overlapping pixels.
    long(obj,0);core.word(0xd010,core.word(0xf700)+160);core.word(0xd014,core.word(0xf704)+112)
    core.byte(0xd022,1);core.word(0xd00a,0x8780);core.byte(0xd026,0);core.byte(0xd02a,0)
    core.run(8);body=pixels(core)
    sheet=png_pixels(ROOT/'artunc/Objects32X/Shield.png',alpha=True)[2]
    for n in range(6):
        blank(shield);long(shield,display);long(shield+12,address('Map_Shield'))
        core.word(shield+8,0x80);core.byte(shield+4,0x44);core.byte(shield+7,24);core.byte(shield+0x22,n)
        core.word(shield+10,0x8000)
        core.word(shield+16,core.word(0xd010));core.word(shield+20,core.word(0xd014))
        core.run(8);actual=pixels(core);overlaps=0
        for y in range(48):
            for x in range(48):
                p=sheet[y][n*48+x]
                if p[3]:
                    color=rgb(p);px,py=136+x,88+y
                    assert actual[py][px]==color,('Shield foreground pixel',n,x,y)
                    overlaps+=body[py][px]!=color
                elif 148<=136+x<172 and 96<=88+y<128:
                    assert actual[88+y][136+x]==body[88+y][136+x], 'Shield transparency erased Sonic'
        assert overlaps>100
    # The running shield handler uses all six frames without mirroring in air.
    blank(shield);long(shield,address('ShieldItem'));core.byte(0xfe2c,1);core.byte(0xfe2d,0)
    seen=set()
    for _ in range(36):core.run(1);seen.add(core.byte(shield+0x22))
    assert seen==set(range(6)),seen
    core.byte(0xd02a,3);core.run(4);assert not core.byte(shield+4)&3
    core.byte(0xfe2c,0);core.run(4);assert not core.word(shield) and not core.word(shield+2)
    return dict(original_frames=len(frames),source_pixels=checked,original_colors=len(colors),scaled_gates=True,tall_door_scales=193,rope_angles=8,
                mirrors=True,restoration=True,stage_bank_roundtrip=True,shield_frames=6,
                shield_over_sonic=True,shield_transparency=True,shield_animation_and_removal=True)


def performance(region,act=0,mode=1,time=2):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    core.word(0xff84,mode);core.word(0xff86,time);core.word(0xfe10,0x200+act);core.word(0xfe02,1);core.run(480)
    slot=0xd000+6*0x4a;pointer=address('ShieldItem')
    core.word(slot,pointer>>16);core.word(slot+2,pointer);core.byte(0xfe2c,1);core.run(24)
    core.dll.retro_serialize_size.restype=C.c_size_t
    state_size=core.dll.retro_serialize_size();state=C.create_string_buffer(state_size)
    listing=(OUT/'sh2.lst').read_text()
    counter_offset=int(re.search(r'^([0-9A-F]+)[^\n]*\bPresentedFrames:',listing,re.M)[1],16)&0x3ffff
    object_count_offset=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectFrameCount:',listing,re.M)[1],16)&0x3ffff
    object_frame_offset=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectFrame:',listing,re.M)[1],16)&0x3ffff
    current_pc=0;current_d6=0;sh2pc=[0,0]
    current_enemy_count=0
    def presented():
        nonlocal current_enemy_count,current_pc,current_d6
        assert core.dll.retro_serialize(state,state_size)
        raw=state.raw
        offset=12
        while offset+5<state_size:
            kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
            if kind==1:
                current_pc=struct.unpack_from('<I',raw,offset+64)[0]
                current_d6=struct.unpack_from('<I',raw,offset+24)[0]
            if kind in (26,29):sh2pc[(kind-26)//3]=struct.unpack_from("<I",raw,offset+64)[0]
            if kind==36:
                def long_at(pos):
                    v=raw[offset+pos:offset+pos+4]
                    return int.from_bytes(bytes((v[1],v[0],v[3],v[2])),'big')
                count=long_at(object_count_offset)
                current_enemy_count=sum(95<=state.raw[offset+object_frame_offset+n*6+4]<=135 for n in range(count))
                value=raw[offset+counter_offset:offset+counter_offset+4]
                return int.from_bytes(bytes((value[1],value[0],value[3],value[2])),'big')
            offset+=length
        raise AssertionError('Missing renderer SDRAM')
    # COMM10 is also a transfer ACK and may be overwritten between VBlanks.
    # Count completed framebuffer latches instead of inferring them from that ACK.
    start=core.word(0xfe04);fail_start=(core.word(0xf59a),core.word(0xf59c),core.word(0xf59e));first_present=last_present=presented()
    held=longest=shield_frames=enemy_frames=0
    stalls=[];native_stalls=[];last_update=start;details=[]
    # Keep an extra original-color enemy in view during the opening 128 frames.
    # Natural enemies pass out of view quickly at full running speed.
    enemy=0xd000+120*0x4a
    enemy_display=address('DisplaySprite');enemy_mapping=address('Map_BBZObjects')
    explosion=enemy+0x4a;explosion_handler=address('ExplosionItem');explosion_frames=0
    def enemy_pose():
        core.word(enemy,enemy_display>>16);core.word(enemy+2,enemy_display)
        core.word(enemy+12,enemy_mapping>>16);core.word(enemy+14,enemy_mapping)
        core.byte(enemy+4,0x44);core.byte(enemy+7,32);core.byte(enemy+0x22,16+(frame//6)%12)
        core.word(enemy+8,3*0x80);core.word(enemy+10,0x8000)
        core.word(enemy+16,core.word(0xf700)+248);core.word(enemy+20,core.word(0xf704)+96)
    core.buttons.add(7)
    for frame in range(600):
        if frame<128:enemy_pose()
        elif frame==128:core.word(enemy,0);core.word(enemy+2,0)
        if frame>=128 and frame%80==48:
            for i in range(0x4a):core.byte(explosion+i,0)
            core.word(explosion,explosion_handler>>16);core.word(explosion+2,explosion_handler)
            core.byte(explosion+5,2)
            core.word(explosion+16,core.word(0xf700)+240);core.word(explosion+20,core.word(0xf704)+96)
        core.run(1);current=presented()
        update=core.word(0xfe04)
        if update==last_update:native_stalls.append((frame,core.word(0xf700),core.word(0xf704)))
        last_update=update
        explosion_frames+=bool(core.word(explosion) or core.word(explosion+2))
        held=held+1 if last_present==current else 0;last_present=current;longest=max(longest,held)
        if held>=2:stalls.append((frame,core.byte(0xd026),core.byte(0xd000+16*0x4a+0x26),core.byte(0xd022),core.byte(0xd000+16*0x4a+0x22)))
        if frame%60==0 or held==2:
            details.append((frame,core.byte(0xd005),core.byte(0xf562),core.word(0xf700),core.word(0xf704),current_enemy_count,hex(current_pc),current_d6,[hex(v) for v in sh2pc],[core.word(0xcfd8+j*2) for j in range(10)],sum(bool(core.word(0xd000+i*0x4a) or core.word(0xd002+i*0x4a)) for i in range(128))))
        shield_frames+=bool(core.byte(0xfe2c))
        enemy_frames+=bool(current_enemy_count)
    core.buttons.clear();updates=(core.word(0xfe04)-start)&65535
    measured=dict(gameplay_updates=updates,video_frames=600,presented_frames=last_present-first_present,
                  longest_renderer_hold=longest,shield_active_frames=shield_frames,
                  enemy_render_frames=enemy_frames,explosion_active_frames=explosion_frames,
                  renderer_timing_passed=longest<=1,stalls=stalls,details=details,native_stalls=native_stalls,transfer_delta=tuple((core.word(a)-b)&65535 for a,b in zip((0xf59a,0xf59c,0xf59e),fail_start)))
    (OUT/('test-bbz-stress-'+region+(f'-level{act+1}' if act else '')+(f'-mode{mode}' if mode!=1 else '')+(f'-time{time}' if time!=2 else '')+'.json')).write_text(json.dumps(measured,indent=2)+'\n')
    assert updates>=598,('BBZ physics lost updates against the existing 598/600 baseline',updates)
    assert longest<=1,('BBZ held a rendered frame twice',longest,'presented',last_present-first_present,'stalls',stalls[:6],'transfer_delta',tuple((core.word(a)-b)&65535 for a,b in zip((0xf59a,0xf59c,0xf59e),fail_start)))
    assert shield_frames>=100 and enemy_frames>=100 and explosion_frames>=100,(shield_frames,enemy_frames,explosion_frames)
    core.save_frame(f'bbz-shield-performance-{region}.png')
    return dict(gameplay_updates=updates,video_frames=600,presented_frames=last_present-first_present,longest_renderer_hold=longest,
                shield_active_frames=shield_frames,enemy_render_frames=enemy_frames,explosion_active_frames=explosion_frames)


def main():
    if len(sys.argv)>1:
        try:
            mode=sys.argv[1]
            prefix,_,region=mode.partition('-')
            result=performance(region,int(prefix[4:])-1 if prefix[4:] else 0,int(sys.argv[2]) if len(sys.argv)>2 else 1,int(sys.argv[3]) if len(sys.argv)>3 else 2) if prefix.startswith('perf') else scenario(mode)
            print('REPORT '+json.dumps(result),flush=True);os._exit(0)
        except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
    report={};failures=[]
    for region in ('auto','pal',*(f'perf{n if n>1 else ""}-{r}' for r in ('auto','pal') for n in range(1,6))):
        p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True)
        if p.returncode:
            failures.append(region)
            metrics=OUT/f'test-bbz-stress-{region[5:]}.json'
            report[region]=dict(passed=False,error=p.stdout+p.stderr)
            if region.startswith('perf-') and metrics.exists():report[region]['measured']=json.loads(metrics.read_text())
        else:report[region]=json.loads(next(l[7:] for l in p.stdout.splitlines() if l.startswith('REPORT ')))
    (OUT/'test-bbz-original-art-report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    assert not failures,('Failed BBZ checks',failures)


if __name__=='__main__':main()
