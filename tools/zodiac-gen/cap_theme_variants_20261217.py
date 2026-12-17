# Capricorn theme music options (Dec 17): builds variants of cap_theme_20261222.py by patching its source.
# Usage: python3 cap_theme_variants_20261217.py <ambient|chip|lofi> <outdir>
import sys, os
V, OUT = sys.argv[1], sys.argv[2]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cap_theme_20261222.py')).read()
def rep(a, b):
    global src
    assert a in src, a[:60]
    src = src.replace(a, b)
rep("'cap-theme-raw-20261222.wav'", repr(os.path.join(OUT, f'cap-theme-{V}-raw-20261217.wav')))
if V == 'ambient':   # no drums, half-speed arp, long hall: for sleep, study, wallpapers
    rep("BPM=70", "BPM=60")
    rep("drums=lambda b: (4<=b<20) or (24<=b<32)", "drums=lambda b: False")
    rep("range(16 if b not in INTRO else 8)", "range(8)")
    rep("(S16 if b not in INTRO else S16*2)", "S16*2")
    rep("irn=int(2.4*SR)", "irn=int(4.5*SR)")
    rep("dec=np.exp(-np.arange(irn)/SR*2.2)", "dec=np.exp(-np.arange(irn)/SR*1.2)")
    rep("oL=.75*L+.45*conv(L,irL);oR=.75*R+.45*conv(R,irR)", "oL=.6*L+.75*conv(L,irL);oR=.6*R+.75*conv(R,irR)")
elif V == 'chip':    # pure 8-bit: square chords and lead, faster, dry
    rep("BPM=70", "BPM=92")
    rep("lp(saw(hz(s),d,(-9,-3,4,10)),1400 if b in INTRO or b in BRK else 2200)", "pulse(hz(s),d,.25)*0.6")
    rep("v=(2*(ph%1)-1)*.6+(2*((ph*1.005)%1)-1)*.4", "v=np.where((ph%1)<.5,1.,-1.)*.45")
    rep("oL=.75*L+.45*conv(L,irL);oR=.75*R+.45*conv(R,irR)", "oL=.92*L+.18*conv(L,irL);oR=.92*R+.18*conv(R,irR)")
elif V == 'lofi':    # swung hats, dusty top end, vinyl crackle
    rep("BPM=70", "BPM=66")
    rep("add(hat(),t0+k*BEAT/2,", "add(hat(),t0+k*BEAT/2+(BEAT*0.09 if k%2 else 0),")
    rep("fo=int(3*SR)", "oL=lp(oL,3600);oR=lp(oR,3600);cr=np.zeros(N);ix=rng.integers(0,N,int(N/SR*9));cr[ix]=rng.uniform(-1,1,len(ix));cr=lp(cr,2500)*3+lp(rng.standard_normal(N),900)*.012;oL+=cr*np.abs(oL).max()*.18;oR+=cr*np.abs(oR).max()*.18\nfo=int(3*SR)")
else:
    sys.exit('variant?')
exec(compile(src, f'cap_theme_{V}', 'exec'))
