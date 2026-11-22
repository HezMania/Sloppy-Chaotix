; Generated source-exact Island scenery.
Island_PaletteFrames0: incbin "artunc/Island Scenery/Island_PaletteFrames0.bin"
        even
Island_PaletteFrames1: incbin "artunc/Island Scenery/Island_PaletteFrames1.bin"
        even
Island_PaletteFrames2: incbin "artunc/Island Scenery/Island_PaletteFrames2.bin"
        even
Island_PaletteSet0: dc.w 3
        dc.w 66
        dc.l Island_PaletteFrames0
        dc.w 92
        dc.l Island_PaletteFrames1
        dc.w 94
        dc.l Island_PaletteFrames2
Island_Raster3: incbin "artunc/Island Scenery/Island_Raster3.bin"
        even
Island_RasterFine4: incbin "artunc/Island Scenery/Island_RasterFine4.bin"
        even
Island_RasterFine equ Island_RasterFine4
Island_SceneryRecords:
        dc.w 0,244,3,0
        dc.l Island_Raster3,Island_PaletteSet0
        dc.l 0,0,0,0
        dc.w 0,244,3,0
        dc.l Island_Raster3,Island_PaletteSet0
        dc.l 0,0,0,0
        dc.w 0,239,4,0
        dc.l Island_Raster3,Island_PaletteSet0
        dc.l 0,0,0,0
        dc.w 0,253,15,0
        dc.l Island_Raster3,Island_PaletteSet0
        dc.l 0,0,0,0
        dc.w 0,256,6,0
        dc.l Island_Raster3,Island_PaletteSet0
        dc.l 0,0,0,0
