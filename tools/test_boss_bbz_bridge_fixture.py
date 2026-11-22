"""Build a disposable original-code BBZ bridge fixture from the published ROM."""
from pathlib import Path
import re,struct,subprocess

ROOT=Path(__file__).resolve().parents[1]


def build():
    old=(ROOT/'sonic32x.lst').read_text()
    source=(ROOT/'_inc/Chaotix Boss BBZ Bridge.asm').read_text()
    source=source.replace('locVRAM $B800','move.l #$78000002,(vdp_control_port).l')
    names=set(re.findall(r'\b(?:ob[A-Z]\w*|v_\w+|object_size|vdp_control_port)\b',source));equates=[]
    for name in sorted(names):
        m=re.search(r'^00000000\s+=([0-9A-F]+)\s+'+name+r'\b',old,re.M)
        if not m:raise ValueError(name)
        equates.append(f'{name}: equ ${int(m[1],16):X}')
    for name in ('NemDec','FindFreeObj','AA_StandingSlot','RandomNumber','DisplaySprite','DeleteObject','SSZ_Solid'):
        m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+name+':',old,re.M)
        if not m:raise ValueError(name)
        equates.append(f'{name}: equ ${m[1]}')
    art=(ROOT/'_inc/Chaotix Boss Arena Data.asm').read_text()
    art=art[art.index('CB_BBZ_BridgeArt:'):]
    text='\n'.join(equates)+'\nCB_IntroBridgeCounter: equ $FFFFA24D\n org $95000\n'+source+'\n'+art
    stem=ROOT/'TEMPfolder/bbz-bridge-fixture';stem.with_suffix('.asm').write_text(text)
    p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',
        'TEMPfolder/bbz-bridge-fixture.asm,TEMPfolder/bbz-bridge-fixture.bin,,TEMPfolder/bbz-bridge-fixture.lst'],
        cwd=ROOT,capture_output=True,text=True)
    if p.returncode or not re.search(r'^0 error\(s\)',p.stdout,re.M):raise RuntimeError(p.stdout+p.stderr)
    data=bytearray((ROOT/'sonic-engine.32x').read_bytes());payload=stem.with_suffix('.bin').read_bytes()
    if len(payload)>4096 or data[0x95000:0x96000]!=b'\xff'*4096:raise ValueError('Native fixture padding occupied')
    data[0x95000:0x95000+len(payload)]=payload
    struct.pack_into('>H',data,0x18e,sum(struct.unpack('>'+str((len(data)-512)//2)+'H',data[512:]))&65535)
    stem.with_suffix('.32x').write_bytes(data)
    (ROOT/'TEMPfolder/bbz-bridge-combined.lst').write_text(old+'\n'+stem.with_suffix('.lst').read_text())


if __name__=='__main__':build()
