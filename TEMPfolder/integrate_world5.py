exec(open('TEMPfolder/integrate_world2.py').read().split("edit('sonic.asm'")[0])
p='32x/boot.asm'
old='''        lea (v_world_progress).w,a1
        moveq #3,d1
@worldCleared:
        cmpi.b #6,(a1)+
        bne.s @worldNext
        bset d1,d0
@worldNext:
        addq.w #1,d1
        cmpi.w #8,d1
        blo.s @worldCleared'''
new='''        moveq #0,d1
        move.b ($FFFF9FAD).w,d1
        andi.w #31,d1
        lsl.w #3,d1
        or.w d1,d0'''
edit(p,old,new)
