"""Disposable menu-input-only Fusion fixtures; no gameplay/startup driver patches."""
import argparse,hashlib,json,re,struct,subprocess,shutil
from pathlib import Path
from test_32x_sonic import physical_rom_offset,rom_bytes,patch_rom,diagnostic_rom_address
ROOT=Path(__file__).resolve().parents[1]
GAP=0x95000;END=0x95200

def symbols(path):
    text=path.read_text(errors='replace')
    values={name:int(value,16) for value,name in re.findall(r'^([0-9A-F]{8})[^\n]*?\b(\w+):',text,re.M)}
    for value,name in re.findall(r'^[0-9A-F]{8}\s+=([0-9A-F]+)\s+(\w+):',text,re.M):values[name]=int(value,16)
    return values

def make(rom,listing,encounter,party,output):
    rom=rom.resolve();listing=listing.resolve();output=output.resolve()
    assert 1<=encounter<=7 and party in (0,1)
    original=rom.read_bytes();data=bytearray(original);syms=symbols(listing);entry=syms['Crackers_Navigate']
    gap=diagnostic_rom_address(offset=0x400,size=1024,legacy=GAP,symbol_lookup=lambda k:syms[k])
    limit=gap+(1024 if 0x880000<=entry<0x900000 else END-GAP)
    entry_file=physical_rom_offset(entry,image=data,size=8);gap_file=physical_rom_offset(gap,image=data,size=limit-gap)
    # These are two complete 4-byte instructions. A six-byte span is unsafe.
    expected=bytes.fromhex('1038 F605 0200 0003')
    assert rom_bytes(data,entry,8)==expected,('Navigate entry mismatch',hex(entry))
    assert rom_bytes(data,gap,limit-gap)==b'\xff'*(limit-gap),'Diagnostic menu helper gap is not free'
    output.parent.mkdir(parents=True,exist_ok=True)
    source=output.with_suffix('.helper.asm');binary=output.with_suffix('.helper.bin');helperlisting=output.with_suffix('.helper.lst')
    names=['cs_screen','cs_selection','cs_playerchoice','v_playermode','v_placeholdercharacter','v_jpadpress1','Crackers_ScrollSelect']
    asm='\n'.join(f'{name}: equ ${syms[name]:X}'for name in names)+f"""
 org ${gap:X}
Fusion_AutoMenu:
 move.w sr,-(sp)
 movem.l d0-d7/a0-a6,-(sp)
 tst.w (cs_screen).w
 beq.s @title
 cmpi.w #1,(cs_screen).w
 bne.s @done
 move.w #{34+encounter},(cs_selection).w
 move.w #{34+encounter},d1
 jsr (Crackers_ScrollSelect).l
 bra.s @start
@title:
 move.w #3,(cs_selection).w
@start:
 move.w #{party},(cs_playerchoice).w
 move.w #{party},(v_playermode).w
 clr.b (v_placeholdercharacter).w
 move.b #$80,(v_jpadpress1).w
@done:
 movem.l (sp)+,d0-d7/a0-a6
 move.w (sp)+,sr
 rts
Fusion_AutoMenuEnd:
"""
    source.write_text(asm)
    result=subprocess.run([str(ROOT/'asm68k.exe'),'/k','/p','/o','ae-',f'{source.relative_to(ROOT)},{binary.relative_to(ROOT)},,{helperlisting.relative_to(ROOT)}'],cwd=ROOT,capture_output=True,text=True)
    log=result.stdout+result.stderr;output.with_suffix('.helper.log').write_text(log)
    assert result.returncode==0 and re.search(r'^0 error\(s\)',log,re.M),log
    helper=binary.read_bytes();assert 0<len(helper)<=limit-gap
    patch_rom(data,gap,helper)
    patch_rom(data,entry,b'\x4e\xf9'+struct.pack('>I',gap)+b'\x4e\x71')
    checksum=sum(struct.unpack('>'+str((len(data)-0x200)//2)+'H',data[0x200:]))&65535
    struct.pack_into('>H',data,0x18e,checksum)
    changed=[i for i,(a,b)in enumerate(zip(original,data))if a!=b]
    assert all(entry_file<=i<entry_file+8 or gap_file<=i<gap_file+len(helper) or 0x18e<=i<0x190 for i in changed)
    output.write_bytes(data);shutil.copyfile(listing,output.with_suffix('.lst'))
    report=dict(disposable_frontend_fixture=True,base_rom=str(rom),base_sha256=hashlib.sha256(original).hexdigest(),fixture_sha256=hashlib.sha256(data).hexdigest(),encounter=encounter,party=party,entry=hex(entry),whole_instruction_patch_bytes=8,helper_start=hex(gap),helper_end=hex(gap+len(helper)),helper_physical_ROM_offset=hex(gap_file),entry_physical_ROM_offset=hex(entry_file),helper_bytes=len(helper),original_title_levelselect_debug_latch_PlayLevel_unchanged=True,no_gameplay_ACK_MD_FIFO_IRQ_patches=True,changed_bytes=len(changed),listing_is_base_with_helper_listing_separate=True,NTSC_not_tested=True)
    output.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n');return report

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--rom',type=Path);ap.add_argument('--listing',type=Path);ap.add_argument('--encounter',type=int);ap.add_argument('--party',type=int,default=1);ap.add_argument('--output',type=Path);ap.add_argument('--batch',action='store_true');a=ap.parse_args()
    if a.batch:
        reports=[]
        reports.append(make(ROOT/'TEMPfolder/bbz-partner-experimental-menu.32x',ROOT/'TEMPfolder/bbz-partner-experimental-menu.lst',2,a.party,ROOT/'TEMPfolder/fusion-auto-old-bbz.32x'))
        for encounter in range(1,8):reports.append(make(ROOT/'TEMPfolder/boss-startup-fixed.32x',ROOT/'TEMPfolder/boss-startup-fixed.lst',encounter,a.party,ROOT/f'TEMPfolder/fusion-auto-fixed-boss{encounter}.32x'))
        (ROOT/'TEMPfolder/fusion-autoentry-fixtures.json').write_text(json.dumps(reports,indent=2)+'\n');print(json.dumps(reports))
    else:
        if None in (a.rom,a.listing,a.encounter,a.output):ap.error('Specify --batch or --rom --listing --encounter --output')
        print(json.dumps(make(a.rom,a.listing,a.encounter,a.party,a.output)))
if __name__=='__main__':main()
