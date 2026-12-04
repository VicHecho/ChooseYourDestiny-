import numpy as np, wave
from scipy.signal import butter, lfilter, sosfilt
SR=44100; BPM=70; BEAT=60/BPM; BAR=4*BEAT; S16=BEAT/4
BARS=34; N=int(BARS*BAR*SR)+SR*3
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(7)
JUP=147.85   # Saturn (Cousto), D3
def hz(semi): return JUP*2**(semi/12)          # semitones from Jupiter F#3
GS=0   # D: Capricorn key; sign note A = GS+7
def env(n,a,r,s=1.0):
    e=np.full(n,s);a=int(a*SR);r=min(int(r*SR),n)
    if a:e[:a]=np.linspace(0,s,a)
    if r:e[-r:]*=np.linspace(1,0,r)
    return e
def add(x,t0,pan,g):
    s=int(t0*SR);e=min(N,s+len(x));x=x[:e-s]*g
    L[s:e]+=x*np.sqrt(.5*(1-pan));R[s:e]+=x*np.sqrt(.5*(1+pan))
def saw(f,d,det=(0,)):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros(n)
    for c in det: o+=2*((t*f*2**(c/1200))%1)-1
    return o/len(det)
def lp(x,fc,order=2):
    return sosfilt(butter(order,fc/(SR/2),output='sos'),x)
def pulse(f,d,duty=.125):
    n=int(d*SR);ph=(np.arange(n)*f/SR)%1;return np.where(ph<duty,1.,-1.)*.5
sine=lambda f,d:np.sin(2*np.pi*f*np.arange(int(d*SR))/SR)
# sections
INTRO=range(0,4); A=range(4,12); B=range(12,20); BRK=range(20,24); A2=range(24,32); OUT=range(32,34)
drums=lambda b: (4<=b<20) or (24<=b<32)
# 1. drone: only a whisper of Jupiter now
t=np.arange(N)/SR
add((np.sin(2*np.pi*JUP*t)*.6+np.sin(np.pi*JUP*t)*.4)*(0.6+0.4*np.sin(2*np.pi*t/(BAR*4))),0,0,0.035)
# 2. chords: i - VI - III - VII (G#m, E, B, F#), one bar each
PROG=[[GS,GS+3,GS+7],[GS-4,GS,GS+3],[GS+3,GS+7,GS+10],[0,4,7]]
ROOT=[GS,GS-4,GS+3,0]
for b in range(BARS-1):
    ch=PROG[b%4]; d=BAR
    for i,s in enumerate(ch):
        v=lp(saw(hz(s),d,(-9,-3,4,10)),1400 if b in INTRO or b in BRK else 2200)*env(int(d*SR),.25,.45)
        add(v,b*BAR,(-.5,0,.5)[i],0.05)
# 3. arpeggio (the melody he liked), now 16ths with octave lift on B and A2
ARP=[GS+12,GS+15,GS+19,GS+22,GS+24,GS+22,GS+19,GS+15]
for b in range(BARS-1):
    off=[0,-4,3,-2][b%4]
    lift=12 if (b in B or b in A2) and b%2==1 else 0
    for k in range(16 if b not in INTRO else 8):
        step=k*(S16 if b not in INTRO else S16*2)
        f=hz(ARP[k%8]+off+lift); d=S16*0.85
        v=pulse(f,d,.125)*env(int(d*SR),.002,.06)
        add(v,b*BAR+step,(-.55+1.1*(k%8)/7),0.045 if b not in BRK else 0.03)
# 4. lead melody: grows out of the arp motif (rise a fifth, leap the octave = the arrow)
PH={
 'a':[(0,GS+12,1),(1,GS+15,.5),(1.5,GS+19,1.5),(3,GS+17,.5),(3.5,GS+15,.5),(4,GS+14,1),(5,GS+12,3)],
 'b':[(0,GS+19,1),(1,GS+22,.5),(1.5,GS+24,2.5),(4,GS+22,1),(5,GS+19,1),(6,GS+15,2)],
 'c':[(0,GS+24,.5),(.5,GS+22,.5),(1,GS+19,1),(2,GS+22,1),(3,GS+24,1),(4,GS+27,3),(7,GS+24,1)],
 'd':[(0,GS+19,1.5),(1.5,GS+17,.5),(2,GS+15,1),(3,GS+14,1),(4,GS+12,4)]}
