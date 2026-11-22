from pathlib import Path
import re
def ins(path,table,lines):
 p=Path(path);s=p.read_bytes().decode('latin1');pattern=r'(?m)^([ \t]*zonewarning '+re.escape(table)+r'[^\r\n]*\r?\n)';assert len(re.findall(pattern,s))==1,(path,table);s=re.sub(pattern,lambda m:lines.replace('\n','\r\n')+'\r\n'+m[1],s);p.write_bytes(s.encode('latin1'))
for f in ['_inc/LevelSizeLoad & BgScrollSpeed.asm','_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm']:
 ins(f,'LevelSizeArray','        rept 4\n        dc.w 4,0,$FC0,0,$1000,$60\n        endr')
 ins(f,'LoopTileNums','        dc.l 0')
 if 'zonewarning BGScrollBlockSizes'in Path(f).read_text():ins(f,'BGScrollBlockSizes','        dc.w 0,0,0,0')
ins('_inc/LevelHeaders.asm','LevelHeaders','        lhead 0,Nem_BBZ,0,0,Blk128_BBZ,bgm_ISL,palid_BBZ')
ins('_inc/DebugList.asm','DebugList','        dc.w @BBZ-DebugList')
ins('_inc/Start Location Array - Levels.asm','StartLocArray','        rept 4\n        dc.w $B8,$800\n        endr')
ins('_inc/Pattern Load Cues.asm','PLC_Levels','        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues')
ins('_inc/Pattern Load Cues.asm','PLC_Animals','        dc.w PLC_GHZAnimals-ArtLoadCues')
ins('_inc/Palette Pointers.asm','Pal_Levels','ptr_Pal_Island: palp Pal_BBZ,v_pal_dry,$40')
ins('_inc/AnimateLevelGfx.asm','AniArt_Index','        dc.w AniArt_None-AniArt_Index')
ins('sonic.asm','ColPointers','        dc.l Col_BBZ')
ins('sonic.asm','Level_Index','        rept 4\n        dc.l Level_BBZ,Regions_BBZ\n        endr')
ins('sonic.asm','ObjPos_Index','        rept 4\n        dc.w ObjPos_BBZ-ObjPos_Index,ObjPos_Null-ObjPos_Index\n        endr')
p=Path('sonic.asm');s=p.read_bytes().decode('latin1');a='SetObjectID:\r\n        andi.w #$FF,d0\r\n        beq.s @empty\r\n';assert a in s;s=s.replace(a,a.replace('beq.s','beq.w')+'''        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIsland
        cmpi.w #$60,d0
        blo.s @common
        cmpi.w #$66,d0
        bhi.s @common
        subi.w #$60,d0
        lsl.w #2,d0
        move.l a2,-(sp)
        lea (Island_ObjectPointers).l,a2
        move.l (a2,d0.w),(a1)
        movea.l (sp)+,a2
        rts
@notIsland:
'''.replace('\n','\r\n'),1)
a='Level_LoadPal:\r\n';assert a in s;s=s.replace(a,a+'''        cmpi.b #id_ISL,(v_zone).w
        bne.s @sceneTimeReady
        moveq #0,d0
        move.b (v_act).w,d0
        add.w d0,d0
        move.w d0,(v_island_time).w
@sceneTimeReady:
'''.replace('\n','\r\n'),1)
a='        include "_inc/BBZ Compressed Archive.asm"\r\n';assert a in s;s=s.replace(a,a+'''        include "_inc/Island Config.asm"
        include "_inc/Island Objects.asm"
        include "_inc/Island Archive.asm"
        include "_inc/Island Scenery Archive.asm"
        if Hybrid32X
Island_32XBank: incbin "32x/generated/island-object-bank-packed.bin"
        endc
'''.replace('\n','\r\n'),1);p.write_bytes(s.encode('latin1'))
# Menu grows four rows; preserve existing25 time-controlled rows.
p=Path('_inc/Crackers Frontend.asm');s=p.read_bytes().decode('latin1');s=s.replace('moveq #29,d2','moveq #33,d2').replace('cmpi.w #29,d0','cmpi.w #33,d0');a='        lea (v_cttz_menu_times).w,a0\r\n        moveq #0,d1';b='''        cmpi.w #5,d0
        bhs.s @islandChoice
        lea (v_cttz_menu_times).w,a0
        moveq #0,d1'''.replace('\n','\r\n');assert a in s;s=s.replace(a,b,1)
a='@mmChoice:\r\n';b='''@islandChoice:
        subq.w #5,d0
        ori.w #id_ISL<<8,d0
        bra.w @zone
'''.replace('\n','\r\n');assert a in s;s=s.replace(a,b+a,1)
a='        dc.l Crackers_CTTZ5,Crackers_Back';assert a in s;s=s.replace(a,'        dc.l Crackers_CTTZ5,Crackers_Island1,Crackers_Island2,Crackers_Island3\r\n        dc.l Crackers_Island4,Crackers_Back',1)
a='Crackers_ClearLevelRow:';assert a in s;s=s.replace(a,"Crackers_Island1: dc.b 'ISOLATED ISLAND 1',0\r\nCrackers_Island2: dc.b 'ISOLATED ISLAND 2',0\r\nCrackers_Island3: dc.b 'ISOLATED ISLAND 3',0\r\nCrackers_Island4: dc.b 'ISOLATED ISLAND 4',0\r\n"+a,1);p.write_bytes(s.encode('latin1'))
print('Zone tables/menu/dispatch integrated')
