exec((__import__('pathlib').Path.cwd()/'TEMPfolder/integrate_cttz.py').read_text().split("edit('Constants.asm'")[0])
edit('sonic.asm',[('@aaBlockSizesReady:\n        move.l (a3,d0.w),d0\n        bra.s @rawblocks','@aaBlockSizesReady:\n        jsr (KosDec).l\n        bra.w @chunks')])
