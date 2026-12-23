"""Build the complete campus. Run from the package root with python src/run.py."""
from geometry import *
from surfaces import palette
import pack,sys
def run():
 t=time.time();palette()
 for name in ['north','school','special','sports','garden','streets','flora','walk','living','skyline']:
  if len(sys.argv)>1 and name not in sys.argv[1:]:continue
  if not (root/'src'/(name+'.py')).exists():continue
  prng.seed(1930+sum(ord(x) for x in name))
  __import__(name).make()
  print(name,len(parts),len(nodes),round(time.time()-t,1),flush=True)
 if os.environ.get('AO'):
  import lighting;lighting.bake(int(os.environ['AO']))
 pack.save()
if __name__=='__main__':run()
