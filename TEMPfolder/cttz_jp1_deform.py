exec((__import__('pathlib').Path.cwd()/'TEMPfolder/integrate_cttz.py').read_text().split("edit('Constants.asm'")[0])
edit('_inc/DeformLayers (JP1).asm',[('        dc.w MM_DeformEntry-Deform_Index','        dc.w MM_DeformEntry-Deform_Index\n        dc.w CTTZ_DeformEntry-Deform_Index'),('MM_DeformEntry:\n','CTTZ_DeformEntry:\n        jmp (CTTZ_Deform).l\nMM_DeformEntry:\n')])
