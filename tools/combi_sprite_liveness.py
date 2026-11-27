"""Post-delivery rendering correctness only; not an NTSC timing fixture."""
from test_ring_loss import RenderState

def check(c):
 state=RenderState(c);before,_=state.sample();native=c.word(0xfe04)
 start=c.word(0xd010);c.buttons={7}
 for _ in range(30):c.run(1)
 c.buttons.clear();after,models=state.sample()
 result=dict(rendered_frames=(after-before)&0xffffffff,native_updates=(c.word(0xfe04)-native)&65535,
             player_x_before=start,player_x_after=c.word(0xd010),draw_records=len(models),performance_not_measured=True)
 assert result['rendered_frames']>0,('Sprite layer stopped after delivery',result)
 assert result['native_updates']>0 and result['player_x_after']!=start,('Delivered party did not resume movement',result)
 assert models,('Rendered sprite list is empty after delivery',result)
 return result
