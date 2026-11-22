from pathlib import Path
r=Path('.')
def edit(p,old,new):
 q=r/p;s=q.read_bytes().decode('latin1');assert old in s,p;q.write_bytes(s.replace(old,new,1).encode('latin1'))
edit('_inc/Crackers Frontend.asm','        clr.w (v_zone).w\r\n        clr.w (f_demo).w','        move.w #id_WORLD*$100,(v_zone).w ; 1P starts in the attraction hub\r\n        clr.w (f_demo).w')
edit('_inc/Pattern Load Cues.asm','\t\tplcm\tNem_Hud, $D940','        if Hybrid32X=0\r\n\t\tplcm\tNem_Hud, $D940')
edit('_inc/Pattern Load Cues.asm','\t\tplcm\tNem_Points, $F2E0','        endc ; 32X HUD, lives and rings are resident bitmap assets\r\n\t\tplcm\tNem_Points, $F2E0')
for p,count,labels in [('_maps/HUD.asm',4,'Map_HUD32X:'),('_maps/Rings.asm',9,''),('_maps/Rings (JP1).asm',9,'')]:
 q=r/p;s=q.read_text();
 if 'HUD' in p:s=s[:s.index('        if Hybrid32X')]
 prefix='        if Hybrid32X\n'+labels+'\n        rept '+str(count)+'\n        dc.w @empty-*-0' # replaced below with named base
 prefix='        if Hybrid32X\n'+labels+'\n@bitmapOnly:\n        rept '+str(count)+'\n        dc.w @empty-@bitmapOnly\n        endr\n@empty: dc.b 0\n        even\n        else\n'
 q.write_bytes((prefix+s+'\n        endc\n').replace('\r\n','\n').replace('\n','\r\n').encode('latin1'))
# Retain debug-coordinate digits, but do not initialize unused legacy HUD digits.
edit('_inc/HUD_Update.asm','Hud_Base:\r\n','Hud_Base:\r\n        if Hybrid32X\r\n        rts ; bitmap HUD supplies all normal counters from the first frame\r\n        else\r\n')
edit('_inc/HUD_Update.asm','; End of function Hud_Base','        endc\r\n; End of function Hud_Base')
