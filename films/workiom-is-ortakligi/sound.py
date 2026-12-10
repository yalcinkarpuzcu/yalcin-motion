"""Workiom iş ortaklığı filmleri için ses: prosedürel müzik (120 BPM, C majör) + sıcak, alçak SFX.
Tiz 'ding' yok: en yüksek nota G5 değil, çoğu C4-G4; üst armonikler hızla sönüyor."""
import numpy as np, soundfile as sf, sys, os
SR=48000
F={"C2":65.41,"G2":98.0,"A2":110.0,"F2":87.31,"C3":130.81,"D3":146.83,"E3":164.81,"F3":174.61,"G3":196.0,"A3":220.0,"B3":246.94,
   "C4":261.63,"D4":293.66,"E4":329.63,"F4":349.23,"G4":392.0,"A4":440.0,"B4":493.88,"C5":523.25,"E5":659.25}
def t_(d): return np.arange(int(SR*d))/SR
def lp(x,n): # moving-average lowpass
    k=np.ones(n)/n; return np.convolve(x,k,mode="same")
def mar(f,d=.5,warm=1.0):
    t=t_(d); a=np.minimum(t/.003,1)
    s=np.sin(2*np.pi*f*t)+.28*warm*np.sin(2*np.pi*f*4*t)*np.exp(-t/.05)+.5*np.sin(2*np.pi*f*.5*t)*np.exp(-t/.12)*0
    return s*a*np.exp(-t/(d/4))
def pluck_bass(f,d=.45):
    t=t_(d); s=np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2*t)*np.exp(-t/.1)
    return s*np.minimum(t/.004,1)*np.exp(-t/(d/2.5))
def kick(d=.35):
    t=t_(d); fr=48+70*np.exp(-t/.04); ph=2*np.pi*np.cumsum(fr)/SR
    return np.sin(ph)*np.exp(-t/.11)
def shaker(d=.07,seed=1):
    r=np.random.default_rng(seed).standard_normal(int(SR*d)); r=r-lp(r,12) # hafif parlak ama alçak seviyede
    r=lp(r,3); return r*np.exp(-t_(d)/.02)
def pad(freqs,d):
    t=t_(d); s=sum(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2*t) for f in freqs)/len(freqs)
    a=np.minimum(t/.5,1)*np.minimum((d-t)/.6,1); return lp(s,6)*a
def put(buf,x,t,g=1.0):
    i=int(t*SR)
    if i<0 or i>=len(buf): return
    n=min(len(x),len(buf)-i); buf[i:i+n]+=x[:n]*g
def room(x,mix=.12,size=.08):
    r=np.random.default_rng(3); n=int(SR*size*4); ir=r.standard_normal(n)*np.exp(-np.arange(n)/(SR*size))
    ir=lp(ir,8); w=np.convolve(x,ir)[:len(x)]; return x+mix*w/(np.abs(w).max()+1e-9)*np.abs(x).max()
CH=[("C",["C3","E3","G3"],"C2",["C4","E4","G4","C5"]),("G",["B3","D3","G3"],"G2",["B3","D4","G4","B4"]),
    ("Am",["A3","C4","E4"],"A2",["A3","C4","E4","A4"]),("F",["A3","C4","F3"],"F2",["A3","C4","F4","C5"])]
