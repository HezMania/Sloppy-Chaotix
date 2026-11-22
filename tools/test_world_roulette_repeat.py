"""Visual regression: repeated highlights trigger pops; unlit icons remain still."""
import os,sys,traceback
from test_world_highlight_pop import main
if __name__=='__main__':
 try:main(int(sys.argv[1])if len(sys.argv)>1 else 2);sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
