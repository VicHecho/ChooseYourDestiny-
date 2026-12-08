import numpy as np
from scipy.io import wavfile
SR=48000; T=210.0; n=int(SR*T); t=np.arange(n)/SR
rng=np.random.default_rng(7)
def note(m): return 440*2**((m-69)/12)
# G# minor, ~417 Hz aligned (G#4 = 415.3). Chords: G#m, E, B, F#  (i VI III VII)
prog=[[56,63,68,71],[52,59,64,68],[59,63,66,71],[54,61,66,70]]
bar=12.0
L=np.zeros(n); R=np.zeros(n)
env_len=int(SR*bar)
for k in range(int(T/bar)+1):
    ch=prog[k%4]; s=int(k*bar*SR); e=min(n,s+int(SR*(bar+4)))
    if s>=n: break
    tt=np.arange(e-s)/SR
    env=np.minimum(1,tt/3)*np.minimum(1,np.maximum(0,(bar+4-tt)/4))
    for i,m in enumerate(ch):
        f=note(m-12)
        for det,pan in [(-0.15,0.3),(0.15,0.7)]:
            w=np.sin(2*np.pi*(f+det)*tt)+0.25*np.sin(2*np.pi*2*(f+det)*tt)+0.1*np.sin(2*np.pi*3*(f+det)*tt)
            L[s:e]+=w*env*(1-pan)*0.05; R[s:e]+=w*env*pan*0.05
    # soft bell arpeggio
    for j in range(8):
        bs=s+int(j*1.5*SR); 
        if bs>=n: break
        m=ch[(j*3)%4]+ (12 if j%3==0 else 0)
        f=note(m); bl=min(n-bs,int(SR*4)); tb=np.arange(bl)/SR
        b=(np.sin(2*np.pi*f*tb)+0.3*np.sin(2*np.pi*2.01*f*tb))*np.exp(-tb*1.2)*0.035
        p=0.5+0.35*np.sin(j)
        L[bs:bs+bl]+=b*(1-p); R[bs:bs+bl]+=b*p
# 417 Hz solfeggio layer, steady and audible but gentle, slight slow tremolo
sol=np.sin(2*np.pi*417*t)*(0.045+0.01*np.sin(2*np.pi*t/8))
L+=sol; R+=sol
# air: filtered noise
no=rng.standard_normal(n); k=np.ones(400)/400; no=np.convolve(no,k,'same')*0.6
L+=no*0.02; R+=np.roll(no,1234)*0.02
# simple stereo echo for space
d=int(SR*0.375)
L2=L.copy();R2=R.copy();L2[d:]+=R[:-d]*0.35;R2[d:]+=L[:-d]*0.35
x=np.stack([L2,R2],1)
fade=int(SR*4); ramp=np.linspace(0,1,fade)[:,None]
x[:fade]*=ramp; x[-fade:]*=ramp[::-1]
x/=np.abs(x).max()*1.12
wavfile.write("bed.wav",SR,(x*32767).astype(np.int16))
