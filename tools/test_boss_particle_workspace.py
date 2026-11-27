"""Exercise the integrated particle owner without changing shipping ROM files.

Freezes source AI and submits one real mode5 sprite through CB_Queue. This is a
resource/state check; presentation timing is covered by the strict live tests.
"""
import hashlib,json,os,re,struct,subprocess,sys,traceback
from functools import lru_cache
from pathlib import Path
import test_egg_barrier as t
from test_ring_loss import RenderState
from boss_dissolve_geometry import unpack,pack,Random

ROOT=t.ROOT

def main():
    name=os.environ.get('BOSS_PARTICLE_ENCOUNTER','ssz')
    encounter,stage,default_pose={'bbz':(2,0x204,'24:0'),'ssz':(3,0x304,'86:0'),'aa':(4,0x404,'54:0'),'cttz':(5,0x604,'55:0'),'final':(6,0x800,'75:0')}[name]
    symbols=Path(os.environ.get('BOSS_PARTICLE_SYMBOLS',str(t.ROM.with_suffix(''))+'-symbols'))
    report_path=symbols/f'boss-{name}-render-source.json'
    if not report_path.exists():report_path=ROOT/f'32x/generated/boss-{name}-render-source.json'
    report=json.loads(report_path.read_text())
    pose=os.environ.get('BOSS_PARTICLE_POSE',default_pose)
    image=t.ROM.read_bytes();bank_at=t.addr('CB_Bank_'+name)
    bank_size=struct.unpack_from('>I',image,bank_at+28)[0]
    bank=image[bank_at:bank_at+bank_size]
    candidate=bytearray(t.ROM.read_bytes())
    struct.pack_into('>HI',candidate,t.addr('CB_Actor'),0x4ef9,0xffffa300)
    alias=re.search(r'^([0-9A-F]{8})[^\n]*\bCB_SSZPanelActor:',t.LIST.read_text(),re.M)
    if alias:struct.pack_into('>HI',candidate,int(alias[1],16),0x4ef9,0xffffa300)
    shared=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
    @lru_cache(None)
    def shlabel(name):
        return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',shared,re.M)[1],16)
    discard=0xa0000+shlabel('FrameStillCurrent')-0x06000000
    candidate[discard:discard+6]=bytes.fromhex('e001000b0009')
    struct.pack_into('>H',candidate,0x18e,sum(struct.unpack('>'+str((len(candidate)-512)//2)+'H',candidate[512:]))&65535)
    t.em.test_rom=lambda:bytes(candidate)
    c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);t.press(c,3);c.run(480)
    c.word(0xa300,0x4e75);__import__('test_level_entry').request_stage(c,stage,encounter=encounter)
    settled=0
    for _ in range(1800):
        c.word(t.P+0x34,127);c.run(1)
        settled=settled+1 if c.byte(0xf600)==12 and c.byte(t.P+5)==2 else 0
        if settled==8:break
    assert settled==8
    t.lng(c,t.P,t.addr('TTZ_Return'));t.lng(c,t.Q,0)
    for a in range(0xd940,0xf500,74):
        for off in range(74):c.byte(a+off,0)
    stem=ROOT/'TEMPfolder/boss-particle-workspace-hook'
    stem.with_suffix('.asm').write_text(f''' org $FFFFA300
 movem.l d0-d7/a0-a6,-(sp)
 tst.b ($FFFF9CB6).w
 beq.s done
 clr.b ($FFFF9CB6).w
 lea 8(a0),a6
 moveq #{report['frame_ids'][pose]},d2
 moveq #0,d3
 jsr (${t.addr('CB_QueueDissolve'):X}).l
done: movem.l (sp)+,d0-d7/a0-a6
 rts
''')
    p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
    assert p.returncode==0,p.stdout+p.stderr
    for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,b)
    obj=0xd940;t.lng(c,obj,t.addr('CB_Actor'))
    c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+100)
    presentation=RenderState(c)
    base=shlabel('BGTexture')-0x06000000
    workspace=struct.unpack_from('>I',bank,44)[0]+base
    private_path=symbols/f'boss-{name}-kernel-0.lst'
    if not private_path.exists():private_path=ROOT/f'32x/generated/boss-{name}-kernel-0.lst'
    private=private_path.read_text()
    scale=int(re.search(r'^([0-9A-F]+)[^\n]*\bEggScaled:',private,re.M)[1],16)+report['kernel_offsets'][0]
    def snapshot():
        presentation.sample();raw=presentation.buffer.raw;pos=12
        while pos+5<len(raw):
            kind,length=struct.unpack_from('<BI',raw,pos);pos+=5
            if kind==36:return t.swapped(raw[pos:pos+length])
            pos+=length
        raise AssertionError('No SH2 memory')
    shadow_at=shlabel('StageMaskSpace')-0x06000000+22016
    shadow_reference=snapshot()[shadow_at:shadow_at+512] if report.get('palette_shadow_bytes') else None
    def checkcode(ram):
        if shadow_reference is not None:assert ram[shadow_at:shadow_at+512]==shadow_reference,'Particle/cache allocation overwrote the frame CLUT shadow'
        assert ram[base+scale:base+scale+64]==bank[scale:scale+64],'Particle owner overwrote sampler code'
        owned=bool(struct.unpack_from('>I',ram,workspace+68)[0])
        first=5632 if owned else report.get('normal_first_cache_bytes',22528)
        pool=shlabel('StageMaskSpace')
        expected_base=pool+16384 if owned else pool
        actual=lambda n:struct.unpack_from('>I',ram,shlabel(n)-0x06000000)[0]
        assert actual('SSZCacheFirstBytes')==first,'Particle prefix ownership differs'
        assert actual('SSZCacheFirstBase')&0x1fffffff==expected_base,'Particle prefix base overlaps pool/shadow'
        capacity=(72768 if name=='cttz' else 64576)-report['bank_bytes']+first
        assert actual('SSZCacheCapacity')==capacity,'Particle tail capacity differs from actual bank ownership'
        assert actual('SSZCachedEnd')<=capacity and actual('SSZCacheFirstEnd')<=first,'Cache cursor left its owned spans'
    birth_proof=os.environ.get('BOSS_PARTICLE_BIRTH_PROOF')=='1';birth_checks=0;birth_rng=Random(0)
    def expected_births(flip):
        source=json.loads((ROOT/f'exports/Chaotix Bosses/{name}-sprites.json').read_text())
        b,i=map(int,pose.split(':'));f=source['banks'][str(b)][i];pixels=bytes.fromhex(f['pixels']);rows=[]
        for y in range(f['height']):
            for x in range(f['width']):
                color=pixels[y*f['width']+x]
                if not color:continue
                sx=160+(-f['x']-1-x if flip&1 else f['x']+x)
                sy=100+(-f['y']-1-y if flip&2 else f['y']+y)
                assert 0<=sx<320 and 0<=sy<224,'Birth proof needs all initial points onscreen'
                random=birth_rng.next();rows.append((sx,sy,report['source_color_map'][str(color)],(random>>16)&255,(random&63)+32,(random>>8)&7))
                if len(rows)==2048:return rows
        return rows
    def check_births(ram,expected):
        nonlocal birth_checks
        pool=struct.unpack_from('>I',ram,workspace+16)[0]&0x1fffffff
        for i,wanted in enumerate(expected):
            v=unpack(ram[pool-0x06000000+i*8:pool-0x06000000+i*8+8]);actual=v[:4]+v[5:]
            assert actual==wanted,('Original particle birth order/position/color/RNG changed',pose,i,actual,wanted)
        birth_checks+=len(expected)
    for _ in range(32):c.run(1);checkcode(snapshot())
    expected=expected_births(0)if birth_proof else None;birth_checked=False
    c.byte(0x9cb6,1);peak=0;ages=set();last_count=0
    for frame in range(240):
        c.run(1);ram=snapshot();checkcode(ram)
        count=struct.unpack_from('>I',ram,workspace+24)[0]
        assert count<=2048,count
        if birth_proof and not birth_checked and count==len(expected):check_births(ram,expected);birth_checked=True
        peak=max(peak,count)
        if count:
            pool=struct.unpack_from('>I',ram,workspace+16)[0]&0x1fffffff
            x,y,color,angle,age,life,A=unpack(ram[pool-0x06000000:pool-0x06000000+8])
            ages.add(age);assert 1<=color<=95 and 32<=life<=95
        last_count=count
    assert peak>0 and len(ages)>2 and last_count==0,(peak,ages,last_count)
    if birth_proof:assert birth_checked,'Full birth population was not observed'
    assert struct.unpack_from('>I',ram,shlabel('SSZCacheFirstBytes')-0x06000000)[0]==report.get('normal_first_cache_bytes',22528),'Expired particles retained the reduced pose cache'
    assert struct.unpack_from('>I',ram,workspace+68)[0]==0,'Particle ownership was not released'
    repeated_peaks=[]
    for flip in (1,2,3):
        expected=expected_births(flip)if birth_proof else None;birth_checked=False
        c.byte(obj+8+0x21,flip);c.byte(0x9cb6,1);repeat_peak=0
        for _ in range(160):
            c.run(1);ram=snapshot();checkcode(ram)
            count=struct.unpack_from('>I',ram,workspace+24)[0]
            assert count<=2048
            if birth_proof and not birth_checked and count==len(expected):check_births(ram,expected);birth_checked=True
            repeat_peak=max(repeat_peak,count)
        assert repeat_peak>0 and count==0,(flip,repeat_peak,count)
        if birth_proof:assert birth_checked,('Full flipped birth population was not observed',flip)
        assert struct.unpack_from('>I',ram,workspace+68)[0]==0
        assert struct.unpack_from('>I',ram,shlabel('SSZCacheFirstBytes')-0x06000000)[0]==report.get('normal_first_cache_bytes',22528)
        repeated_peaks.append(repeat_peak)
    # Isolate one genuine live particle in a snapshot. At A=0 its first eight
    # positions are identical, so its framebuffer write can be checked without
    # depending on which CPU instruction the host frame boundary interrupts.
    c.byte(0x9cb6,1);c.run(4);ram=snapshot()
    assert struct.unpack_from('>I',ram,workspace+24)[0]>0
    pool=struct.unpack_from('>I',ram,workspace+16)[0]&0x1fffffff
    color=ram[pool-0x06000000+4]
    state=bytearray(presentation.buffer.raw);offset=12
    while offset+5<len(state):
        kind,length=struct.unpack_from('<BI',state,offset);offset+=5
        if kind==36:break
        offset+=length
    else:raise AssertionError('No SH2 state chunk')
    for at,payload in((workspace+24,struct.pack('>I',1)),(pool-0x06000000,pack(160,100,color,0,0,95,0))):
        for i,value in enumerate(payload):state[offset+((at+i)^1)]=value
    import ctypes as C
    assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state))
    c.run(6);chunks=t.state_chunks(c);framebuffer=t.swapped(chunks[37])
    display=(struct.unpack_from('<H',chunks[32],0x4a)[0]&1)*131072
    line=struct.unpack_from('>H',framebuffer,display+100*2)[0]*2
    assert framebuffer[display+line+160]==color,('Particle did not reach the displayed framebuffer',color,framebuffer[display+line+160])
    result=dict(passed=True,encounter=name,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),source_pose=pose,peak_particles=peak,observed_ages=sorted(ages),empty_ticks=32,repeated_flipped_spawns=repeated_peaks,expired_particles=last_count,live_particle_framebuffer_write=True,palette_shadow_preserved=shadow_reference is not None,original_birth_records_checked=birth_checks,scope='Integrated workspace/code integrity, particle lifecycle and framebuffer write; obsolete-frame discard disabled in memory, no timing conclusion.')
    suffix=('' if pose=='86:0' else '-'+pose.replace(':','-'))if name=='ssz' else '-'+name+'-'+pose.replace(':','-')
    (ROOT/f'32x/generated/test-boss-particle-workspace{suffix}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main();sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
