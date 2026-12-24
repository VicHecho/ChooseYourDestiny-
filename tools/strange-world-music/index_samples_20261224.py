import os, re, json, subprocess, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
ROOT='vsco'; SR=48000
SETS={'vln_sus':'Strings/Violin Section/susVib','vln_spic':'Strings/Violin Section/Spic','vln_trem':'Strings/Violin Section/Trem','vln_pizz':'Strings/Violin Section/Pizz','vla_sus':'Strings/Viola Section/susvib','vla_spic':'Strings/Viola Section/spic','vla_trem':'Strings/Viola Section/trem','vla_pizz':'Strings/Viola Section/pizz','vc_sus':'Strings/Cello Section/susvib','vc_spic':'Strings/Cello Section/spic','vc_trem':'Strings/Cello Section/trem','vc_pizz':'Strings/Cello Section/pizzT',
 'solo':'Strings/Solo Violin/Arco Vib','cb_sus':'Strings/Solo Contrabass/SusVib','cb_pizz':'Strings/Solo Contrabass/Pizz','cb_spic':'Strings/Solo Contrabass/Spic','harp':'Strings/Harp','organ_loud':'Keys/Organ/Loud','organ_quiet':'Keys/Organ/Quiet','upright':'Keys/Upright Nr1','piano':'Keys/Upright Piano','horn':'Brass/F Horn/sus','tbn':'Brass/Tenor Trombone/sus','glock':'Percussion/Glock'}
PC={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout; return np.frombuffer(r,'<f4').reshape(-1,2).astype(float)
def yin(x,lo,hi):
    n=len(x)//2; f=np.fft.rfft(x,2*len(x)); ac=np.fft.irfft(np.abs(np.fft.rfft(x[:n],2*len(x)).conj()*f))
    ac=np.fft.irfft(np.fft.rfft(x[:n],2*len(x)).conj()*f)[:n]; e=np.cumsum(np.r_[0,x**2]); en=e[n:2*n]-e[:n]; d=en[0]+ (e[np.arange(n)+n]-e[np.arange(n)])-2*ac; c=d*np.arange(n)/np.maximum(np.cumsum(d),1e-12); a,b=int(SR/hi),min(n-2,int(SR/lo)); s=c[a:b]
    if len(s)<3: return None,1
    k=np.where(s<0.16)[0]; i=(k[0] if len(k) else int(np.argmin(s)))
    while i+1<len(s) and s[i+1]<s[i]: i+=1
    i+=a; y0,y1,y2=c[i-1],c[i],c[i+1]; q=i+0.5*(y0-y2)/(y0-2*y1+y2+1e-12); return SR/q,y1
def one(a):
    kind,p=a; x=load(p); m=x.mean(1); pk=np.max(np.abs(x)); env=np.sqrt(np.convolve(m**2,np.ones(240)/240,'same')); th=env.max()*(0.02 if 'sus' in kind or kind in('solo','horn','tbn') or 'trem' in kind or 'organ' in kind else 0.03); on=int(np.argmax(env>th)); on=max(0,on-120)
    seg=m[on+int((.35 if kind in('solo','horn','tbn') or 'sus' in kind or 'organ' in kind or 'trem' in kind else .06)*SR):][:int(.5*SR)]
    if len(seg)<9000: seg=m[on:][:24000]
    f,q=yin(seg*1.0,25 if kind.startswith(('cb','organ','piano','upright')) else 55,4600)
    nm=re.search(r'_([A-G]#?)(-?\d)(?=_|\.)',os.path.basename(p)); midi=69+12*np.log2(f/440); lab=None
    if nm:
        pc=PC[nm.group(1)]; o=round((midi-pc)/12); lab=pc+12*o; cents=100*(midi-lab)
    else: lab=round(midi); cents=100*(midi-lab)
    body=env[on:on+int(1.2*SR)]; tail=np.where(env>env.max()*0.02)[0]
    v=re.search(r'_(?:v|dyn)(\d)',p); lay=int(v.group(1)) if v else {'pp':1,'p':1,'mp':1,'mf':2,'f':3}.get((re.search(r'_(pp|mp|mf|p|f)(?=_|\.)',p) or [0,'mf'])[1],2)
    rr=re.search(r'(?:rr|RR)(\d)',p); return dict(kind=kind,path=p,midi=int(lab),cents=round(float(cents),1),q=round(float(q),3),named=(nm.group(1)+nm.group(2)) if nm else None,on=on,len=round((tail[-1]-on)/SR,2),rms=round(float(np.sqrt(np.mean(body**2))),5),peak=round(float(pk),4),lay=lay,rr=int(rr.group(1)) if rr else 1)
jobs=[(k,os.path.join(ROOT,d,f)) for k,d in SETS.items() if os.path.isdir(os.path.join(ROOT,d)) for f in sorted(os.listdir(os.path.join(ROOT,d))) if f.endswith('.wav')]
with ProcessPoolExecutor(2) as ex: R=list(ex.map(one,jobs,chunksize=8))
json.dump(R,open('index.json','w'))
for k in SETS:
    z=[r for r in R if r['kind']==k]
    if not z: print(k,'NONE'); continue
    off={}; 
    for r in z:
        if r['named']: o=int(r['named'][-1]); off[(r['midi']-r['midi']%12)//12-1-o]=off.get((r['midi']-r['midi']%12)//12-1-o,0)+1
    print('%-11s n=%3d midi %d-%d layers %s len %.1f-%.1fs |cents|max %.0f bad-q %d octave offset %s'%(k,len(z),min(r['midi'] for r in z),max(r['midi'] for r in z),sorted({r['lay'] for r in z}),min(r['len'] for r in z),max(r['len'] for r in z),max(abs(r['cents']) for r in z),sum(r['q']>.25 for r in z),off))