def lead(bar0,seq,up=0,g=0.10):
    t0=bar0*BAR
    for (bt,s,ln) in seq:
        d=ln*BEAT*0.95;f=hz(s+up);n=int(d*SR);tt=np.arange(n)/SR
        vib=1+0.004*np.sin(2*np.pi*5.2*tt)*np.clip(tt/0.25,0,1)
        ph=np.cumsum(f*vib/SR);v=(2*(ph%1)-1)*.6+(2*((ph*1.005)%1)-1)*.4
        v=lp(v,2600)*env(n,.02,.12)
        add(v,t0+bt*BEAT,-.1,g)
        add(v*.45,t0+bt*BEAT+BEAT*.75,.5,g)      # dotted-8th echo
for i,bb in enumerate(range(4,12,2)): lead(bb,PH['abad'[i]])
for i,bb in enumerate(range(12,20,2)): lead(bb,PH['cbcd'[i]])
for i,bb in enumerate(range(24,32,2)): lead(bb,PH['abcd'[i]],up=12 if i in(2,3) else 0,g=0.085)
lead(20,PH['d'],g=0.06)                         # the break keeps the theme, softly
# 5. trap percussion, sparse, half-time
def kick808(root,d):
    n=int(d*SR);tt=np.arange(n)/SR
    f=hz(root-24)*(1+2.5*np.exp(-tt*28));ph=np.cumsum(f/SR)
    v=np.sin(2*np.pi*ph)*np.exp(-tt*2.2);return np.tanh(v*1.8)*.7
def clap():
    n=int(.22*SR);tt=np.arange(n)/SR;nz=rng.standard_normal(n)
    e=np.exp(-tt*22)+0.6*np.exp(-np.maximum(tt-.012,0)*40)*(tt>.012)
    return lp(nz,5000)*e*.5
def hat(open_=False):
    n=int((.18 if open_ else .035)*SR);nz=rng.standard_normal(n)
    hp=sosfilt(butter(2,7000/(SR/2),'high',output='sos'),nz)
    return hp*np.exp(-np.arange(n)/SR*(18 if open_ else 140))
for b in range(BARS):
    if not drums(b): continue
    t0=b*BAR;r=ROOT[b%4]
    # 808 on 1, and sparse pickups
    add(kick808(r,BEAT*1.8),t0,0,0.55)
    if b%2==1: add(kick808(r,BEAT*.9),t0+2.75*BEAT,0,0.45)
    if b%4==3: add(kick808(r+7,BEAT*.6),t0+3.5*BEAT,0,0.35)
    # clap on 3 (half time)
    add(clap(),t0+2*BEAT,0,0.32)
    # hats: 8ths, with a roll every other bar
    for k in range(8):
        if k in(2,6) and b%2==0: continue           # keep it sparse
        add(hat(),t0+k*BEAT/2,.35,0.14 if k%2==0 else 0.09)
    if b%2==1:
        for j in range(6): add(hat(),t0+3*BEAT+j*BEAT/6,.35,0.05+0.012*j)   # triplet roll
    if b%4==0: add(hat(True),t0+1.5*BEAT,-.3,0.07)
# 6. reverb + master
irn=int(2.4*SR);dec=np.exp(-np.arange(irn)/SR*2.2)
def conv(x,ir):
    n=1<<int(np.ceil(np.log2(len(x)+len(ir))));return np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(ir,n),n)[:len(x)]
irL=rng.standard_normal(irn)*dec;irR=rng.standard_normal(irn)*dec;irL/=np.sqrt((irL**2).sum());irR/=np.sqrt((irR**2).sum())
oL=.75*L+.45*conv(L,irL);oR=.75*R+.45*conv(R,irR)
fo=int(3*SR);f=np.ones(N);f[-fo:]=np.linspace(1,0,fo);f[:int(1.5*SR)]=np.linspace(0,1,int(1.5*SR));oL*=f;oR*=f
m=max(abs(oL).max(),abs(oR).max());st=(np.stack([oL,oR],1)/m*.9*32767).astype(np.int16)
w=wave.open('cap-theme-raw-20261222.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(st.tobytes());w.close()
print(round(N/SR,1),'s; drums from',round(4*BAR,1),'s')
