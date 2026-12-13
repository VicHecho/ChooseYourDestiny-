"""417-only bed from Tera Mangala samples (no pitch-shifting). Writes bed417.wav (210 s, 48 kHz stereo)."""
import subprocess, numpy as np, os, sys
from scipy.io import wavfile
SR=48000; T=210; N=SR*T
LIB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','sound-library','tera-mangala')
def load(name):
    raw=subprocess.run(['ffmpeg','-v','error','-i',os.path.join(LIB,name),'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).astype(np.float64)
def rms(x): return np.sqrt((x**2).mean())+1e-9
out=np.zeros((N,2))
def place(x,start,gain_db,fin=3,fout=6,pan=0.5,maxlen=None):
    x=x/rms(x)*10**(gain_db/20)
    if maxlen: x=x[:int(maxlen*SR)]
    n=len(x); fi=min(int(fin*SR),n//2); fo=min(int(fout*SR),n//2)
    env=np.ones(n); env[:fi]=np.linspace(0,1,fi); env[n-fo:]=np.linspace(1,0,fo)
    x=x*env[:,None]*np.array([np.sqrt(1-pan)*1.41,np.sqrt(pan)*1.41])*0.71
    s=int(start*SR); e=min(N,s+n); out[s:e]+=x[:e-s]
# low foundation: 69.3 Hz Dark Spector (6 x 69.5 ≈ 417), crossfaded loops
low=load('tm-007-69-3hz-dark-spector.mp3')
for st in (0,62,124,186): place(low,st,-30,fin=8,fout=10,maxlen=72)
# drones: Unravelling + Magic, alternating, long crossfades
drones=[load('tm-179-417hz-unravelling-bell.mp3'),load('tm-166-417hz-magic-bell.mp3')]
for i,st in enumerate((0,52,104,156)): place(drones[i%2],st,-27,fin=10,fout=14,pan=0.35+0.3*(i%2),maxlen=70)
# accents: Plate, Spectral, Poky, Cellphone, sparse, panned
acc={'p':load('tm-167-417hz-plate-bell.mp3'),'s':load('tm-173-417hz-spectral-bell.mp3'),'k':load('tm-169-417hz-poky-bell.mp3'),'c':load('tm-148-417hz-cellphone-bell.mp3')}
for st,k,pan in [(6,'p',0.5),(30,'s',0.25),(58,'k',0.75),(82,'c',0.4),(110,'p',0.6),(134,'s',0.7),(160,'k',0.3),(182,'c',0.55)]:
    place(acc[k],st,-31,fin=1.5,fout=8,pan=pan,maxlen=20)
# pure 417 Hz tone, steady
t=np.arange(N)/SR; sine=np.sin(2*np.pi*417*t)*(10**(-30/20))*1.41
out+=sine[:,None]
fade=int(4*SR); r=np.linspace(0,1,fade)[:,None]; out[:fade]*=r; out[-fade:]*=r[::-1]
out/=np.abs(out).max()*1.1
wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'bed417.wav',SR,(out*32767).astype(np.int16))
