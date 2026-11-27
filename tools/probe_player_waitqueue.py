"""Instrument legacy queue-wait HV/ACK without removing actors or relaxing sync."""
import hashlib,json,os,re,struct,subprocess,sys
from pathlib import Path
from test_32x_sonic import address,diagnostic_rom_address,rom_bytes,patch_rom
ROOT=Path(__file__).resolve().parents[1]

def main():
    path=Path(os.environ['ENGINE_TEST_ROM']);data=bytearray(path.read_bytes())
    original=address('Mars_WaitQueued');source=(ROOT/'32x/boot.asm').read_text()
    body=source.split('Mars_WaitQueued:',1)[1].split('Mars_ConsumeFrame:',1)[0]
    names=('v_egg_encounter','BPN_OwnerValue','BPN_OwnerMagic','BPN_Mode','BPN_LatePump','v_mars_master','v_mars_seq')
    listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
    def symbol(n):
        m=re.search(r'^[0-9A-F]{8}\s+=([0-9A-F]+)\s+'+n+r'\b',listing,re.M)
        return int(m[1],16)if m else address(n)
    equates=''.join(f'{n}: equ ${symbol(n):X}\n'for n in names)
    stem=ROOT/'TEMPfolder/player-waitqueue-reference'
    def assemble(stem,text):
        stem.with_suffix('.asm').write_text(text)
        p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
        assert not p.returncode,p.stdout+p.stderr
        return stem.with_suffix('.bin').read_bytes()
    reference=assemble(stem,equates+f' org ${original:X}\nReferenceWait:'+body)
    assert rom_bytes(data,original,len(reference))==reference,'Source wait differs from immutable candidate'
    base=diagnostic_rom_address(offset=0x400,size=0x200)
    assert rom_bytes(data,base,0x200)==b'\xff'*0x200
    marker=0xffffd000+20*74
    # DisplaySprite's marker has no gameplay callback; its unused tail fields
    # are diagnostic-only and neither alter actor count nor dispatcher cost.
    capture=lambda off:f' move.w sr,-(sp)\n move.w ($C00008).l,(${marker+off:04X}).w\n move.w ($FFFFF58E).w,(${marker+off+2:04X}).w\n move.w ($A1512A).l,(${marker+off+4:04X}).w\n move.w (sp)+,sr\n'
    code=assemble(ROOT/'TEMPfolder/player-waitqueue-probe',equates+f' org ${base:X}\nProbe:\n'+capture(0x30)+' bsr.w ReferenceWait\n'+capture(0x36)+' rts\nReferenceWait:'+body)
    assert len(code)<=0x200
    patch_rom(data,base,code);patch_rom(data,original,struct.pack('>HI',0x4ef9,base))
    if 0x880000<=original<0x900000:
        irqbase=diagnostic_rom_address(offset=0x600,size=0x200)
        assert rom_bytes(data,irqbase,0x200)==b'\xff'*0x200
        for label,offset,area in(('Mars_ConsumeFrame',0,0x3c),('Mars_UploadSprites',0x80,0x44)):
            target=address(label);stolen=rom_bytes(data,target,6)
            assert stolen[:2]==bytes.fromhex('0c38'),'Expected complete CMPI.B absolute-short prefix'
            asm=f' org ${irqbase+offset:X}\n move.w sr,-(sp)\n move.w ($C00008).l,(${marker+area:X}).w\n move.w ($FFFFFE04).w,(${marker+area+2:X}).w\n'
            if label=='Mars_ConsumeFrame':asm+=f' move.w ($FFFFF58E).w,(${marker+area+4:X}).w\n move.w ($A1512A).l,(${marker+area+6:X}).w\n'
            asm+=' move.w (sp)+,sr\n dc.b '+','.join(f'${b:02X}'for b in stolen)+f'\n jmp (${target+6:X}).l\n'
            hook=assemble(ROOT/f'TEMPfolder/player-irq-{label}',asm);assert len(hook)<=0x80
            patch_rom(data,irqbase+offset,hook);patch_rom(data,target,struct.pack('>HI',0x4ef9,irqbase+offset))
    struct.pack_into('>H',data,0x18e,sum(struct.unpack('>'+str((len(data)-512)//2)+'H',data[512:]))&65535)
    out=ROOT/'TEMPfolder/player-waitqueue-probe.32x';out.write_bytes(data)
    env=dict(os.environ,ENGINE_TEST_ROM=str(out),PLAYER_SYNC_TRACE=str(ROOT/'TEMPfolder/player-waitqueue-phase.json'))
    result=subprocess.run([sys.executable,str(ROOT/'tools/test_32x_sonic.py'),'auto'],env=env,capture_output=True,text=True)
    (ROOT/'TEMPfolder/player-waitqueue-probe.log').write_text(result.stdout+result.stderr)
    report=dict(base_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),instrumented_sha256=hashlib.sha256(data).hexdigest(),original_source_bytes_exact=True,marker_tail_RAM=hex(marker+0x30),exit_code=result.returncode,scope='Phase diagnostic only; original sync assertions and actors unchanged; wrapper overhead exists')
    (ROOT/'TEMPfolder/player-waitqueue-probe.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))

if __name__=='__main__':main()


