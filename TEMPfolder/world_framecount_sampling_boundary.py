from pathlib import Path
p=Path('tools/test_world_objects.py');s=p.read_text().replace(' # updates; phase7 above independently pins the initial180.\n assert 178<=slow_start[1]<=180 and((slow_end-slow_start[0])&65535)==slow_start[1],(slow_start,slow_end)',''' # updates. FE04 increments before ExecuteObjects, so a mid-frame sample
 # can precede/follow this specific object by one count. The separate actual
 # 68000 call oracle proves precisely180, without this sampling uncertainty.
 assert 178<=slow_start[1]<=180 and abs(((slow_end-slow_start[0])&65535)-slow_start[1])<=1,(slow_start,slow_end)''');s=s.replace('slowdown_native_ticks=180','source_slowdown_ticks=180,exact_duration_native_oracle=f\'test-world-native-contracts-{region}.json\',observed_slowdown_start_remaining=slow_start[1],observed_slowdown_framecount_difference=(slow_end-slow_start[0])&65535');p.write_text(s)
