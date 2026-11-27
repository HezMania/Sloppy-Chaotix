"""Music-only playback checks for every added score and stable external SFX IDs.

ENGINE_TEST_ROM/LISTING select a fully integrated candidate. --fixture instead
uses the published ROM plus sound-only patches; that fixture is deliberately
not a gameplay, artwork, resource-placement or performance result.
"""
import ctypes as C, hashlib, json, os, re, struct, subprocess, sys, traceback, wave
from pathlib import Path
import test_sound as em
from test_32x_sonic import physical_rom_offset,rom_bytes,patch_rom,pack_rom,diagnostic_rom_address
from build_boss_music import SONGS

ROOT=Path(__file__).resolve().parents[1]


def main():
    fixture='--fixture' in sys.argv
    rompath=Path(os.environ.get('ENGINE_TEST_ROM',ROOT/'sonic-engine.32x'))
    listing=Path(os.environ.get('ENGINE_TEST_LISTING',ROOT/'sonic32x.lst')).read_text()
    def address(name):
        m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+name+':',listing,re.M)
        if not m:raise ValueError(name)
        return int(m[1],16)
    data=bytearray(rompath.read_bytes())
    symbols={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())}
    songs={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/boss-rom.h').read_text())}
    if fixture:
        mapping=json.loads((ROOT/'sound/s3k/generated/rv0-address-map.json').read_text()) if (ROOT/'sound/s3k/generated/rv0-address-map.json').exists() else None
        if mapping and mapping['runtime_RV']==0:assert 0x880000<=address('PlaySound')<0x900000,'RV0 sound driver requires a matching fixed-window ROM, not the old RV1 publication'
        driver=(ROOT/'sound/s3k/generated/driver.bin').read_bytes()
        at=address('S3K_DriverImage');patch_rom(data,at,driver)
        sound=(ROOT/'sound/s3k/generated/rom.bin').read_bytes()
        if mapping and mapping['runtime_RV']==0:patch_rom(data,mapping['main_physical_base'],sound)
        else:
            for start,end in ((0,0x8c00),(0xf200,0x10000),(0x10000,0x1e978)):patch_rom(data,0x80000+start,sound[start:end])
        table=(ROOT/'sound/s3k/interface.asm').read_text().split('S3K_CommandMap:',1)[1]
        table=bytes(int(v,16)for v in re.findall(r'\$([0-9A-Fa-f]{2})',table))
        assert len(table)==256
        at=address('S3K_CommandMap');patch_rom(data,at,table)
        bank=(ROOT/'sound/s3k/generated/bossmusic.bin').read_bytes()
        at=songs['BossMusicStart'];count=songs['BossMusicEnd']-at
        patch_rom(data,at,bank[:count])
    # Requests enter through the original native PlaySound path once per VBlank.
    hook=ROOT/'TEMPfolder/boss-music-hook'
    base=diagnostic_rom_address(offset=0xC00,size=256,legacy=0x95000);assert rom_bytes(data,base,256)==b'\xff'*256
    hook.with_suffix('.asm').write_text(f' org ${base:X}\n moveq #0,d0\n move.b ($FFFFF5C0).w,d0\n beq.s done\n clr.b ($FFFFF5C0).w\n jsr (${address("PlaySound"):X}).l\ndone: rts\n')
    p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(hook.with_suffix('.asm'))+','+str(hook.with_suffix('.bin'))],capture_output=True)
    assert p.returncode==0,p.stdout+p.stderr
    code=hook.with_suffix('.bin').read_bytes();assert len(code)<=256;patch_rom(data,base,code)
    assert rom_bytes(data,address('VBla_Music'),2)==bytes.fromhex('4eb9');pack_rom('>I',data,address('VBla_Music')+2,base)
    struct.pack_into('>H',data,0x18e,sum(struct.unpack('>'+str((len(data)-512)//2)+'H',data[512:]))&65535)
    sha=hashlib.sha256(data).hexdigest();em.test_rom=lambda:bytes(data)
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);__import__('test_32x_sonic').wait_mapped_title(c)
    c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    assert c.byte(0xf600)==12,'Fixture did not enter normal gameplay'
    ret=address('TTZ_Return');c.word(0xd000,ret>>16);c.word(0xd002,ret)
    first=symbols['zTracksStart'];stride=symbols['TrackSize']
    def zram():
        c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();b=C.create_string_buffer(size)
        assert c.dll.retro_serialize(b,size);raw=b.raw;at=12
        while at+5<len(raw):
            kind,count=struct.unpack_from('<BI',raw,at);at+=5
            if not count:break
            if kind==4:return raw[at:at+count]
            at+=count
        raise AssertionError('Missing Z80 state')
    def pc(z,i):return struct.unpack_from('<H',z,first+i*stride+3)[0]
    results=[]
    for prefix,command,internal in SONGS:
        low=0x8000|(songs[f'Music{command:02X}']&0x7fff)
        end=0x8000|(songs[f'Music{command:02X}End']&0x7fff)
        text=(ROOT/f'sound/s3k/music/Boss {prefix} Source.asm').read_text()
        tempo=int(re.search(r'smpsHeaderTempo\s+\$[0-9A-F]+,\s*\$([0-9A-F]+)',text)[1],16)
        c.command(command,4);c.audio.clear();audio=bytearray();last=None;wraps=0;positions=set();samples=set()
        for tick in range(6000):
            c.word(0xfe22,0);c.word(0xfe24,0);c.run(8);z=zram()
            assert z[symbols['zCurrentTempo']]==tempo,(prefix,'tempo',z[symbols['zCurrentTempo']],tempo)
            assert all(z[first+i*stride]&128 for i in range(9)),(prefix,'stopped part',tick)
            assert all(low<=pc(z,i)<end for i in range(9)),(prefix,'out-of-song stream',tick)
            assert all(0x2a<=z[first+i*stride+9]<=0x30 for i in range(9)),(prefix,'stack',tick)
            samples.add(z[first+13]);positions.add(pc(z,1))
            if z[first+9]==0x2e:
                returning=struct.unpack_from('<H',z,first+0x2e)[0]
                if last is not None and returning<last:wraps+=1
                last=returning
            if len(audio)<44100*4*20:audio.extend(c.audio[:44100*4*20-len(audio)])
            c.audio.clear()
            if wraps>=2 and len(positions)>=10:break
        assert wraps>=2 and len(positions)>=10,(prefix,wraps,len(positions))
        assert samples<={0x80,0x81,0x82,0x83,0xa0,0xa1,0xa2,0xa3,0xa5,0xab,0xac,0xae,0xb0},(prefix,samples)
        pcm=struct.unpack('<'+'h'*(len(audio)//2),audio);assert max(pcm)-min(pcm)>1000,(prefix,'silent')
        with wave.open(str(ROOT/f'sound/s3k/generated/boss-{prefix}-preview.wav'),'wb')as w:
            w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(audio)
        for effect in (0xb5,0xac,0xa1,0xd1,0xd2):
            c.command(effect,4);c.run(60);z=zram()
            assert z[symbols['zCurrentTempo']]==tempo
            assert all(not z[first+i*stride]&4 for i in (1,2,3)),(prefix,'SFX stole melody',effect)
        c.command(0x88,300);assert zram()[symbols['zCurrentTempo']]==tempo,(prefix,'1up restore')
        invincibility=False
        if not fixture and prefix!='Surprise':
            encounter={'Pendulum':2,'ChildsSong':3,'SilverScreen':4,'CrystalNightmare':5,'OrientalLegend':7}[prefix]
            c.byte(0xff8d,encounter)
            c.command(0x87,3)
            display=address('Sonic_Display');c.word(0xd000,display>>16);c.word(0xd002,display)
            c.byte(0xfe2d,1);c.word(0xd036,1);c.run(8)
            z=zram()
            assert z[symbols['zCurrentTempo']]==tempo,(prefix,'Invincibility restored wrong tempo')
            assert all(low<=pc(z,i)<end for i in range(9)),(prefix,'Invincibility restored wrong score')
            c.word(0xd000,ret>>16);c.word(0xd002,ret)
            c.byte(0xff8d,0)
            invincibility=True
        row=dict(song=prefix,command=hex(command),internal_id=hex(internal),DAC_loops=wraps,
                 melody_positions=len(positions),samples=sorted(samples),SFX_commands_unchanged=True,
                 interruptions=True,one_up_restoration=True,invincibility_restoration=invincibility)
        results.append(row);print('PASS',row,flush=True)
    report=dict(passed=True,fixture=fixture,tested_sha256=sha,base_rom_sha256=hashlib.sha256(rompath.read_bytes()).hexdigest(),
                songs=results,scope='Audio unit checks only; no native arena, gameplay or NTSC speed claim')
    (ROOT/'sound/s3k/generated/test-boss-music.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    try:main();sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
