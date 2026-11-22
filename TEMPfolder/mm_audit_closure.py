from pathlib import Path
p=Path('tools/audit_mm_oscillator_dependencies.py');s=p.read_text();needle=" reasons=[]\n if counts!=EXPECTED_REFS:";insert=''' # Reverse source dependency closure also catches a future knownMM handler
 # calling/spawning an existing oscillator consumer through another helper.
 # Whole-file propagation deliberately overapproximates reachability. Generic
 # Obj_Index dispatch is handled by the explicit placement/debug binding set.
 texts={path:text(path)for path in files};labels={};edges={}
 for path,code in texts.items():
  labels[path]=set(re.findall(r'^([A-Za-z_]\\w*):',code,re.M));targets=set()
  for line in code.splitlines():
   op=line.split(';',1)[0].strip()
   if re.search(r'\\b(?:jsr|jmp|bsr|bra|b[a-z]{2}|dc\\.[wl]|equ)\\b',op,re.I)or re.search(r'\\bmove\\.l\\s+#',op,re.I):targets.update(re.findall(r'[A-Za-z_]\\w*',op))
  edges[path]=targets
 consumers={'_incObj/15 Swinging Platforms (part 1).asm','_incObj/15 Swinging Platforms (part 2).asm','_incObj/18 Platforms.asm'}
 while True:
  names=set().union(*(labels.get(path,set())for path in consumers));more={path for path in files if path!='_inc/Object pointers.asm'and edges[path]&names}-consumers
  if not more:break
  consumers.update(more)
 consumer_names=set().union(*(labels.get(path,set())for path in consumers))
 reasons=[]
 if counts!=EXPECTED_REFS:''';assert needle in s;s=s.replace(needle,insert)
s=s.replace("elif bindings.get(i)!=SAFE[i]:reasons.append(f'Object${i:02X} handler binding changed')","elif bindings.get(i)!=SAFE[i]:reasons.append(f'Object${i:02X} handler binding changed')\n  elif bindings.get(i)in consumer_names:reasons.append(f'Object${i:02X} reaches an oscillator consumer family')")
s=s.replace("known_readers=['SwingingPlatform($15)','BasicPlatform($18)'],","known_readers=['SwingingPlatform($15)','BasicPlatform($18)'],conservative_consumer_file_closure=sorted(consumers),")
p.write_text(s)
p=Path('tools/build_mm_stage_config.py');s=p.read_text();s=s.replace('def main():\n','def main():\n    from audit_mm_oscillator_dependencies import emit as emit_oscillator_policy\n    emit_oscillator_policy(ROOT)\n',1);p.write_text(s)
