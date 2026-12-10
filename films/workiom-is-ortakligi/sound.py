"""Workiom filmleri için ses. HER FİLMİN kendi müziği var: farklı tempo, tonalite, progresyon, groove.
SFX'ler filmin ritim ızgarasına (16'lık) oturtulur ve filmin tonalitesinde melodik çalar.
Tiz 'ding' yok: en yüksek nota ~C5, üst armonikler hızla söner."""
import numpy as np, soundfile as sf, os
SR=48000
def t_(d): return np.arange(int(SR*d))/SR
def lp(x,n): return np.convolve(x,np.ones(n)/n,mode="same")
def hz(root,semi): return 261.63*2**((root+semi)/12)
def mar(f,d=.5,warm=1.0,att=.003):
    t=t_(d); s=np.sin(2*np.pi*f*t)+.28*warm*np.sin(2*np.pi*f*4*t)*np.exp(-t/.05)
    return s*np.minimum(t/att,1)*np.exp(-t/(d/4))
def pluck(f,d=.35):   # kısa, sıcak çalgı (B için)
    t=t_(d); s=np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2*t)*np.exp(-t/.08)+.15*np.sin(2*np.pi*f*3*t)*np.exp(-t/.04)
    return s*np.minimum(t/.002,1)*np.exp(-t/(d/3))
def bass(f,d=.45):
    t=t_(d); s=np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2*t)*np.exp(-t/.1)
    return s*np.minimum(t/.004,1)*np.exp(-t/(d/2.5))
def kick(d=.35,g=1):
    t=t_(d); ph=2*np.pi*np.cumsum(48+70*np.exp(-t/.04))/SR; return np.sin(ph)*np.exp(-t/.11)*g
def shaker(d=.06,seed=1):
    r=np.random.default_rng(seed).standard_normal(int(SR*d)); r=lp(r-lp(r,12),3); return r*np.exp(-t_(d)/.018)
def clap(seed=2):
    r=np.random.default_rng(seed).standard_normal(int(SR*.12)); r=lp(r,5)-lp(r,40); return r*np.exp(-t_(.12)/.03)*3
def pad(freqs,d):
    t=t_(d); s=sum(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2*t) for f in freqs)/len(freqs)
    return lp(s,6)*np.minimum(t/.4,1)*np.minimum((d-t)/.5,1)
def put(buf,x,t,g=1.0):
    i=int(round(t*SR))
    if i<0 or i>=len(buf): return
    n=min(len(x),len(buf)-i); buf[i:i+n]+=x[:n]*g
def room(x,mix=.12,size=.08):
    n=int(SR*size*4); ir=lp(np.random.default_rng(3).standard_normal(n)*np.exp(-np.arange(n)/(SR*size)),8)
    w=np.convolve(x,ir)[:len(x)]; return x+mix*w/(np.abs(w).max()+1e-9)*np.abs(x).max()

MAJ=[0,2,4,7,9,12,14,16]  # majör pentatonik+ (oktav üstü dahil)
# ---------------- film tanımları ----------------
FILMS={
"A":dict(file="ln-4x5-25s",dur=25.0,logo=21.8,root=0,  bpm=None,prog=[(0,[0,4,7]),(7,[-1,2,7]),(9,[0,4,9]),(5,[0,5,9])],
   style="mallet", # sakin, hikâye: marimba arpej + yumuşak kick
   ev=[(2.4,"pop"),(3.0,"swipe"),(4.4,"swipe"),(5.9,"note"),(6.8,"note"),(7.7,"note"),(10.1,"confirm"),
       (12.0,"note"),(12.35,"note"),(12.7,"note"),(13.05,"note"),(13.4,"note"),(14.2,"swipe"),
       (14.9,"thump"),(15.4,"thump"),(15.9,"thump"),(16.4,"thump"),(18.4,"swipe"),
       (19.1,"tick"),(19.4,"tick"),(19.7,"tick"),(19.8,"confirm"),(20.6,"confirm"),(21.3,"whoosh"),(21.8,"reveal")]),
"B":dict(file="ln-1x1-25s",dur=25.0,logo=22.0,root=-5, bpm=None,prog=[(0,[0,4,7]),(9,[0,4,9]),(5,[0,5,9]),(7,[-1,2,7])],
   style="pluck", # halka halka büyüme: pluck + klap, ritmik (senkoplu)
   ev=[(2.0,"swipe"),(3.0,"ring"),(3.8,"pop"),(7.0,"tick"),(7.2,"ring"),(10.1,"swipe"),(10.9,"tick"),(11.0,"ring"),
       (13.0,"tick"),(14.5,"ring"),(15.8,"note"),(16.1,"note"),(16.4,"note"),(18.9,"whoosh"),(19.1,"confirm"),(21.4,"whoosh"),(22.0,"reveal")]),
"C":dict(file="ln-4x5-15s",dur=15.0,logo=12.4,root=2,  bpm=None,prog=[(5,[0,5,9]),(0,[0,4,7]),(7,[-1,2,7]),(5,[0,5,9])],
   style="drive", # hız: dörtlük kick + 16'lık shaker + staccato arpej
   ev=[(0.3,"thump"),(1.2,"scratch"),(2.4,"swipe"),(2.7,"note"),(3.2,"note"),(3.7,"note"),(4.2,"note"),(4.6,"whoosh"),
       (6.1,"swipe"),(7.2,"swipe"),(8.0,"tick"),(8.5,"tick"),(9.0,"tick"),(9.2,"confirm"),(9.6,"swipe"),(11.4,"whoosh"),(12.4,"reveal")]),
}
def best_bpm(times,lo,hi):
    best=None
    for b in np.arange(lo,hi+.01,.5):
        g=60/b/4; e=np.mean([abs(t/g-round(t/g))*g for t in times])
        if best is None or e<best[1]: best=(b,e)
    return best
