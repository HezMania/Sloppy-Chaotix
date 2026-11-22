exec(open('TEMPfolder/integrate_world2.py').read().split("edit('sonic.asm'")[0])
edit('_inc/Crackers Frontend.asm','        subq.w #4,d6\n        cmpi.w #24,d6\n        bhi.s @next','        subq.w #4,d6\n        cmpi.w #30,d6\n        beq.s @drawTime\n        cmpi.w #24,d6\n        bhi.s @next\n@drawTime:')
edit('_inc/World Hub.asm',' move.w d2,(v_world_pending).w',' move.w d2,(v_world_pending).w\n lea (World_AttractionTimes).l,a1\n add.w d0,d0\n movea.w (a1,d0.w),a1\n move.w (v_world_time).w,(a1)')
edit('_inc/World Hub.asm','World_RequestAttraction:', 'World_AttractionTimes:\n dc.w v_bbz_time,v_ssz_time,v_aa_time,v_cttz_time,v_mm_time\nWorld_RequestAttraction:')
