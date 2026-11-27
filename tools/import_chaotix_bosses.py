"""Import original zone/endgame boss controllers; engine adapters are separate.

Records keep Chaotix offsets inside +8 of native 74-byte slots. The importer
retains state tables and symbolic ROM-relative animation tables, so pointers
are relocated by the native assembler rather than copying absolute addresses.
"""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REF=ROOT.parent/'chaotix-master'
BLOCKS=(('off_8B27E6','off_8B3E2C'),('off_8B3E2C','Obj2_0110'),
        ('off_8B4B98','off_8B639C'),('off_8B639C','off_8B88F4'),
        ('off_8BA896','Obj2_0114'),
        ('CalcAngle','LoadSoundDriver'),('sub_9D1F6C','unk_9D2078'),
        ('unk_9D2078','off_9D4038'),('sub_8BA7DE','sub_8BA800'),
        ('sub_89B6A6','sub_89B7BA'),('sub_8B4AB8','sub_8B4B36'),
        ('ConvMarsColorToMd','ConvMdColorToMars'),('unk_9BE8E8','unk_9BEA68'),
        ('sub_8F42CA','sub_8F4334'),('sub_8F4F0A','sub_8F4F22'),
        ('sub_8F5458','sub_8F5492'))
KAI_BLOCKS=(('loc_8937F4','Obj2_00BC'),('Obj2_0080','unk_892C66'),('loc_8AB852','loc_8ABA76'),('loc_8ABB6C','word_8ABB9A'),('loc_8ABE28','sub_8ABF06'),('Obj3_0020','Obj3_0024'),('unk_892F52','Obj2_0010'))
ALIASES={
 'AllocateObject':'CB_Allocate','DeleteObject':'CB_Delete',
 'GetFreeObjectsLeft':'CB_FreeCount','MoveObject':'CB_Move',
 'CalcSine':'CB_Sine','CalcAngle':'CB_CalcAngle','CalcSqrt':'CB_CalcSqrt',
 'PlaySound':'CB_Sound','PlayMusic':'CB_PlayMusic','FadeMarsToBlack':'CB_FadeToBlack','GameLoop':'CB_ResumeGame','LoadMarsPalette':'CB_LoadPalette',
 'QueueMarsColor':'CB_QueueColor','ConvMarsColorToMd':'CB_ConvertColor',
 'sub_882EF8':'CB_LoadResources','sub_8817FA':'CB_AllocateGeometry',
 'sub_88FBB2':'CB_Hurt','sub_88FB00':'CB_ShiftPlayer',
 'sub_88FB26':'CB_AddPlayerVelocity','sub_88FFA2':'CB_HoldPlayer',
 'sub_88F980':'CB_SolidPlayer','sub_891058':'CB_Finish',
 'sub_8905FA':'RandomNumber','sub_8B4AB8':'CB_OverlapBounce',
 'sub_89B6A6':'CB_ResolveOverlap','sub_88FFEA':'CB_PlacePlayer',
 'sub_8B4B36':'CB_QueuePalette','sub_8B4B5E':'CB_PlacePlayerFeet',
 'sub_8B4B6C':'CB_ClearEntranceObjects','sub_8B188A':'CB_Delete',
 'sub_89B844':'CB_PointOnScreen','CheckObjOnScreen':'CB_OnScreen',
 'DespawnObject':'CB_Despawn','CheckObjCollision':'CB_CheckCollision',
 'sub_8A304E':'CB_ContactDirection','sub_8A3160':'CB_SpawnArenaProjectile',
 'sub_8F51E0':'CB_TerrainProbe','NewPLC':'CB_RestoreArenaArt',
 'Exception':'CB_ControllerFault',
 'sub_882EE0':'CB_SourceCommand7','sub_8F42CA':'CB_MDFade',
 'sub_8F4F0A':'CB_VRAMAddress','sub_8F5458':'CB_SourceChunkQuery',
 'byte_FFDC60':'CB_MDFadeState','byte_FFDC61':'(CB_MDFadeState+1)',
 'byte_FFDC62':'(CB_MDFadeState+2)','dword_FFFDC6':'CB_RasterCallback',
 'word_FFC71E':'CB_VScrollRAM','word_FFC1F8':'(CB_CameraProxy+$1A)',
 'word_FFC22E':'(CB_BGCameraProxy+$10)','byte_FFE1AA':'CB_EndingFlags',
 'stage_chunks_a':'(CB_CameraProxy+$24)','stage_blocks_a':'(CB_CameraProxy+$28)',
 'VDP_CTRL':'vdp_control_port','VDP_DATA':'vdp_data_port',
 'MARS_PALETTE':'CB_PaletteRAM',
 'p1_object':'CB_PlayerPointer','p2_object':'CB_PartnerPointer',
 'cam_x_target':'v_screenposx','cam_y_target':'v_screenposy',
 'camera_x':'CB_CameraProxy','camera_y':'(CB_CameraProxy+$10)',
 'left_bound':'(CB_CameraProxy+$A)','right_bound':'(CB_CameraProxy+8)',
 'top_bound':'(CB_CameraProxy+$E)','bottom_bound':'(CB_CameraProxy+$C)',
 'time_of_day':'v_mm_time','byte_FFE004':'v_framecount',
 'byte_FFE005':'v_framebyte','byte_FFC21D':'CB_SceneFlags','byte_FFC21A':'CB_IntroBridgeCounter',
 'rubberband_flags':'CB_LinkFlags','obj_pool_head_3':'CB_PoolHead','stage_art_bg':'CB_SourceBGArt',
 'md_palette':'v_pal_dry','score':'v_score',
 'word_FFDFEC':'v_screenposx','word_FFDFEE':'v_screenposy',
 'word_FFC1E0':'(CB_CameraProxy+2)','word_FFC1F0':'(CB_CameraProxy+$12)',
 'word_FFE200':'CB_KaiShapePointer','word_FFE202':'CB_KaiFieldPointer',
 'sub_8BE048':'CB_KaiFlash',
 'word_FFFCC0':'CB_KaiCorners','word_FFFCC4':'(CB_KaiCorners+4)',
 'word_FFFCC8':'(CB_KaiCorners+8)','byte_FFFCCC':'CB_KaiAngle',
 'byte_FFFCCD':'(CB_KaiAngle+1)','word_FFFD2E':'CB_KaiPlanes',
 'byte_FFFD30':'(CB_KaiPlanes+2)','word_FFFD32':'(CB_KaiPlanes+4)',
 'word_FFFD34':'(CB_KaiPlanes+6)'}

