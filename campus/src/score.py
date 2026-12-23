"""Original cue 'After Class'. A small score for the 80 bpm campus tour.
Synthesis, stereo early reflections and tail are produced locally from scratch.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.signal import butter,sosfilt,oaconvolve
from scipy.io.wavfile import write
import subprocess, random, json, functools
root=Path(__file__).resolve().parents[1];build=root/'build'
params=json.loads((build/'camera.json').read_text())
walk='--walk' in sys.argv
name='walk-score' if walk else 'score'
dur=115.5 if walk else params['count']/params['fps']
sr=48000;n=round(sr*dur)
rng=np.random.default_rng(74579)
prng=random.Random(1930);U=prng.uniform
buf=np.zeros((2,n),dtype='f')
def at(beat):return .75*beat
def notes(s):return [int(v) for v in s.split()]
def freq(m):return 440*2**((m-69)/12)
def add(when,sound,level,pan=0):
 a=round(when*sr);end=min(n,a+len(sound));start=max(0,a)
 if end<=start:return
 sig=sound[start-a:end-a]
 buf[0,start:end]+=sig*(level*np.sqrt(1.-pan))
 buf[1,start:end]+=sig*(level*np.sqrt(1.+pan))
def noise(t,fc):return sosfilt(butter(2,fc,fs=sr,output='sos'),rng.standard_normal(len(t))).astype('f')
def sine(phase):return np.sin(np.remainder(phase,2*np.pi)).astype('f')
@functools.lru_cache(94)
def tine(m,style):
 f=freq(m)
 length=np.clip(4.63*(260/f)**.318,2.91,6.37)
 t=np.arange(int(sr*length))/sr
 sig=np.zeros_like(t,dtype='f')
 rate=1.085*(f/350)**.318
 inharm=.000082+.000051*max(0,m-54)/26
 # Small detunings model beating in a quiet, close pair of strings.
 for j,weight in enumerate([1,.42,.214,.096,.062,.028,.016,.014,.0057,.0027],1):
  if style==1:weight*=(1./j**.485)
  if style==2:weight*=1.11**(j-1)
  fr=f*j*np.sqrt(1+inharm*(j*j-1))
  if fr>13000:break
  phi=t*2*np.pi*fr+U(-.4,.49)
  tone=sine(phi+.09*np.exp(-t*4.6))
  if j<5:
   tone+=.53*sine(phi*(1.00086+.000073*j)+.16)
   tone+=.24*sine(phi*.99859-.12)
   tone*=.574
  env=(.61*np.exp(-rate*(.81+j*.225)*t)+.39*np.exp(-rate*(.51+.118*j)*t))
  sig+=weight*tone*env
 sig+=(.077 if style==0 else .047)*noise(t,2280)*np.exp(-t*83)
 sig*=np.minimum(t/.0037,1.)*(1-np.exp(-146*t))*np.clip((length-t)/.312,0,1)
 return sig
def key(beat,m,level=.6,style=0,pan=None,drift=0):
 if pan==None:pan=float(np.clip((m-61)/63,-.47,.44))+U(-.071,.071)
 amount=level*U(.929,1.029)*(.83 if m<=50 else .95 if m<72 else .933)
 add(at(beat)+drift+U(-.013,.013),tine(m,style),amount,pan)
def bow(beat,m,beats,level,pan):
 length=at(beats);t=np.arange(round(sr*length))/sr
 f=freq(m);s=np.zeros_like(t,dtype='f')
 for j in range(3):
  vib=np.sin(2*np.pi*t*U(3.9,5.2)+U(0,6.28))*.077+np.sin(2*np.pi*t*.31+U(0,6.28))*.46
  a=2*np.pi*f*t*(1+U(-.0026,.0026))+vib+U(0,6.28)
  s+=.33*(sine(a)+.268*sine(a*2+.7)+.084*sine(a*3+1.9)+.035*sine(4*a+.6))
 s*=np.minimum(np.maximum(0,t/(.98+U(0,.68))),1.)**1.3*np.clip((length-t)/1.47,0,1)**1.18
 add(at(beat),s,level,pan)
# Left-hand bass, open fifth and inner voices.
harmony={
 'D':[38,45,50,57,62,66,69], 'A':[33,45,52,57,61,64,69],
 'Ac':[37,45,52,57,61,64,71], 'B':[35,42,50,54,57,62,66],
 'G':[31,43,50,55,59,62,69], 'F':[42,49,54,57,61,64,69],
 'E':[40,47,52,55,59,62,66], 'Df':[42,45,50,57,62,66,69],
 'As':[33,45,52,55,59,62,64], 'Gm':[31,43,50,55,58,62,69],
 'Bm':[35,42,50,54,61,62,69], 'D9':[38,45,52,57,62,66,69],
}
sequence=('D Ac B G Df E As D9  G Ac F B E As D D9  G A Df B G E As  D Ac B G Df G E A  B G Df As G Gm D9').split()
# Each phrase is written in half-beats relative to its bar.
melody=[
 [(2,66),(4,69),(7,73)],[(0,76),(3,73),(5,69)],[(0,71),(2,69),(4,66),(6,62)],[(0,64),(2,67),(5,69)],
 [(0,66),(4,62),(6,64)],[(0,67),(3,66),(5,64),(7,62)],[(2,64),(4,69),(7,71)],[(0,69),(4,66)],
 [(1,62),(2,66),(4,71),(6,74)],[(0,73),(3,71),(4,69),(6,64)],[(0,66),(4,69),(6,73)],[(0,74),(3,73),(5,69)],
 [(0,71),(2,67),(4,64),(7,66)],[(0,69),(4,64),(6,61)],[(0,62),(3,64),(4,66),(6,69)],[(0,74),(5,69)],
 [(0,71),(3,74),(5,78)],[(0,76),(3,73),(5,69)],[(0,74),(2,69),(5,66)],[(0,71),(3,69),(4,66),(6,62)],
 [(0,67),(2,69),(4,71),(6,74)],[(0,76),(4,71),(6,67)],[(0,69),(3,73),(5,76),(7,81)],
 [(0,78),(2,76),(4,74),(6,69)],[(0,73),(2,74),(5,76),(7,73)],[(0,71),(3,74),(4,78),(6,81)],[(0,79),(2,78),(4,74),(6,71)],
 [(0,69),(2,73),(4,74),(7,78)],[(0,79),(3,78),(4,74),(5,71),(7,69)],[(0,67),(2,71),(4,74),(6,76)],[(0,73),(4,69),(6,73)],
 [(0,74),(3,69),(5,66)],[(0,67),(4,71),(7,74)],[(0,69),(2,66),(4,62)],[(0,64),(3,69),(5,73)],
 [(0,71),(4,69),(7,66)],[(0,67),(4,65),(6,64)],[(0,62),(2,66),(4,69),(6,74)]]
assert len(melody)==len(sequence)
music=[(j,s,v) for j,(s,v) in enumerate(zip(sequence,melody))]
if not walk:
 # A quieter answer for the four shots inside the school. Then a short
 # brass-coloured reprise under the emblem as dusk turns to evening.
 music[33:33]=[
  (32,'B',[(0,71),(3,74),(6,78)]),
  (33,'G',[(0,79),(3,76),(5,74)]),
  (34,'A',[(0,73),(3,69),(6,64)])]
 music[23:23]=[
  (15,'D9',[(0,78),(3,76),(4,74),(7,69)]),
  (16,'Df',[(1,69),(3,71),(5,66)]),
  (17,'G',[(0,67),(2,69),(4,71),(7,74)]),
  (18,'Ac',[(0,73),(3,69),(6,64)]),
  (19,'B',[(0,66),(1,69),(4,74),(6,76)]),
  (20,'G',[(0,79),(2,78),(5,74)]),
  (21,'E',[(0,76),(2,71),(3,67),(6,71)]),
  (22,'As',[(0,69),(2,73),(4,76),(6,81)])]
 # Nine 8-beat inserts. Reharmonise the interior and gate transitions.
 for i,v in [(35,[(31,'B',[(0,74),(4,71),(6,66)]),(32,'A',[(1,69),(4,73)]),(32,'G',[(0,71),(2,74),(6,79)]),(33,'Df',[(0,78),(3,74),(6,69)]),(33,'E',[(0,71),(3,67),(6,64)]),(34,'As',[(0,69),(4,73)])]),
             (30,[(21,'E',[(0,71),(3,67),(6,64)]),(22,'As',[(0,69),(2,73),(4,76)])]),
             (23,[(15,'G',[(0,71),(4,74),(7,76)]),(16,'A',[(0,73),(3,69),(6,64)]),(17,'B',[(1,66),(3,71),(6,74)]),(18,'Ac',[(0,73),(4,76)])]),
             (16,[(13,'E',[(1,76),(4,71),(6,67)]),(14,'As',[(0,69),(3,73),(6,76)])]),
             (10,[(8,'G',[(0,74),(4,71)]),(9,'A',[(0,73),(3,69),(6,64)])]),
             (4,[(2,'B',[(0,66),(3,69),(6,71)]),(3,'G',[(0,67),(4,62),(7,64)])])]:
  music[i:i]=v
assert len(music)*3==dur-1.5
for ix,(bar,label,row) in enumerate(music):
 voice=harmony[label];beat=ix*4
 run=23<=bar<=30
 tone=.86 if bar<4 else .96 if bar<16 else 1.06 if bar<23 else 1.16 if run else .927 if bar<35 else .815
 if bar==37:tone=.78
 if not walk and 23<=ix<=30:tone=.82+.037*(ix-23)
 for j,(half,m) in enumerate(row):
  level=(.584 if j==0 else .492 if half%2==0 else .372)
  key(beat+half*.5,m,tone*level,2 if run else 0)
  if run and j==0:key(beat,m-12,.247,1)
 key(beat,voice[0],.595*tone,1,drift=.016)
 # Alternating voicings and changing rhythmic density
 part=[(.5,2),(1,3),(1.5,4),(2,1),(2.5,2),(3,3),(3.5,5)] if 15<=bar<=32 else [(.5,2),(1.5,3),(2,1),(2.55,4),(3,2)] if bar%2==0 else [(.62,1),(1,2),(2,3),(3,4)]
 if bar==0:part=[(.24,1),(.52,3),(1.05,4),(2.62,3)]
 if bar==37:part=[(.12,1),(.24,2),(.36,3),(.48,4)]
 for off,j in part:
  if bar<5 and j==1 and off>2:continue
  key(beat+off,voice[j],(.253 if off%1==0 else .198)*tone,1)
 if bar!=37 and bar%4==3:
  key(beat+3.407,voice[6]+12,.103,1,pan=.43)
 if bar>=1:
  dur1=6.1 if bar<37 else 5.9
  for k,j in enumerate([1,3,4]):
   bow(beat-.68+U(-.12,.12),voice[j],dur1,(.181 if k==0 else .13)*tone*(.56 if bar<7 else 1.),[-.3,.26,-.14][k])
 if run:
  # Felt beat and a light brush give a pulse to the track sequence.
  for h in range(4):
   t=np.arange(int(sr*.341))/sr
   s=sine(t*2*np.pi*(61+26*np.exp(-33*t)))*np.exp(-14*t)*np.minimum(t/.004,1)
   add(at(beat+h),s,.145 if h%2==0 else .084,.011)
   s=sosfilt(butter(2,[5100,11600],btype='bandpass',fs=sr,output='sos'),rng.standard_normal(len(t)))
   add(at(beat+h+.5)+.018,s*np.exp(-44*t)*np.minimum(t/.008,1),.041,.27 if h%2==0 else -.21)
# Short room cues plus a soft stereo late tail.
for side in range(2):
 t=np.arange(round(3.763*sr))/sr
 ir=noise(t,6176)*np.exp(-2.68*t)*np.minimum(t/.071,1.)
 ir[:int(sr*.029)]=0
 ir*=.329/np.sqrt((ir**2).sum())
 for j,delay in enumerate([.037,.059,.084,.137,.289,.412]):
  ir[int(sr*(delay+U(-.006,.006)))]+=.119*(.78**j)
 wet=oaconvolve(buf[side]*.75+buf[1-side]*.25,ir)[:n]
 buf[side]+=wet
 buf[side]=sosfilt(butter(2,44,fs=sr,btype='high',output='sos'),buf[side])
time=np.arange(n)/sr
buf*=np.minimum(1.,time/.054)*np.clip((dur-time)/3.54,0.,1.)**1.37
buf=np.tanh(buf*.61)
buf*=.573/np.max(np.abs(buf))
print('Score',dur,'seconds. Peak %.2f dB; RMS %.2f dB'%(20*np.log10(abs(buf).max()),20*np.log10(np.mean(buf**2)**.5)))
write(build/(name+'.wav'),sr,np.int16(buf.T*32767))
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(build/(name+'.wav')),'-c:a','libmp3lame','-b:a','192k','-metadata','title=放学以后','-metadata','album=苍梧路58号',str(root/'assets'/(name+'.mp3'))],check=True)
