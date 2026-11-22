exec(open('TEMPfolder/integrate_world2.py').read().split("edit('sonic.asm'")[0])
block='''        cmpi.b #id_WORLD,(v_zone).w
        bne.s @worldDebugReady
        tst.w (v_bbz_effects+8).w
        bne.s loc_12C58
@worldDebugReady:
'''
edit('sonic.asm','Sonic_Control:\t; Routine 2\n'+block,'Sonic_Control:\t; Routine 2\n')
edit('sonic.asm','\t\tmove.w\t#1,(v_debuguse).w ; change Sonic into a ring/item',block+'\t\tmove.w\t#1,(v_debuguse).w ; change Sonic into a ring/item')
for f in ('_inc/DeformLayers.asm','_inc/DeformLayers (JP1).asm'):
 edit(f,'\t\tbeq.s\t@bgscroll\n\t\trts','\t\tbeq.s\t@bgscroll\n        cmpi.b #2,(f_nobgscroll).w\n        beq.w World_ScriptDeform\n\t\trts')
 old='''        cmpi.b #id_WORLD,(v_zone).w
        bne.s @ordinaryCamera
        tst.b (World_CameraActive).w
        beq.s @ordinaryCamera
        jsr (World_ApplyScriptCamera).l
        bra.s @fgCameraReady
@ordinaryCamera:
        bsr.w ScrollHoriz
        bsr.w ScrollVertical
@fgCameraReady:'''
 new='''        bsr.w ScrollHoriz
        bsr.w ScrollVertical
World_DeformCameraReady:'''
 edit(f,old,new)
 # This must remain below all DeformLayers @local branches; a global label
 # inside its body would change the assembler's local-label namespace.
 p=Path(f);b=p.read_bytes();cr=b'\r\n'in b;s=b.decode('latin1').replace('\r\n','\n');s=s.replace('World_DeformCameraReady:','@fgCameraReady:',1)
 anchor='Deform_Index:\tdc.w';assert anchor in s
 script='''World_ScriptDeform:
        clr.w (v_fg_scroll_flags).w
        clr.w (v_bg1_scroll_flags).w
        clr.w (v_bg2_scroll_flags).w
        clr.w (v_bg3_scroll_flags).w
        jsr (World_ApplyScriptCamera).l
        bra.w DeformLayers@fgCameraReady

'''
 # asm68k scoped locals cannot be named through concatenation; give the
 # continuation a nonlocal-safe equate at its actual location instead.
 s=s.replace('@fgCameraReady:', '@fgCameraReady:\nWorld_DeformCameraContinuation equ *',1)
 script=script.replace('DeformLayers@fgCameraReady','World_DeformCameraContinuation')
 s=s.replace(anchor,script+anchor,1);p.write_bytes(s.replace('\n','\r\n'if cr else'\n').encode('latin1'))