def music(dur):
    buf=np.zeros(int(SR*dur)); beat=.5; nb=int(dur/beat)+1
    for b in range(nb):
        t=b*beat; bar=int(t//2); ch=CH[bar%4]; pos=b%4
        if t>=1.0:  put(buf,pad(ch[1],2.0),bar*2,.0) if pos==0 and False else None
        # pad per bar
        if pos==0: put(buf,pad([F[x] for x in ch[1]],2.2),t,.22)
        # bass
        if t>=2.0 and pos in(0,2): put(buf,pluck_bass(F[ch[2]]),t,.5)
        if t>=2.0 and pos==3 and bar%2==1: put(buf,pluck_bass(F[ch[2]]*2),t+.25,.3)
        # kick (yumuşak) dörtlük, 2. sn'den
        if t>=2.0 and pos in(0,2): put(buf,kick(),t,.55)
        # arpej: sekizlikler (iki sekizlik/vuruş), 0.5 sn'den giriş, 4. sn'de tam
        notes=ch[3]
        for h in range(2):
            tt=t+h*beat/2; idx=(b*2+h)
            if tt>=.5:
                n=notes[[0,1,2,3,2,1,2,3][idx%8]]
                put(buf,mar(F[n]*(1 if tt>=0 else 1),.5),tt,.30 if tt>=4 else .2)
        # shaker: 8. sn'den
        if t>=6.0: put(buf,shaker(seed=b),t+.25,.10); 
    return buf
def finish(buf,dur,logo_t):
    # kapanışta son C akoru, sonra söner
    for k,f in enumerate(["C3","G3","C4","E4","G4"]):
        put(buf,mar(F[f],2.2),logo_t+k*.05,.28)
    put(buf,pluck_bass(F["C2"],1.2),logo_t,.55); put(buf,kick(),logo_t,.5)
    # son 0.7 sn fade
    n=int(SR*.7); buf[-n:]*=np.linspace(1,0,n); return buf
# SFX ---------------------------------------------------------------
def sfx_pop(): return mar(F["G4"],.28,.7)
def sfx_tick(): t=t_(.1); return np.sin(2*np.pi*520*t)*np.exp(-t/.02)*np.minimum(t/.001,1)
def sfx_confirm(): x=np.zeros(int(SR*.6)); put(x,mar(F["C4"],.4,.6),0); put(x,mar(F["G4"],.5,.6),.1); return x
def sfx_whoosh(d=.5,hi=40):
    n=int(SR*d); r=np.random.default_rng(11).standard_normal(n); r=lp(r,hi); return r*np.sin(np.pi*np.arange(n)/n)**2*3
def sfx_thump(): return kick(.4)*1.0
def sfx_reveal():
    x=np.zeros(int(SR*1.0))
    for k,f in enumerate(["C4","E4","G4","C5"]): put(x,mar(F[f],.8,.6),k*.07)
    return x
def sfx_swipe(): return sfx_whoosh(.35,30)
def sfx_snap(): return sfx_confirm()*.8
S={"pop":sfx_pop,"tick":sfx_tick,"confirm":sfx_confirm,"whoosh":sfx_whoosh,"thump":sfx_thump,"reveal":sfx_reveal,"swipe":sfx_swipe,"snap":sfx_snap}
EV={
"A":(25.0,21.8,[(0.0,"whoosh",.25),(2.4,"pop",.5),(3.0,"swipe",.35),(4.4,"swipe",.35),(5.9,"pop",.45),(6.8,"pop",.45),(7.7,"pop",.45),(10.1,"confirm",.5),
   (12.0,"pop",.4),(12.35,"pop",.4),(12.7,"pop",.4),(13.05,"pop",.4),(13.4,"pop",.4),(14.2,"swipe",.4),(14.9,"thump",.6),(15.4,"thump",.6),(15.9,"thump",.6),(16.4,"thump",.6),
   (18.4,"swipe",.4),(19.1,"tick",.5),(19.4,"tick",.5),(19.7,"tick",.5),(19.8,"confirm",.5),(20.6,"confirm",.5),(21.3,"whoosh",.5),(21.8,"reveal",.7)]),
"B":(25.0,22.0,[(0.0,"whoosh",.2),(2.0,"swipe",.4),(3.0,"swipe",.3),(3.8,"pop",.55),(7.0,"tick",.6),(7.2,"swipe",.4),(10.1,"swipe",.35),(10.9,"tick",.6),(11.0,"swipe",.4),
   (13.0,"tick",.6),(14.5,"swipe",.45),(15.8,"pop",.45),(16.1,"pop",.45),(16.4,"pop",.45),(18.9,"whoosh",.5),(19.1,"confirm",.5),(21.4,"whoosh",.5),(22.0,"reveal",.7)]),
"C":(15.0,12.4,[(0.3,"thump",.6),(1.2,"tick",.8),(2.4,"swipe",.4),(2.7,"snap",.5),(3.2,"snap",.5),(3.7,"snap",.5),(4.2,"snap",.5),(4.6,"whoosh",.35),(6.1,"swipe",.5),
   (7.2,"swipe",.35),(8.0,"tick",.5),(8.5,"tick",.5),(9.0,"tick",.5),(9.2,"confirm",.5),(9.6,"swipe",.35),(11.4,"whoosh",.5),(12.4,"reveal",.7)]),
}
def build(key,out):
    dur,logo,ev=EV[key]; m=music(dur)
    m=lp(m,2)*1.0
    sx=np.zeros_like(m)
    for t,n,g in ev: put(sx,S[n](),t,g)
    # müzik logo anına kadar hafif; sfx üstte
    mix=m*.9+room(sx)*.9
    mix=finish(mix,dur,logo)
    # sabit giriş fade
    n=int(SR*.15); mix[:n]*=np.linspace(0,1,n)
    mix=mix/ (np.abs(mix).max()+1e-9)*.89
    sf.write(out,mix.astype(np.float32),SR); print("wrote",out)
if __name__=="__main__":
    os.makedirs("audio",exist_ok=True)
    for k,n in (("A","ln-4x5-25s"),("B","ln-1x1-25s"),("C","ln-4x5-15s")): build(k,f"audio/{n}.wav")
