"""Prepare the old mirrored-word experiment without changing production files.

This emits only an audited source copy and a helper-size comparison in TEMPfolder.
Integration/compilation into a resident bank requires a separately frozen build.
"""
import argparse,hashlib,json
from pathlib import Path
from probe_boss_pipeline_gpu_phases import assemble
R=Path(__file__).resolve().parents[1]

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--remove-redundant-check',action='store_true')
 args=p.parse_args()
 baseline=(R/'32x/boss-word-direct.asm').read_text()
 source=baseline
 def change(old,new):
  nonlocal source
  assert source.count(old)==1,old
  source=source.replace(old,new)
 # The sole production entrance already rejects the sentinel before jumping
 # through BossDirectWordAddress. No actor/state mutation occurs in between.
 if args.remove_redundant_check:
  change('        mov.l @(4,r14),r0\n        cmp/eq #-1,r0\n        bt BDW_Fail\n','')
 change('        tst #1,r0\n        bf BDW_Fail\n', '''        and #1,r0
        mov r0,r8
        tst r8,r8
        bt BDW_FlipReady
        cmp/eq r10,r12 ; Require the full true-width span, not padded stride.
        bf BDW_Fail
BDW_FlipReady:
''')
 change('        add r0,r11\n        mov r11,r0\n', '''        add r0,r11
        tst r8,r8
        bt BDW_DestinationReady
        add r10,r11 ; Exclusive true right edge; width50 never includes padding52.
BDW_DestinationReady:
        mov r11,r0
''')
 change('        bf BDW_Tail\n        mov r12,r0\n', '''        bf BDW_Tail
        tst r8,r8
        bt BDW_Store
        add #-4,r11
        swap.b r6,r6
        swap.w r6,r6
        swap.b r6,r6
BDW_Store:
        mov r12,r0
''')
 change('BDW_Advance:\n        add #-4,r13\n', '''BDW_Advance:
        tst r8,r8
        bt BDW_Count
        add #-4,r11
BDW_Count:
        add #-4,r13
''')
 change('        mov.b r0,@r11\n        add #1,r11\n        shll8 r6\n', '''        tst r8,r8
        bt BDW_TailForward
        mov.b r0,@-r11
        bra BDW_TailCount
        nop
BDW_TailForward:
        mov.b r0,@r11
        add #1,r11
BDW_TailCount:
        shll8 r6
''')
 if not args.remove_redundant_check:
  change('        cmp/eq #-1,r0\n        bt BDW_Fail\n', '''        cmp/eq #-1,r0
        bf BDW_StateReady
        bra BDW_Fail
        nop
BDW_StateReady:
''')
 out=R/'TEMPfolder/boss-mirrored-word-proposal.asm'
 out.write_text(source)
 sizes=[]
 for name,text in (('old',baseline),('new',source)):
  payload,_=assemble(R/f'TEMPfolder/boss-mirrored-word-size-{name}', ' org 0\nEggMasterMode: equ 0\n'+text)
  sizes.append(len(payload))
 report=dict(production_source_sha256=hashlib.sha256(baseline.encode()).hexdigest(),
             prototype_source=str(out),helper_bytes_old=sizes[0],helper_bytes_new=sizes[1],
             delta=sizes[1]-sizes[0],production_sources_unchanged=True,
             redundant_check_retained=not args.remove_redundant_check,
             private_banks_unchanged=True,guards='unityXY, full true-width mirrored span, no left clip; unsupported cases fall back')
 out.with_suffix('.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))

if __name__=='__main__':main()
