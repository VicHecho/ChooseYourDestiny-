# Capricorn theme remixes (Jan 1, 2027): Vic found the Capricorn bed "kind of annoying".
# Builds calmer remixes of cap_theme_20261222.py by patching its source, like cap_theme_variants_20261217.py.
#   soft  : 64 BPM, the nasal 16th-note square arp becomes a soft 8th-note mallet, warmer chords and lead,
#           light beat (kick + soft clap, quiet hats, no hat rolls), longer room
#   bells : no drums, slow mallet arp, long hall, plus two bells from our Tera Mangala pack
#           (174 Hz Beauty Bells, 174 Hz Starry Night Bell), tuned up 18 cents to sit on the theme's D
# Usage: python3 cap_theme_remix_20270101.py <soft|bells> <outdir>
import sys, os, subprocess
V, OUT = sys.argv[1], os.path.abspath(sys.argv[2])
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
src = open(os.path.join(HERE, 'cap_theme_20261222.py')).read()
def rep(a, b):
    global src
    assert a in src, a[:60]
    src = src.replace(a, b)
raw = os.path.join(OUT, f'cap-theme-{V}-raw-20270101.wav')
rep("'cap-theme-raw-20261222.wav'", repr(raw))
# shared: soft mallet arp in 8ths instead of the 12.5% square in 16ths
rep("range(16 if b not in INTRO else 8)", "range(8)")
rep("(S16 if b not in INTRO else S16*2)", "S16*2")
rep("f=hz(ARP[k%8]+off+lift); d=S16*0.85", "f=hz(ARP[k%8]+off+lift); d=S16*3")
rep("v=pulse(f,d,.125)*env(int(d*SR),.002,.06)",
    "tt=np.arange(int(d*SR))/SR; v=(np.sin(2*np.pi*f*tt)+.22*np.sin(4*np.pi*f*tt)+.06*np.sin(6*np.pi*f*tt))*np.exp(-tt*5.5)*env(len(tt),.004,.08)*1.3")
rep("v=lp(v,2600)*env(n,.02,.12)", "v=lp(v,2000)*env(n,.04,.18)")
rep("1400 if b in INTRO or b in BRK else 2200", "1200 if b in INTRO or b in BRK else 1800")
if V == 'soft':
    rep("BPM=70", "BPM=64")
    rep("add(clap(),t0+2*BEAT,0,0.32)", "add(lp(clap(),2500),t0+2*BEAT,0,0.16)")
    rep("add(hat(),t0+k*BEAT/2,.35,0.14 if k%2==0 else 0.09)", "add(hat(),t0+k*BEAT/2,.35,0.05 if k%2==0 else 0.03)")
    rep("for j in range(6): add(hat(),t0+3*BEAT+j*BEAT/6,.35,0.05+0.012*j)", "pass")
    rep("if b%4==0: add(hat(True),t0+1.5*BEAT,-.3,0.07)", "pass")
    rep("if b%4==3: add(kick808(r+7,BEAT*.6),t0+3.5*BEAT,0,0.35)", "pass")
    rep("irn=int(2.4*SR)", "irn=int(3.2*SR)")
    rep("dec=np.exp(-np.arange(irn)/SR*2.2)", "dec=np.exp(-np.arange(irn)/SR*1.7)")
    rep("oL=.75*L+.45*conv(L,irL);oR=.75*R+.45*conv(R,irR)", "oL=.7*L+.55*conv(L,irL);oR=.7*R+.55*conv(R,irR)")
elif V == 'bells':
    rep("BPM=70", "BPM=60")
    rep("drums=lambda b: (4<=b<20) or (24<=b<32)", "drums=lambda b: False")
    rep("irn=int(2.4*SR)", "irn=int(4.5*SR)")
    rep("dec=np.exp(-np.arange(irn)/SR*2.2)", "dec=np.exp(-np.arange(irn)/SR*1.2)")
    rep("oL=.75*L+.45*conv(L,irL);oR=.75*R+.45*conv(R,irR)", "oL=.6*L+.75*conv(L,irL);oR=.6*R+.75*conv(R,irR)")
    # Tera Mangala bells: F and C, the theme's III chord; +18 cents puts them on the 147.85 Hz D tuning
    TM = os.path.join(REPO, 'sound-library', 'tera-mangala')
    bells = ("def _tm(name, g, t0):\n"
             "    r = subprocess.run(['ffmpeg','-v','error','-i',os.path.join(TM,name),'-af','asetrate=44100*1.0104,aresample=44100',"
             "'-f','f32le','-ac','2','-ar','44100','-'], capture_output=True, check=True).stdout\n"
             "    x = np.frombuffer(r,'<f4').reshape(-1,2).astype(float)\n"
             "    s = int(t0*SR); e = min(N, s+len(x)); x = x[:e-s]\n"
             "    fi = min(len(x), int(4*SR)); x[:fi] *= np.linspace(0,1,fi)[:,None]\n"
             "    oL[s:e] += x[:,0]*g*np.abs(oL).max(); oR[s:e] += x[:,1]*g*np.abs(oR).max()\n"
             "_tm('tm-036-174hz-beauty-bells.mp3', 1.4, 0.0)\n"
             "_tm('tm-064-174hz-starry-night-bell.mp3', 0.9, 8*BAR)\n"
             "fo=int(3*SR)")
    rep("fo=int(3*SR)", bells)
else:
    sys.exit('variant?')
exec(compile(src, f'cap_theme_{V}', 'exec'), {'__name__': '__main__', 'subprocess': subprocess, 'os': os, 'TM': os.path.join(REPO, 'sound-library', 'tera-mangala')})
m4a = os.path.join(OUT, f'cap-theme-{V}-20270101.m4a')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', m4a], check=True)
os.remove(raw)
print(m4a)
