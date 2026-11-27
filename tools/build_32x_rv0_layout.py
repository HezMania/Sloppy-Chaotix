"""Generate an isolated fixed-window RV0 native layout/size audit (not a runnable ROM)."""
import argparse,json,re,subprocess,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
GROUPS=[
 ('mapper',['32x/rom-map68k.asm']),
 ('world',['_inc/World Objects.asm','_inc/World Hub.asm']),
 ('knuckles',['32x/generated/knuckles-bank.asm','_incObj/Knuckles.asm']),
 ('egg_combi',['_inc/Egg Barrier.asm','_inc/Combi Catcher.asm','32x/generated/combi-bank.asm','32x/generated/clone-palettes.asm']),
 ('island',['_inc/Island Config.asm','_inc/Island Objects.asm']),
 ('terrain_wrappers',['_inc/BBZ Dictionary Stream.asm','_inc/World Config.asm','_inc/CTTZ Config.asm','_inc/CTTZ Objects.asm','_incObj/Super Sonic.asm','32x/generated/super-sonic.asm']),
 ('world_players',['_inc/World Launch Players.asm','_inc/Blue Ring.asm','_incObj/Super Stars.asm','_incObj/Super Music.asm']),
 ('boss_native',['_inc/Chaotix Boss Integration.asm','32x/boss-bbz-hscroll68k.asm','32x/boss-bbz-static68k.asm']),
 ('resident_helpers',['32x/boss-cttz-compound68k.asm','32x/boss-bbz-hscroll-key68k.asm','_inc/Chaotix Boss Ring Floor.asm','32x/boss-ring-append68k.asm','32x/boss-sqrt68k.asm','32x/generated/boss-cttz-compound-sources.asm','32x/boss-update-credits68k.asm']),
]
def expand(text,seen=None):
    seen=set() if seen is None else seen
    result=[text]
    for match in re.finditer(r"\binclude\s+(?:\"([^\"]+)\"|'([^']+)')",text,re.I):
        name=match[1] or match[2]
        p=ROOT/name.replace('\\','/')
        if p in seen:continue
        seen.add(p)
        if p.exists():result.append(expand(p.read_text(errors='replace'),seen))
    return '\n'.join(result)
def labels(text):
    return set(re.findall(r'^\s*([A-Za-z_]\w*)\s*(?::|\s+equ\b)',text,re.M|re.I))
def listing_labels(text):
    out={}
    for m in re.finditer(r'^([0-9A-F]{8})[ \t]+(?:[0-9A-F]{4}\+?[ \t]+)*([A-Za-z_]\w*):([^\n]*)',text,re.M):
        if re.match(r'[ \t]*equ\b',m[3],re.I):continue
        out[m[2]]=int(m[1],16)
    return out

