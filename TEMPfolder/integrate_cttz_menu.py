exec((__import__('pathlib').Path.cwd()/'TEMPfolder/integrate_cttz.py').read_text().split("edit('Constants.asm'")[0])
p=r/'_inc/Crackers Frontend.asm';s=p.read_bytes().decode('latin1').replace('\r\n','\n')
s=s.replace('cs_frame: equ $FFFFA828','cs_frame: equ $FFFFA828\ncs_leveltop: equ $FFFFA82A')
s=s.replace('moveq #24,d2','moveq #29,d2').replace('cmpi.w #24,d0','cmpi.w #29,d0').replace('cmpi.w #19,d6','cmpi.w #24,d6')
s=s.replace('        move.w d1,(cs_selection).w\n@done:','        move.w d1,(cs_selection).w\n        cmpi.w #1,(cs_screen).w\n        bne.s @done\n        bsr.w Crackers_ScrollSelect\n@done:',1)
s=s.replace('        lsr.w #1,d0\n        addi.w #$98,d0','        lsr.w #1,d0\n        move.w (cs_leveltop).w,d1\n        lsl.w #3,d1\n        sub.w d1,d0\n        addi.w #$98,d0',1)
start=s.index('        moveq #0,d6\n@names:',s.index('Crackers_LevelSelect:'));end=s.index('        bsr.w Crackers_EnableMenu',start)
s=s[:start]+'        clr.w (cs_leveltop).w\n        bsr.w Crackers_DrawLevelPage\n'+s[end:]
old='        lea (v_mm_menu_times).w,a0\n        moveq #0,d1'
new='        lea (v_mm_menu_times).w,a0\n        cmpi.w #5,d0\n        blo.s @mmChoice\n        subq.w #5,d0\n        lea (v_cttz_menu_times).w,a0\n        moveq #0,d1\n        move.b (a0,d0.w),d1\n        move.w d1,(v_cttz_time).w\n        ori.w #id_CTZ<<8,d0\n        bra.w @zone\n@mmChoice:\n        moveq #0,d1'
assert old in s;s=s.replace(old,new,1)
for label in ('@timeArray:','@timePaletteArray:'):
 old='        lea (v_mm_menu_times).w,a0\n'+label
 new='        lea (v_mm_menu_times).w,a0\n        cmpi.w #5,d2\n        blo.s '+label[:-1]+'\n        subq.w #5,d2\n        lea (v_cttz_menu_times).w,a0\n'+label
 assert old in s;s=s.replace(old,new,1)
s=s.replace('Crackers_DrawTime:\n        move.w d6,d0','Crackers_DrawTime:\n        move.w d6,d0\n        sub.w (cs_leveltop).w,d0\n        cmpi.w #-4,d0\n        blt.w @timeDone\n        cmpi.w #19,d0\n        bgt.w @timeDone',1)
s=s.replace("Crackers_TimeLetters: dc.b 'MDEN'","@timeDone:\n        rts\nCrackers_TimeLetters: dc.b 'MDEN'",1)
s=s.replace("Crackers_TTZ: dc.b 'TECHNO TOWER ZONE',0","Crackers_TTZ: dc.b 'LEGACY TOWER',0")
s=s.replace('        dc.l Crackers_Back\nCrackers_MM1:', '        dc.l Crackers_CTTZ1,Crackers_CTTZ2,Crackers_CTTZ3,Crackers_CTTZ4\n        dc.l Crackers_CTTZ5,Crackers_Back\nCrackers_MM1:')
s+='\n'+'''Crackers_CTTZ1: dc.b 'TECHNO TOWER 1',0
Crackers_CTTZ2: dc.b 'TECHNO TOWER 2',0
Crackers_CTTZ3: dc.b 'TECHNO TOWER 3',0
Crackers_CTTZ4: dc.b 'TECHNO TOWER 4',0
Crackers_CTTZ5: dc.b 'TECHNO TOWER 5',0
Crackers_ClearLevelRow: dc.b '                                ',0
        even
; Keep twenty-four rows visible, scrolling as the selection reaches an edge.
Crackers_ScrollSelect:
        move.w (cs_leveltop).w,d0
        cmp.w d0,d1
        blo.s @up
        move.w d1,d2
        sub.w d0,d2
        cmpi.w #24,d2
        blo.s @done
        move.w d1,d0
        subi.w #23,d0
        bra.s @store
@up:
        move.w d1,d0
@store:
        move.w d0,(cs_leveltop).w
        bra.s Crackers_DrawLevelPage
@done:
        rts
Crackers_DrawLevelPage:
        movem.l d0-d7/a0-a6,-(sp)
        moveq #0,d7
@row:
        move.w d7,d0
        lsl.w #7,d0
        addi.w #$C194,d0
        move.w d0,-(sp)
        lea (Crackers_ClearLevelRow).l,a1
        bsr.w Crackers_Text
        move.w d7,d6
        add.w (cs_leveltop).w,d6
        move.w d6,d0
        lsl.w #2,d0
        lea (Crackers_LevelNames).l,a0
        movea.l (a0,d0.w),a1
        move.w (sp)+,d0
        bsr.w Crackers_Text
        subq.w #4,d6
        cmpi.w #24,d6
        bhi.s @next
        bsr.w Crackers_DrawTime
@next:
        addq.w #1,d7
        cmpi.w #24,d7
        blo.s @row
        movem.l (sp)+,d0-d7/a0-a6
        rts
'''
p.write_bytes(s.replace('\n','\r\n').encode('latin1'))
