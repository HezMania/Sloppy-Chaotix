from pathlib import Path
p=Path('tools/import_chaotix_bosses.py');s=p.read_text()
a=s.index('KAI_BLOCKS=');b=s.index('\nALIASES=',a)
s=s[:a]+"KAI_BLOCKS=(('loc_8937F4','Obj2_00BC'),('Obj2_0080','unk_892C66'),('loc_8AB852','loc_8ABA76'),('loc_8ABB6C','word_8ABB9A'),('loc_8ABE28','sub_8ABF06'),('unk_892F52','Obj2_0010'))"+s[b:]
s=s.replace("start=lines.index('CB_Obj2_0010:')","start=lines.index('CB_loc_8937F4:')")
s=s.replace(" 'md_palette':'v_pal_dry','score':'v_score'}"," 'md_palette':'v_pal_dry','score':'v_score',\n 'word_FFDFEC':'v_screenposx','word_FFDFEE':'v_screenposy',\n 'word_FFC1E0':'(CB_CameraProxy+2)','word_FFC1F0':'(CB_CameraProxy+$12)',\n 'word_FFE200':'CB_KaiShapePointer','word_FFE202':'CB_KaiFieldPointer',\n 'sub_8BE048':'CB_KaiFlash','sub_8ABEB6':'CB_KaiScore',\n 'word_FFFCC0':'CB_KaiCorners','word_FFFCC4':'(CB_KaiCorners+4)',\n 'word_FFFCC8':'(CB_KaiCorners+8)','byte_FFFCCC':'CB_KaiAngle',\n 'byte_FFFCCD':'(CB_KaiAngle+1)','word_FFFD2E':'CB_KaiPlanes',\n 'byte_FFFD30':'(CB_KaiPlanes+2)','word_FFFD32':'(CB_KaiPlanes+4)',\n 'word_FFFD34':'(CB_KaiPlanes+6)'}")
# Source score visual helper is replaced by the existing native score behavior.
s=s.replace("('loc_8ABE28','sub_8ABF06')","('loc_8ABE28','sub_8ABEB6')")
s=s.replace("text=text[:a]+'CB_loc_8BBA08:\\n\\tjmp CB_RequestFinalStage\\n'+text[b:]","text=text[:a]+'CB_loc_8BBA08:\\n\\tjmp CB_RequestFinalStage\\n'+text[b:]\n a=text.index('CB_loc_89446C:');b=text.index('CB_loc_894488:',a)\n text=text[:a]+'CB_loc_89446C:\\n\\tsubq.w #1,$28(a6)\\n\\tbne.s CB_loc_894488\\n\\tjmp CB_Finish\\n'+text[b:]")
p.write_text(s)