def generate(stem,baseline=None,asset_symbols=None,hot_blob=None,preview=False):
    original=(ROOT/'sonic.asm').read_text();core=original[:original.index('Art_Sonic:')]
    preview_integration=None
    if preview:
        front=ROOT/'TEMPfolder/rv0-preview-frontend.asm'
        front.write_text((ROOT/'_inc/Crackers Frontend.asm').read_text().replace('CB_MenuEnabled: equ 0','CB_MenuEnabled: equ 1').replace("Crackers_SelectHeading: dc.b 'LEVEL SELECT',0","Crackers_SelectHeading: dc.b 'EXPERIMENTAL',0"),encoding='utf-8')
        core=core.replace('"_inc/Crackers Frontend.asm"','"TEMPfolder/rv0-preview-frontend.asm"')
        native=ROOT/'TEMPfolder/rv0-preview-native.asm'
        body=(ROOT/'32x/boss-pipeline-native.asm').read_text().replace('BPN_ColdEntry:\n','BPN_ColdEntry:\n jsr (RV0_PreviewRequest).l\n',1).replace(' move.w #BPN_OwnerValue,(BPN_OwnerMagic).w\n jsr (CBMD_PinSceneScroll).l',' move.w #BPN_OwnerValue,(BPN_OwnerMagic).w\n jsr (RV0_PreviewEnable).l\n jsr (CBMD_PinSceneScroll).l',1)
        native.write_text(body,encoding='utf-8')
        preview_integration=ROOT/'TEMPfolder/rv0-preview-integration.asm'
        preview_integration.write_text((ROOT/'_inc/Chaotix Boss Integration.asm').read_text().replace('"32x/boss-pipeline-native.asm"','"TEMPfolder/rv0-preview-native.asm"'),encoding='utf-8')

    needle='        dcb.b $10000-*,0 ; keep game execution outside the BIOS-overlay page\n        endc'
    assert needle in core
    core=core.replace('beq.s\tlocret_16DA','beq.w\tlocret_16DA')
    core=core.replace(needle,'        dcb.b $4000-*,0 ; fixed RV0 code follows bootstrap\n        endc\n        obj $880000+*',1)
    tail=['RV0_core_End:']
    for group,files in GROUPS:
        if group=='terrain_wrappers':continue
        tail.append('RV0_'+group+'_Start:')
        if group=='boss_native':tail.append('CB_NativeStart:')
        tail.extend(' include "'+('TEMPfolder/rv0-preview-integration.asm' if preview and f=='_inc/Chaotix Boss Integration.asm'else f)+'"'for f in files)
        if group=='boss_native':tail.append('CB_NativeEnd:')
        tail.append('RV0_'+group+'_End:')
    if preview:
        tail.append('RV0_PreviewRequest:\n cmpi.b #1,(v_egg_encounter).w\n blo.s @done\n cmpi.b #7,(v_egg_encounter).w\n bhi.s @done\n move.w #2,(BPN_ColdRequest).w\n@done:\n rts\nRV0_PreviewEnable:\n move.w #1,(BPN_UseFIFO).l\n move.b #1,(CBMD_MainEnable).l\n rts\n')
    tail+=['S3K_DriverImage: incbin "sound/s3k/generated/driver.bin"','RV0_CodeEnd:',' objend','RV0_PhysicalCodeEnd:']
    if hot_blob:tail.append(' incbin "'+str(hot_blob.relative_to(ROOT))+'"')
    tail+=['RV0_HotDataEnd:',' if *>$57000',' inform 3,"RV0 hot data overlaps diagnostic area"',' endc',
           ' dcb.b $57000-*,$FF',' obj $8D7000','RuntimeDiagnosticStart:',' dcb.b $1000,$FF','RuntimeDiagnosticEnd:',' objend',
           'RV0_BossSoundPhysical: incbin "sound/s3k/generated/bossmusic.bin"',' if *>$60000',' inform 3,"Boss sound exceeds fixed slot"',' endc',' dcb.b $60000-*,$FF',
           'RV0_MainSoundPhysical: incbin "sound/s3k/generated/rom.bin",0,$8C00',' obj $880000+*','RV0_terrain_wrappers_Start:']
    tail.extend(' include "'+f+'"'for name,files in GROUPS if name=='terrain_wrappers'for f in files)
    tail+=['RV0_terrain_wrappers_End:',' objend',' if *>$6F200',' inform 3,"RV0 terrain code exceeds verified sound padding"',' endc',
           ' dcb.b $6F200-*,$FF',' incbin "sound/s3k/generated/rom.bin",$F200,$10E00','RV0_FixedEnd:',
           ' if *<>$80000',' inform 3,"RV0 fixed window is not512KB"',' endc']
    fixed=core+'\n'+'\n'.join(tail)+'\n';defined={n.lower() for n in labels(expand(fixed))}
    extra={'S3K_SoundROM':0x8e0000,'BossMusicROM':0x8d8000,'EndOfRom':0x400000}
    equates={}
    if asset_symbols is not None:
        old=asset_symbols;equates=asset_symbols
    else:
        oldtext=baseline.read_text(errors='replace');old=listing_labels(oldtext)
        for value,name in re.findall(r'^[0-9A-F]{8}\s+=([0-9A-F]+)\s+([A-Za-z_]\w*):?',oldtext,re.M): old[name]=int(value,16);equates[name]=int(value,16)
    far={n:v for n,v in old.items()if (0x200<=v<0x400000 or n in equates) and re.match(r'^[A-Za-z_]\w*$',n) and n.lower() not in defined and n not in extra}
    header='Hybrid32X: equ 1\nRV0_LayoutOnly: equ 1\n'+''.join(f'{n}: equ ${v:X}\n'for n,v in sorted({**far,**extra}.items()))
    stem.with_suffix('.asm').write_text(header+fixed,encoding='utf-8')
    report=dict(layout_only_not_runnable=True,core_start=0x4000,fixed_code_limit=0x57000,boss_sound_physical=0x58000,main_sound_physical=0x60000,fixed_end=0x80000,groups=GROUPS,far_asset_aliases=len(far),far_aliases_are_old_physical_not_repacked=True,source_sha256=hashlib.sha256(original.encode()).hexdigest())
    return report

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stem',type=Path,default=ROOT/'TEMPfolder/rv0-fixed-layout');ap.add_argument('--baseline-listing',type=Path,default=ROOT/'TEMPfolder/boss-startup-drain-fixed-base.lst');ap.add_argument('--assemble',action='store_true');a=ap.parse_args();stem=a.stem.resolve();report=generate(stem,a.baseline_listing)
    if a.assemble:
        rel=lambda p:str(p.relative_to(ROOT));r=subprocess.run([str(ROOT/'asm68k.exe'),'/k','/p','/o','ae-',f'{rel(stem.with_suffix(".asm"))},{rel(stem.with_suffix(".bin"))},,{rel(stem.with_suffix(".lst"))}'],cwd=ROOT,capture_output=True,text=True);log=r.stdout+r.stderr;stem.with_suffix('.log').write_text(log,encoding='utf-8');report['zero_error_assembly']=r.returncode==0 and bool(re.search(r'^0 error\(s\)',log,re.M))
        if stem.with_suffix('.lst').exists():
            syms=listing_labels(stem.with_suffix('.lst').read_text(errors='replace'));report['resolved_fixed_physical_end']=syms.get('RV0_PhysicalCodeEnd');report['group_CPU_ranges']={name:[syms.get('RV0_'+name+'_Start'),syms.get('RV0_'+name+'_End')]for name,_ in GROUPS};report['code_slack_before_sound']=0x58000-syms.get('RV0_PhysicalCodeEnd',0)
        print(log[-5000:])
    stem.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps(report))
if __name__=='__main__':main()
