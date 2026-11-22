exec((__import__('pathlib').Path.cwd()/'TEMPfolder/integrate_cttz.py').read_text().split("edit('Constants.asm'")[0])
edit('_inc/Techno Tower.asm',[('TTZ_DrawBackground:\n','TTZ_DrawBackground:\n        cmpi.b #id_CTZ,(v_zone).w\n        beq.w BBZ_DrawBackground\n')])
