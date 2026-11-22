from pathlib import Path
import sys,json,collections
sys.path.insert(0,'tools');from build_32x_ssz import encode_stream
r=Path.cwd();d=json.loads((r/'exports/Chaotix Techno Tower/sprites.json').read_text());rows=[]
for b,frames in d['banks'].items():
 for i,f in enumerate(frames):
  pix=bytes.fromhex(f['pixels']);rows.append({'bank':int(b),'frame':i,'x':f['x'],'y':f['y'],'width':f['width'],'height':f['height'],'decoded':len(pix),'compressed':len(encode_stream(pix))if pix else 0})
print('Allsourcecompressed',sum(x['compressed']for x in rows));print('Arch',next(x for x in rows if x['bank']==40 and x['frame']==45));print('Largest',sorted(rows,key=lambda x:x['decoded'],reverse=True)[:5]);(r/'exports/Chaotix Techno Tower/render-inventory.json').write_text(json.dumps(dict(source_attraction=3,source_table_offset='0xA8',engine_zone=6,original_banks=[17,40,45],source_frame_count=len(rows),all_source_decoded_bytes=sum(x['decoded']for x in rows),all_source_compressed_bytes=sum(x['compressed']for x in rows),frames=rows),indent=2)+'\n')
