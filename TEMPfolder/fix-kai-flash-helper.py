from pathlib import Path
p=Path('tools/import_chaotix_bosses.py');s=p.read_text().replace("('loc_8ABE28','sub_8ABEB6')","('loc_8ABE28','sub_8ABF06'),('Obj3_0020','Obj3_0024')").replace("'sub_8BE048':'CB_KaiFlash','sub_8ABEB6':'CB_KaiScore',","'sub_8BE048':'CB_KaiFlash',");p.write_text(s)
p=Path('_inc/Chaotix Kai.asm');s=p.read_text();a=s.index('CB_KaiScore:');b=s.index('CB_KaiFlash:',a);s=s[:a]+s[b:];s=s.replace('CB_KaiField:\n','CB_KaiFlashActor:\n jmp CB_Obj3_0020\nCB_KaiField:\n');p.write_text(s)
p=Path('tools/test_chaotix_kai_containment.py');s=p.read_text().replace("source.index('CB_KaiScore:')","source.index('CB_KaiFlash:')");p.write_text(s)
p=Path('32x/ChaotixBossControllers.md');s=p.read_text().replace('Source score effects reuse\nnative score logic. Its original square-corner, plane and camera calculations','Its original square-corner, plane and camera calculations');p.write_text(s)