def main():
 source=(REF/'src/main.asm').read_text()
 bodies=[source[source.index('\n'+a+':')+1:source.index('\n'+b+':')] for a,b in (*BLOCKS,*KAI_BLOCKS)]
 # Two original RGB555 palette tables referenced by the imported controllers.
 for name in ('unk_892CF6','unk_892ED4'):
  a=source.index('\n'+name+':')+1
  m=re.search(r'^\w+:',source[a+len(name)+1:],re.M)
  bodies.append(source[a:a+len(name)+1+m.start()])
 text='\n'.join(bodies)
 fields={'x_speed':0x18,'y_speed':0x1c,'sprite_flags':5,'x':8,'y':12,'width':0x22,'height':0x23}
 for name,offset in fields.items():text=re.sub(r'\bobj\.'+name+r'\b',f'${offset:X}',text)
 text=re.sub(r'\bobj\.var_([0-9A-Fa-f]+)\b',lambda m:'$'+m[1],text)
 labels=set(re.findall(r'^(\w+):',text,re.M))
 aliases=dict(ALIASES)
 aliases.update({name:'CB_'+name for name in labels if name not in aliases})
 for name in set(re.findall(r'\b(?:word|byte|dword|unk)_[A-F0-9]+\b',text)):
  if name in aliases:continue
  address=int(name.split('_')[1],16)
  if 0xFFFBC0<=address<0xFFFC40:aliases[name]=f'(CB_Work+${address-0xFFFBC0:X})'
 sounds={name:int(value,16) for name,value in re.findall(r'^((?:SFX|MUSIC)_\w+)\s+equ\s+\$([0-9A-Fa-f]+)',(REF/'src/sound/sound_ids.inc').read_text(),re.M)}
 for name,value in sounds.items():aliases[name]=f'${value:X}'
 for old,new in sorted(aliases.items(),key=lambda x:-len(x[0])):text=re.sub(r'\b'+old+r'\b',lambda m:new,text)
 # Selector's repeated retail intro placement clears velocity and grounds
 # both proxies every tick. Native players remain controllable during this
 # presentation; initial feet placement is already owned by CB_SelectorInit.
 # Preserve the intro timers/animation without cancelling native jumps.
 intro='CB_loc_8BACC2:\n\tmovea.w\tCB_PlayerPointer,a0'
 assert text.count(intro)==1
 text=text.replace(intro,'CB_loc_8BACC2:\n\trts ; Native physics owns players after initial feet staging.\nCB_SelectorRetailIntroPlacement:\n\tmovea.w\tCB_PlayerPointer,a0',1)
 # Chaotix always had a partner; the standalone engine also supports solo.
 # An empty original claw cycle must release the root's capture handshake.
 text=text.replace('CB_sub_8B36F8:\n\tbtst\t#0,CB_LinkFlags\n\tbne.s\tCB_loc_8B3702\n\trts',
                   'CB_sub_8B36F8:\n\tbtst #0,CB_LinkFlags\n\tbne.s CB_loc_8B3702\n\tjmp CB_BBZ_EmptyGrab')
 # SSZ init4 retains its full original setup/first generic draw, then installs
 # the guarded steady panel callback. Keep the original vertex oracle resident.
 a=text.index('CB_sub_8B40C4:');b=text.index('CB_loc_8B4106:',a)
 block=text[a:b].rstrip('\n')+'\n'
 assert block.endswith('\taddq.b\t#2,$25(a6)\n')
 text=text[:a]+block+'\tmove.l #CB_SSZPanelActor,-8(a6)\n'+text[b:]
 text=text.replace('CB_loc_8B4106:\n','CB_loc_8B4106:\n\trts\nCB_SSZPanelVerticesOriginal:\n',1)
 # Original BBZ flash dispatch was emitted as raw signed offset bytes.
 # Expanded native calls shift both targets; retain the two original targets.
 flash='\tlea\tCB_unk_9D21DC,a0'
 assert text.count(flash)==1
 text=text.replace(flash,'CB_loc_8B295E:\n'+flash)
 a=text.index('CB_unk_8B2AA4:');b=text.index('CB_off_8B2AA8:',a)
 text=text[:a]+'CB_unk_8B2AA4:\n\tdc.w CB_loc_8B2954-*\n\tdc.w CB_loc_8B295E-*\n'+text[b:]
 # Embedded source RAM address words also require relocation, not just symbols.
 a=text.index('CB_unk_8BAF5A:');b=text.index('CB_off_8BAF64:',a)
 text=text[:a]+'CB_unk_8BAF5A:\n\tdc.w CB_Work+4,CB_Work+6,CB_Work+8,CB_Work+$A,CB_Work+$C\n'+text[b:]
 text=re.sub(r'addi\.l\s+#(?:\$2710|10000),v_score','move.w #1000,d0\n\tjsr AddPoints',text)
 text=re.sub(r'addi\.l\s+#(?:\$64|100),v_score','moveq #10,d0\n\tjsr AddPoints',text)
 # Scenery removal edits original-ID chunk RAM and the engine's compact
 # collision copy together. A source-ROM-only or graphics-only write leaves
 # invisible floors behind after the selector panels break.
 text=text.replace('move.w\td7,(a0,d1.w)','jsr CB_WriteSourceBlock')
 # Source stage changes reset SP and jump into its top-level dispatcher.
 # Engine encounters request a normal deferred transition instead.
 a=text.index('CB_loc_8BBA08:')
 b=text.index('CB_loc_8BBA28:',a)
 text=text[:a]+'CB_loc_8BBA08:\n\tjmp CB_RequestFinalStage\n'+text[b:]
 a=text.index('CB_loc_89446C:');b=text.index('CB_loc_894488:',a)
 text=text[:a]+'CB_loc_89446C:\n\tsubq.w #1,$28(a6)\n\tbne.s CB_loc_894488\n\tjmp CB_Finish\n'+text[b:]
 # Widen only branches to external adapters. Internal two-byte branch tables
 # (notably the animation command dispatch) must retain their source stride.
 for name in ALIASES.values():
  if name.startswith('CB_'):
   text=re.sub(r'\bbsr(?:\.[swl])?\s+'+re.escape(name)+r'\b','jsr '+name,text)
   text=re.sub(r'\bbra(?:\.[swl])?\s+'+re.escape(name)+r'\b','jmp '+name,text)
 text=text.replace('beq.s\tCB_loc_8B2A60','beq.w CB_loc_8B2A60')
 # Enabled32X source scenery tables are physical cartridge asset pointers.
 # Resolve at each read boundary: nested chunk/remap queries may change banks.
 for source,mapper in [('movea.l\t(CB_CameraProxy+$28),a0','Mars_MapA0'),
                       ('lea\t(a4,d1.w),a3','Mars_MapA3'),
                       ('movea.l\t$20(a1),a0','Mars_MapA0')]:
  assert text.count(source)==1,(source,text.count(source))
  text=text.replace(source,source+'\n if Hybrid32X\n jsr ('+mapper+').l\n endc',1)
 # Retain the retail entry as a CPU oracle; exact skip helper exports the public name.
 text=text.replace('CB_CalcSqrt:', 'CB_CalcSqrtOriginal:')
 lines=['; Generated original Chaotix zone boss state machines and animation tables.',
        '; Regenerate with tools/import_chaotix_bosses.py. Runtime adapters: Chaotix Bosses.asm.']
 lines += [line for line in text.splitlines() if line.strip() and not line.lstrip().startswith(';')]
 start=lines.index('CB_loc_8937F4:')
 end=lines.index('CB_unk_892CF6:',start)
 (ROOT/'_inc/Chaotix Kai Source.asm').write_text('\n'.join(lines[start:end])+'\n')
 lines=lines[:start]+lines[end:]
 (ROOT/'_inc/Chaotix Boss Source.asm').write_text('\n'.join(lines)+'\n')
 report=dict(source_blocks=[dict(start=a,end_exclusive=b)for a,b in BLOCKS],kai_source_blocks=[dict(start=a,end_exclusive=b)for a,b in KAI_BLOCKS],kai_entry='Standalone original main fight after the retail introduction',source_labels=len(labels),generated_lines=len(lines),ram_base='CB_Work',runtime_adapters='CB_*',scope='Four zone bosses and endgame controller; no renderer or gameplay success claimed by import.')
 (ROOT/'exports/Chaotix Bosses/controller-import.json').write_text(json.dumps(report,indent=2)+'\n')
 print('Imported original zone controllers:',len(labels),'labels,',len(lines),'lines')
if __name__=='__main__':main()
