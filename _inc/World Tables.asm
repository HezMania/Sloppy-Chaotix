World_RuntimeArt0Bytes equ 32768
World_RuntimeArt1Bytes equ 12096
World_Headers:
        lhead 0,World_SharedArt,0,0,World_SharedChunks,bgm_World,palid_BBZ
        lhead 0,World_SharedArt,0,0,World_SharedChunks,bgm_World,palid_BBZ
World_Layouts:
        dc.l World1_MD_Layout,World1_MD_Regions
        dc.l World1_SN_Layout,World1_SN_Regions
World_Collisions:
        dc.l World_Primary,World_Secondary
        dc.l World_Primary,World_Secondary
World_Art:
        dc.l World_SharedArt
        dc.l World_SharedArt
World_RowSets:
        dc.l World_Rows
        dc.l World_Rows
World_Bounds1: dc.w 4,0,7872,0,0,$60
World_Start1: dc.w 184,112
World_Bounds: dc.l World_Bounds1
World_Starts: dc.l World_Start1
World_Palettes:
        dc.l World_Pal1_0,World_Pal1_1,World_Pal1_2,World_Pal1_3
World_ObjectLists:
        dc.l World_Objects1_0,World_Objects1_1,World_Objects1_2,World_Objects1_3