RANGE={"A":(92,112),"B":(100,120),"C":(124,140)}
def music(cfg,bpm):
    dur=cfg["dur"]; beat=60/bpm; buf=np.zeros(int(SR*dur)); root=cfg["root"]; st=cfg["style"]; nb=int(dur/beat)+1
    for b in range(nb):
        t=b*beat; bar=b//4; pos=b%4; r,ch=cfg["prog"][bar%4]
        if pos==0: put(buf,pad([hz(root,s-12) for s in ch],beat*4+.2),t,.22)
        if st=="mallet":
            if t>=beat*4 and pos in(0,2): put(buf,bass(hz(root,r-24)),t,.5); put(buf,kick(),t,.5)
            notes=[ch[0],ch[1],ch[2],ch[0]+12]
            for h in range(2):
                tt=t+h*beat/2
                if tt>=beat*1: put(buf,mar(hz(root,notes[(b*2+h)%4]),.5),tt,.30 if t>=beat*8 else .18)
            if t>=beat*12: put(buf,shaker(seed=b),t+beat/2,.09)
        elif st=="pluck":
            if t>=beat*4:
                put(buf,kick(),t,.5) if pos in(0,) else None
                if pos==2: put(buf,kick(),t+beat/2,.4)       # senkop
                if pos in(1,3): put(buf,clap(b),t,.18)
                put(buf,bass(hz(root,r-24)),t,.45) if pos in (0,2) else None
            pat=[0,2,1,2]
            put(buf,pluck(hz(root,ch[pat[pos]%3])),t,.30)
            put(buf,pluck(hz(root,ch[(pat[pos]+1)%3]+12)),t+beat*.75,.18)
        else: # drive
            put(buf,kick(),t,.55)
            put(buf,bass(hz(root,r-24),.25),t+beat/2,.38)
            for h in range(4):
                put(buf,shaker(seed=b*4+h),t+h*beat/4,.10 if h%2 else .06)
                tt=t+h*beat/4; put(buf,mar(hz(root,[ch[0],ch[2],ch[1],ch[2]+12][h]),.18,.6),tt,.26)
            if pos in(1,3): put(buf,clap(b),t,.16)
    return buf
def sfx(kind,cfg,state):
    root=cfg["root"]; n=state["n"]; state["n"]+=1
    scale=MAJ
    if kind=="pop": return mar(hz(root,scale[3]),.3,.7)
    if kind=="note":  # filmin kendi ölçeğinde yükselen notalar
        i=state["note"]; state["note"]+=1; return mar(hz(root,scale[i%5]),.35,.7)
    if kind=="ring":  # halka doğumu: o anki akor, alçak ve yumuşak
        x=np.zeros(int(SR*1.0))
        for k,s in enumerate([0,4,7]): put(x,mar(hz(root,s),.9,.5),k*.04)
        return x
    if kind=="tick": t=t_(.1); return np.sin(2*np.pi*hz(root,12)*t)*np.exp(-t/.02)*np.minimum(t/.001,1)
    if kind=="confirm": x=np.zeros(int(SR*.6)); put(x,mar(hz(root,0),.4,.6),0); put(x,mar(hz(root,7),.5,.6),.1); return x
    if kind=="thump": return kick(.4)
    if kind=="scratch": # üstü çizme: kısa alçak 'çiz'
        m=int(SR*.18); r=lp(np.random.default_rng(5).standard_normal(m),14); return r*np.exp(-np.arange(m)/(SR*.06))*3
    if kind in("whoosh","swipe"):
        d=.5 if kind=="whoosh" else .35; m=int(SR*d); r=lp(np.random.default_rng(11).standard_normal(m),40 if kind=="whoosh" else 30)
        return r*np.sin(np.pi*np.arange(m)/m)**2*3
    if kind=="reveal":
        x=np.zeros(int(SR*1.0))
        for k,s in enumerate([0,4,7,12]): put(x,mar(hz(root,s),.8,.6),k*.07)
        return x
GAIN={"pop":.5,"note":.5,"ring":.5,"tick":.55,"confirm":.5,"thump":.6,"scratch":.5,"whoosh":.45,"swipe":.38,"reveal":.7}
def build(key):
    cfg=FILMS[key]; times=[t for t,_ in cfg["ev"]]
    bpm,err=best_bpm(times,*RANGE[key]); g=60/bpm/4
    print(key,"bpm",bpm,"ort. sapma %.0f ms"%(err*1000))
    m=music(cfg,bpm); sx=np.zeros_like(m); st={"n":0,"note":0}
    for t,k in cfg["ev"]:
        ts=round(t/g)*g                       # 16'lık ızgaraya oturt
        put(sx,sfx(k,cfg,st),ts,GAIN[k])
    mix=lp(m,2)*.9+room(sx)*.9
    lt=round(cfg["logo"]/g)*g; root=cfg["root"]
    for k,s in enumerate([-12,-5,0,4,7]): put(mix,mar(hz(root,s),2.2),lt+k*.05,.28)
    put(mix,bass(hz(root,-24),1.2),lt,.55); put(mix,kick(),lt,.5)
    n=int(SR*.7); mix[-n:]*=np.linspace(1,0,n); n=int(SR*.15); mix[:n]*=np.linspace(0,1,n)
    mix=mix/(np.abs(mix).max()+1e-9)*.89
    sf.write(f"audio/{cfg['file']}.wav",mix.astype(np.float32),SR)
if __name__=="__main__":
    os.makedirs("audio",exist_ok=True)
    for k in FILMS: build(k)
