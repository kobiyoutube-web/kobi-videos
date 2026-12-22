# Builds voice + original highlife-style music + sound effects, and a timeline
import numpy as np, soundfile as sf, json, sys
from scipy.signal import resample_poly, butter, sosfilt
from kokoro_onnx import Kokoro
SR=48000; out=sys.argv[1]; ep=json.load(open(f'{out}/episode.json'))
k=Kokoro('/home/claude/voice/kokoro.onnx','/home/claude/voice/voices.bin')
def say(t):
    a,sr=k.create(t.replace('Kobi','Koby'),voice='af_heart',speed=0.73,lang='en-us')
    a=np.trim_zeros(np.where(abs(a)<0.004,0,a))
    a=resample_poly(a,SR*100,sr*117)       # brighter, younger voice
    return a/np.abs(a).max()*0.8
T=0.35; tl={'lines':[],'food':[]}; voice=[]
def put(t):
    global T
    a=say(t); voice.append((T,a)); tl['lines'].append([T,T+len(a)/SR,t]); T+=len(a)/SR
for s in ep['intro']: put(s); T+=.25
for f in ep['foods']:
    f=dict(f); T+=.25; f['enter']=T; T+=.35; put(f['ask']); f['think']=T; T+=f.get('wait',2.0)
    f['eat']=T; f['gulp']=T+.6; f['turn']=T+1.0; T+=1.3; put(f['say']); f['end']=T; T+=.75; tl['food'].append(f)
T+=.1; tl['outro']=T
for s in ep['outro']: put(s); T+=.3
T+=.9; tl['dur']=round(T*30)/30
N=int(tl['dur']*SR); V=np.zeros(N)
for t,a in voice: i=int(t*SR); V[i:i+len(a)]+=a[:N-i]
# --- music
rng=np.random.default_rng(3); M=np.zeros((N+SR*3,2))
def pluck(f,d=.9,br=.5):
    n=int(SR*d); t=np.arange(n)/SR; y=0
    for h,a in enumerate([1,.55,.28,.14,.07],1): y=y+a*np.sin(2*np.pi*f*h*t*(1+.0004*h*h))*np.exp(-t*(4+3.2*h*br))
    return y*np.minimum(1,t/.003)
def marimba(f):
    t=np.arange(int(SR*.6))/SR; return (np.sin(2*np.pi*f*t)*np.exp(-t*8)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26))*np.minimum(1,t/.002)
def bass(f):
    t=np.arange(int(SR*.45))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t/.006)
sos=butter(2,6000,'high',fs=SR,output='sos')
def shaker(d=.06): n=int(SR*d); return sosfilt(sos,rng.normal(size=n))*np.exp(-np.arange(n)/SR*60)
def add(t,y,g,p=0):
    i=int(t*SR)
    if i+len(y)>len(M): return
    M[i:i+len(y),0]+=y*g*(1-p*.5); M[i:i+len(y),1]+=y*g*(1+p*.5)
m=lambda n:440*2**((n-69)/12)
b=60/112; prog=[(60,64,67),(65,69,72),(67,71,74),(60,64,67)]; bar=0;t=0
mel=[[79,None,76,79,None,81,79,None],[81,None,77,None,81,84,None,81],[83,None,79,83,None,86,83,None],[84,None,79,None,76,None,72,None]]
while t<tl['dur']:
    c=prog[bar%4]
    for s in range(8):
        tt=t+s*b/2
        if s in(1,3,4,6,7): add(tt,pluck(m(c[(s*2)%3]+12)),.10,-.6)
        if s in(0,3,6): add(tt+.004,pluck(m(c[s%3]),br=.8),.10,.5)
        add(tt,shaker(),.05 if s%2 else .025,.3)
        n=mel[bar%4][s]
        if n and (bar//4)%2==1 or (n and bar<1): add(tt,marimba(m(n)),.09,.2)
    for s,o in((0,0),(1.5,7),(2,0),(3,7)): add(t+s*b,bass(m(c[0]-24+o)),.20)
    t+=4*b; bar+=1
M=M[:N]
# --- effects
F=np.zeros(N)
def fx(t,y,g): 
    i=int(t*SR); y=y[:max(0,N-i)]; F[i:i+len(y)]+=y*g
def sweep(f0,f1,d,dec=3): 
    n=int(SR*d);u=np.linspace(0,1,n);f=f0*(f1/f0)**u; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-dec*u)*np.minimum(1,np.arange(n)/200)*np.minimum(1,(1-u)*20)
for f in tl['food']:
    fx(f['enter'],sweep(300,900,.18),.25)
    for i in range(3): fx(f['think']+.25+i*.5,marimba(m(76+i*3)),.22)
    fx(f['eat'],sweep(500,1700,.2,1),.2); fx(f['eat']+.24,sweep(1500,400,.2,1),.2)
    fx(f['gulp'],sweep(420,150,.2,2),.45)
    for i,n in enumerate((84,88,91,96)): fx(f['turn']+i*.07,marimba(m(n)),.25)
fx(.05,sweep(250,1000,.25),.25)
env=np.convolve(abs(V),np.ones(4800)/4800,'same'); duck=1-.5*np.clip(env/.08,0,1)
duck=np.convolve(duck,np.ones(9600)/9600,'same')
fade=np.minimum(1,(N-np.arange(N))/(SR*1.0))
mix=(V[:,None]*.95+M*duck[:,None]*.75+F[:,None]*.6)*fade[:,None]
sf.write(f'{out}/mix_raw.wav',mix/max(1,np.abs(mix).max()/.95),SR)
fr=int(round(tl['dur']*30)); e=[float(np.sqrt(np.mean(V[int(i*SR/30):int((i+1)*SR/30)]**2)) ) for i in range(fr)]
mx=np.percentile([x for x in e if x>.01],90); tl['mouth']=[min(1,x/mx) if x>.012 else 0 for x in e]
json.dump(tl,open(f'{out}/timeline.json','w')); print(tl['dur'],[(round(a,1),round(z,1),s) for a,z,s in tl['lines']])
