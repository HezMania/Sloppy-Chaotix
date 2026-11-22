"""Discover current boss archive origins without using stale packed assets.

Only the five derived CB archives are omitted in this disposable layout pass.
Missing archive labels are expected; all other assembler errors are fatal.
Normal build scripts still perform a complete, zero-error final assembly.
"""
import argparse, re, subprocess, sys
from pathlib import Path
from build_mm_archive_packing import ROOT

PACKED=('Low','High','MusicTail','MMTail','Mid','KnuxTail')

def check_layout_log(text,allowed):
    errors=[line for line in text.splitlines() if re.search(r':\s*(?:Fatal error|Error)\s*:',line,re.I)]
    for line in errors:
        m=re.search(r": Error : Symbol '([^']+)' not defined\s*$",line,re.I)
        if not m or m[1].lower() not in allowed:
            raise RuntimeError('Unexpected layout assembler failure: '+line)
    summary=re.search(r'^([0-9]+) error\(s\)',text,re.M)
    if not summary or int(summary[1])!=len(errors):
        raise RuntimeError('Incomplete or inconsistent layout assembly; see layout log')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--native',action='store_true',help='Layout the native build instead of Hybrid32X')
    args=ap.parse_args()
    directory=ROOT/'TEMPfolder';directory.mkdir(exist_ok=True)
    stem='cb-native-layout' if args.native else 'cb-32x-layout'
    base=directory/stem
    canonical=ROOT/'_inc/Chaotix Boss Arena Data.asm'
    labels=set(re.findall(r'^(\w+):',canonical.read_text(),re.M))|{'CB_Bank_cttz','CB_Bank_kai','CB_Bank_final'}
    constants='\n'.join(line for line in canonical.read_text().splitlines() if re.match(r'^\w+:\s+equ\s',line,re.I))
    source=(ROOT/'sonic.asm').read_text()
    for name in PACKED:
        pattern=r'^\s*include\s+"_inc/CB Packed '+name+r'\.asm"\s*$'
        source,count=re.subn(pattern,'; CB archive omitted only for origin discovery.',source,flags=re.M|re.I)
        if count!=1:raise RuntimeError(f'Expected exactly one CB {name} include; found {count}')
    header=('' if args.native else 'Hybrid32X: equ 1\n')+constants+'\n'
    base.with_suffix('.asm').write_text(header+source)
    rom=base.with_suffix('.bin');listing=base.with_suffix('.lst')
    for output in (rom,listing):
        if output.exists():output.unlink()
    invocation=[str(ROOT/'asm68k.exe'),'/k','/p','/o','ae-',f'{base.with_suffix(".asm").relative_to(ROOT)},{rom.relative_to(ROOT)},,{listing.relative_to(ROOT)}']
    result=subprocess.run(invocation,cwd=ROOT,capture_output=True,text=True)
    log=result.stdout+result.stderr;base.with_suffix('.log').write_text(log)
    check_layout_log(log,{name.lower()for name in labels})
    if not listing.exists():raise RuntimeError('Layout assembler produced no listing')
    data=listing.read_text(errors='replace')
    for label in ('CB_PackedLowStart','CB_PackedMidStart','CB_PackedHighStart','CB_NativeStart','CB_NativeEnd','CB_PackedKnuxTailStart'):
        if not re.search(r'^[0-9A-F]{8}\s+'+label+':',data,re.M):
            raise RuntimeError('Layout listing is missing '+label)
    subprocess.run([sys.executable,str(ROOT/'tools/build_cb_archive_packing.py'),'--listing',str(listing)],cwd=ROOT,check=True)
    print('Boss archive origins refreshed; final assembly is still required.')

if __name__=='__main__':main()
