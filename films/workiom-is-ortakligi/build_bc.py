#!/usr/bin/env python3
"""Film B (ln-1x1-25s, Yıl Halkaları) and film C (ln-4x5-15s, Haftalar Değil Günler)."""
import json, os, shutil, math
from build import FONTS, GSAP, ICON
HERE = os.path.dirname(os.path.abspath(__file__))

BASE_CSS = FONTS + """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:__W__px;height:__H__px;overflow:hidden;background:#FBF8F4}
#root{position:relative;width:__W__px;height:__H__px;overflow:hidden;color:#24003B;font-family:"Rubik",sans-serif;background:#FBF8F4}
.layer{position:absolute;left:0;top:0;width:__W__px;height:__H__px}
#bg{background:radial-gradient(560px 460px at 88% 8%,#E7D8FB,transparent),radial-gradient(560px 480px at 8% 96%,#D4F1EE,transparent),#FBF8F4}
.abs{position:absolute}.c{text-align:center}
.tile{background:#fff;border-radius:36px;box-shadow:0 26px 60px rgba(75,20,120,.15)}
.ln{display:block;overflow:hidden;padding:4px 0 10px}.ln>span{display:inline-block}
.ic{width:68px;height:68px;border-radius:20px;display:grid;place-items:center;flex:none}.ic svg{width:36px;height:36px}
#strip{position:absolute;left:0;right:0;bottom:0;height:14px;display:flex}#strip s{flex:1}
#bug{position:absolute;left:70px;top:62px;height:46px}
.lockup{position:absolute;left:0;width:__W__px;text-align:center;color:#fff}
.lockup img{display:block;margin:0 auto}
.prog{color:#FDBD10;font-weight:700;font-size:28px;letter-spacing:5px}
.slogan{font-weight:700;line-height:1.16}.slogan .ln{text-align:center}
.url{font-weight:500;color:#E6D6FA}
"""

STRIP = '<div id="strip" class="clip" data-start="0" data-duration="__D__" data-track-index="20"><s style="background:#FF0073"></s><s style="background:#9635F0"></s><s style="background:#4E86F7"></s><s style="background:#FDBD10"></s></div>'

def lockup(top, logo_w, prog_mt, slog_fs, slog_mt, url_fs, url_mt):
    return f'''<div class="lockup" style="top:{top}px"><img id="logo" src="assets/brand/workiom-logo-on-dark.svg" alt="Workiom" style="width:{logo_w}px">
<div class="prog" id="prog" style="margin-top:{prog_mt}px">WORKİOM İŞ ORTAKLIĞI PROGRAMI</div>
<div class="slogan" id="slogan" data-layout-ignore data-layout-allow-overlap style="font-size:{slog_fs}px;margin:{slog_mt}px 60px 0"><span class="ln"><span>Yapay Zeka ve Ekipler</span></span><span class="ln"><span>Aynı Takımda, İşler Yolunda</span></span></div>
<div class="url" id="url" style="font-size:{url_fs}px;margin-top:{url_mt}px">workiom.com/tr/is-ortakligi</div></div>'''

def project(name, W, H, D, css, body, js):
    out = os.path.join(HERE, "projects", name)
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out+"/assets/js"); os.makedirs(out+"/assets/brand")
    shutil.copytree(HERE+"/assets/fonts", out+"/assets/fonts")
    for f in ("workiom-logo-on-dark.svg","workiom-logo-on-light.svg"): shutil.copy(HERE+"/assets/brand/"+f, out+"/assets/brand/"+f)
    shutil.copy(GSAP, out+"/assets/js/gsap.min.js")
    rep = lambda t: t.replace("__W__",str(W)).replace("__H__",str(H)).replace("__D__",str(D))
    page = f'''<!doctype html>
<html lang="tr"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={H}">
<script src="assets/js/gsap.min.js"></script>
<style>{rep(css)}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="{W}" data-height="{H}">
{rep(body)}
</div>
<script>{rep(js)}</script></body></html>'''
    open(out+"/index.html","w",encoding="utf8").write(page)
    json.dump({"$schema":"https://hyperframes.heygen.com/schema/hyperframes.json","registry":"https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry","paths":{"blocks":"compositions","components":"compositions/components","assets":"assets"}}, open(out+"/hyperframes.json","w"), indent=2)
    json.dump({"id":name,"name":name}, open(out+"/meta.json","w"))
    print("built", out)

# ======================================================= B · Yıl Halkaları (1:1)
def film_b():
    W=H=1080; D=25.0; CX=540; CY=600
    css = BASE_CSS + """
.disc{position:absolute;border-radius:50%;transform-origin:50% 50%}
.pill{position:absolute;background:#fff;border-radius:26px;box-shadow:0 18px 40px rgba(75,20,120,.16);padding:16px 26px;display:flex;align-items:center;gap:16px;font-size:29px;font-weight:600;white-space:nowrap}
.pill i{width:40px;height:40px;border-radius:12px;flex:none}
.lab{position:absolute;left:70px;top:58px;height:96px;width:700px;overflow:hidden}
.lab span{position:absolute;left:0;top:0;font-size:72px;font-weight:800;letter-spacing:-1px;line-height:96px;white-space:nowrap}
#yr{position:absolute;right:70px;top:66px;height:72px;width:190px;background:#fff;border-radius:36px;box-shadow:0 18px 40px rgba(75,20,120,.14);overflow:hidden}
#yr span{position:absolute;left:0;top:0;width:190px;text-align:center;font-size:40px;font-weight:700;line-height:72px}
.chip{position:absolute;background:#fff;border-radius:30px;box-shadow:0 14px 30px rgba(75,20,120,.2);padding:12px 26px;font-size:28px;font-weight:700;white-space:nowrap}
.msg{position:absolute;left:0;width:1080px;top:250px;text-align:center}
.msg h1{font-size:80px;font-weight:800;line-height:1.1;letter-spacing:-1px}.msg h1 b{color:#9635F0;font-weight:800}
"""
    L = lambda cls,x,y,html,extra="": f'<div class="{cls}" {extra} style="left:{x}px;top:{y}px;transform:translate(-50%,-50%)">{html}</div>'
    def pos(r,deg): return (CX+r*math.cos(math.radians(deg)), CY+r*math.sin(math.radians(deg)))
    def tile(id_,color,text,x,y): return f'<div class="pill" id="{id_}" style="left:{x:.0f}px;top:{y:.0f}px"><i style="background:{color}"></i>{text}</div>'
    t1=pos(190,-90); t2=pos(260,-155); t3=pos(260,-25); t4=pos(260,90); b3=pos(330,0)
    c1=pos(365,-90); c2=pos(365,30); c3=pos(365,150)
    disc=lambda id_,r,color,sh="": f'<div class="disc" id="{id_}" style="left:{CX-r}px;top:{CY-r}px;width:{2*r}px;height:{2*r}px;background:{color};{sh}"></div>'
    body = f'''
<div id="bg" class="layer clip" data-start="0" data-duration="{D}" data-track-index="0"></div>
<img id="bug" class="clip" src="assets/brand/workiom-logo-on-light.svg" alt="Workiom" data-start="0" data-duration="2.9" data-track-index="9">
<div id="stage" class="layer clip" data-start="0" data-duration="22.4" data-track-index="1">
  <div id="rings" class="abs" style="left:0;top:0;width:1080px;height:1080px;transform-origin:540px {CY}px">
    {disc("band",400,"#FDBD10")}{disc("ring3",330,"#D8F5F0")}{disc("ring2",260,"#DBE7FE")}{disc("ring1",190,"#EFE3FC")}
    <div class="disc" id="core" style="left:{CX-120}px;top:{CY-120}px;width:240px;height:240px;background:#fff;box-shadow:0 26px 60px rgba(75,20,120,.22)"></div>
    <div id="w" data-layout-ignore data-layout-allow-overlap class="abs c" style="left:0;top:{CY-90}px;width:1080px;height:180px;line-height:180px;font-size:150px;font-weight:800;letter-spacing:-2px;transform-origin:50% 50%">Müşteri<span class="per" style="color:#9635F0">.</span></div>
  </div>
  <div id="bir" class="abs c" style="left:0;top:{CY-210}px;width:1080px;font-size:60px;font-weight:600;color:#6B5A80">Bir</div>
  <div id="tease" class="abs c" style="left:0;top:{CY+110}px;width:1080px;font-size:68px;font-weight:700;color:#9635F0">Dört Gelir Kaynağı.</div>
  {tile("t1","#E4007F","Satın Alma",*t1)}
  {tile("t2","#B845C4","İK İşe Alım",*t2)}{tile("t3","#0A6CF0","Proje Yönetimi",*t3)}{tile("t4","#1B4BA8","Sözleşmeler",*t4)}
  <div id="b3" class="abs" style="left:{b3[0]-44:.0f}px;top:{b3[1]-44:.0f}px;width:88px;height:88px;border-radius:50%;background:#0A7F73;display:grid;place-items:center;box-shadow:0 14px 30px rgba(10,127,115,.35)"><svg viewBox="0 0 24 24" style="width:46px;height:46px">{ICON["refresh"]}</svg></div>
  <div class="chip" id="k1" style="left:{c1[0]:.0f}px;top:{c1[1]:.0f}px">Kurulum</div>
  <div class="chip" id="k2" style="left:{c2[0]:.0f}px;top:{c2[1]:.0f}px">Entegrasyon</div>
  <div class="chip" id="k3" style="left:{c3[0]:.0f}px;top:{c3[1]:.0f}px">Eğitim</div>
  <div class="lab" id="lab0"><span style="color:#24003B">İlk Proje</span></div>
  <div class="lab" id="lab1"><span style="color:#24003B">Genişleme</span></div>
  <div class="lab" id="lab2"><span style="color:#24003B">Yıllık Yenileme</span></div>
  <div class="lab" id="lab3"><span style="color:#24003B">Hizmetleriniz</span></div>
  <div id="pill5" class="abs" style="left:70px;top:150px;background:#FDBD10;border-radius:30px;padding:10px 26px;font-size:30px;font-weight:700;white-space:nowrap;box-shadow:0 14px 30px rgba(180,120,0,.25)">Gelirin Tamamı Sizde</div>
  <div id="yr"><span id="y1">1. Yıl</span><span id="y2">2. Yıl</span><span id="y3">3. Yıl</span><span id="y4">4. Yıl</span></div>
  <div class="msg" id="msg" data-layout-ignore data-layout-allow-overlap><h1><span class="ln"><span>Müşterilerinizin</span></span><span class="ln"><span>Yapay Zeka Dönüşümüne</span></span><span class="ln"><span><b>Liderlik Edin</b></span></span></h1></div>
</div>
<div id="g7" class="layer clip" data-start="21.3" data-duration="3.7" data-track-index="6">
  <div class="disc" id="rimY" style="left:{CX-1200}px;top:{CY-1200}px;width:2400px;height:2400px;background:#FDBD10"></div>
  <div class="disc" id="rimD" style="left:{CX-1200}px;top:{CY-1200}px;width:2400px;height:2400px;background:#24003B"></div>
  {lockup(270,500,46,56,32,34,46)}
</div>
{STRIP}'''
    js = r'''
(function(){
  const tl=gsap.timeline({paused:true});
  const q=(s)=>gsap.utils.toArray(s);
  const CY=600;
  const centered=["#t1","#t2","#t3","#t4"];
  centered.forEach(s=>tl.set(s,{xPercent:-50,yPercent:-50,opacity:0},0));
  ["#k1","#k2","#k3"].forEach(s=>tl.set(s,{xPercent:-50,yPercent:-50,opacity:0},0));
  tl.set("#b3",{opacity:0},0); tl.set("#pill5",{opacity:0},0);
  ["#ring1","#ring2","#ring3","#band","#core"].forEach(s=>tl.set(s,{opacity:0},0));
  ["#lab0 span","#lab1 span","#lab2 span","#lab3 span"].forEach(s=>tl.set(s,{yPercent:110},0));
  ["#y2","#y3","#y4"].forEach(s=>tl.set(s,{yPercent:110},0));
  tl.set("#yr",{opacity:0},0); tl.set("#msg .ln > span",{yPercent:110},0);
  const flip=(a,b,t,d,e)=>{tl.to("#y"+a,{yPercent:-110,duration:d,ease:e},t);tl.fromTo("#y"+b,{yPercent:110},{yPercent:0,duration:d,ease:e},t);};
  const lab=(a,b,t)=>{ if(a!==null) tl.to("#lab"+a+" span",{yPercent:-110,duration:.35,ease:"power2.in"},t); tl.fromTo("#lab"+b+" span",{yPercent:110},{yPercent:0,duration:.5,ease:"power3.out"},t+.15); };
  // 1 · seed (cover frame: everything legible at t=0)
  tl.fromTo("#bir, #w, #tease",{y:14},{y:0,duration:.6,ease:"circ.out",stagger:.1},0);
  tl.to("#bir, #tease, #w .per",{opacity:0,duration:.3,ease:"power2.in"},2.0);
  tl.fromTo("#core",{scale:0,opacity:0},{scale:1,opacity:1,duration:.7,ease:"circ.out"},2.1);
  tl.to("#w",{scale:.24,duration:.7,ease:"power3.inOut"},2.1);
  tl.to("#bug",{opacity:0,duration:.3,ease:"power2.out"},2.6);
  // 2 · İlk Proje
  lab(null,0,2.8);
  tl.fromTo("#yr",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.4,ease:"circ.out"},3.0);
  tl.fromTo("#ring1",{scale:.5,opacity:0},{scale:1,opacity:1,duration:1.0,ease:"sine.out"},3.0);
  tl.fromTo("#t1",{y:190,opacity:0,scale:.5},{y:0,opacity:1,scale:1,duration:.8,ease:"sine.out"},3.8);
  // tick: time-lapse into year 2
  tl.fromTo("#stage",{scale:1},{scale:1.015,duration:.18,ease:"power2.out",yoyo:true,repeat:1,transformOrigin:"50% 50%"},6.95);
  flip(1,2,7.0,.35,"circ.out");
  // 3 · Genişleme
  lab(0,1,6.9);
  tl.fromTo("#ring2",{scale:.5,opacity:0},{scale:1,opacity:1,duration:.9,ease:"power1.inOut"},7.2);
  ["#t2","#t3","#t4"].forEach((s,i)=>tl.fromTo(s,{x:-320,opacity:0},{x:0,opacity:1,duration:.7,ease:"power1.inOut"},7.7+i*.25));
  centered.forEach((s,i)=>tl.to(s,{x:90,opacity:0,duration:.4,ease:"power2.in"},10.1+i*.05));
  // 4 · Yıllık Yenileme
  lab(1,2,10.5);
  flip(2,3,10.9,.5,"expo.inOut");
  tl.fromTo("#ring3",{scale:.5,opacity:0},{scale:1,opacity:1,duration:.9,ease:"expo.inOut"},11.0);
  tl.fromTo("#b3",{scale:0,opacity:0},{scale:1,opacity:1,duration:.5,ease:"power3.out"},11.9);
  flip(3,4,13.0,.5,"expo.inOut");
  tl.fromTo("#b3",{scale:1},{scale:1.25,duration:.2,ease:"power2.out",yoyo:true,repeat:1},13.1);
  // 5 · Hizmetleriniz: the yellow band wraps every ring
  tl.fromTo("#band",{opacity:0,scale:.825},{opacity:1,scale:1,duration:.8,ease:"power3.out"},14.5);
  lab(2,3,14.9);
  tl.fromTo("#pill5",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.5,ease:"power3.out"},15.4);
  ["#k1","#k2","#k3"].forEach((s,i)=>tl.fromTo(s,{y:24,opacity:0},{y:0,opacity:1,duration:.5,ease:"power3.out"},15.8+i*.3));
  // 6 · line to horizon, then the message
  tl.to("#lab3 span",{yPercent:-110,duration:.35,ease:"power2.in"},18.7);
  tl.to("#pill5, #yr, #k1, #k2, #k3, #b3",{opacity:0,duration:.35,ease:"power2.in"},18.7);
  tl.to("#rings",{scaleY:.012,duration:.8,ease:"power3.inOut"},18.9);
  tl.fromTo("#msg .ln > span",{yPercent:110},{yPercent:0,duration:.7,ease:"power2.out",stagger:.12},19.1);
  // 7 · ring mask: yellow rim leads the night-purple ring
  tl.fromTo("#rimY",{scale:0},{scale:1,duration:.8,ease:"power2.inOut"},21.4);
  tl.fromTo("#rimD",{scale:0},{scale:1,duration:.8,ease:"power2.inOut"},21.52);
  tl.fromTo("#logo",{opacity:0,scale:.96},{opacity:1,scale:1,duration:.6,ease:"expo.out"},22.0);
  tl.fromTo("#prog",{opacity:0,y:14},{opacity:1,y:0,duration:.45,ease:"power2.out"},22.15);
  tl.fromTo("#slogan .ln > span",{yPercent:110},{yPercent:0,duration:.6,ease:"expo.out",stagger:.1},22.3);
  tl.fromTo("#url",{opacity:0},{opacity:1,duration:.4,ease:"power2.out"},22.6);
  tl.to({}, {duration:.01}, 24.99);
  window.__timelines=window.__timelines||{}; window.__timelines["main"]=tl;
})();
'''
    project("ln-1x1-25s", W,H,D, css, body, js)

# ======================================================= C · Haftalar Değil, Günler (4:5)
def film_c():
    W,H,D=1080,1350,15.0
    css = BASE_CSS + """
.step{position:absolute;left:100px;width:880px;height:150px;border-radius:30px;background:#fff;box-shadow:0 22px 50px rgba(75,20,120,.14);display:flex;align-items:center;gap:26px;padding:0 34px}
.step .n{width:76px;height:76px;border-radius:50%;display:grid;place-items:center;color:#fff;font-size:42px;font-weight:800;flex:none}
.step b{font-size:40px;font-weight:700;line-height:1.1}
.row{display:flex;align-items:center;gap:22px;background:#F4F1F8;border-radius:24px;padding:20px 24px;margin-top:14px}
.row b{flex:1;font-size:32px;font-weight:600}.ok{width:52px;height:52px;border-radius:50%;background:#0A7F73;display:grid;place-items:center;color:#fff;font-size:30px;font-weight:800;flex:none}
.cust{position:absolute;top:640px;width:420px;height:340px;padding:34px;border-radius:36px}
.cust b{display:block;font-size:38px;font-weight:700}.cust s{display:block;height:26px;border-radius:13px;background:#EFE3FC;margin-top:18px;text-decoration:none}
.duo{position:absolute;width:104px;height:104px;border-radius:50%;background:#4E86F7;display:grid;place-items:center;box-shadow:0 16px 36px rgba(40,80,200,.35)}
.band{position:absolute;left:0;width:1080px;height:450px}
.blob{position:absolute;width:2000px;height:2000px;border-radius:50%;background:#24003B}
"""
    steps=[("#9635F0","Başvurun"),("#4E86F7","Görüşme ve Sözleşme"),("#FF0073","Onboarding ve Sertifika"),("#8A6100","İlk Proje")]
    steps_html="".join(f'<div class="step" id="s{i}" style="top:{340+i*168}px"><span class="n" id="n{i}" style="background:{c}">{i+1}</span><b>{t}</b></div>' for i,(c,t) in enumerate(steps))
    duo='<svg viewBox="0 0 24 24" style="width:58px;height:58px"><circle cx="8.5" cy="8" r="3" fill="#fff"/><circle cx="16" cy="9" r="2.6" fill="#fff" opacity=".9"/><path d="M2.5 19c.6-3.6 2.8-5 6-5s5.4 1.4 6 5z" fill="#fff"/><path d="M14.5 14.6c.5-.1 1-.1 1.5-.1 2.8 0 4.6 1.2 5.3 4.5h-5.4c-.2-1.9-.8-3.3-1.4-4.4z" fill="#fff" opacity=".9"/></svg>'
    body=f'''
<div id="bg" class="layer clip" data-start="0" data-duration="{D}" data-track-index="0"></div>
<img id="bug" class="clip" src="assets/brand/workiom-logo-on-light.svg" alt="Workiom" data-start="0" data-duration="2.3" data-track-index="9">
<div id="g1" class="layer clip" data-start="0" data-duration="2.7" data-track-index="1">
  <div id="wk" class="abs c" style="left:0;top:330px;width:1080px;font-size:150px;font-weight:800;color:#6B5A80;letter-spacing:-2px;line-height:170px">Haftalar<i id="strike" style="position:absolute;left:190px;top:80px;width:700px;height:16px;border-radius:8px;background:#FF0073;transform-origin:0 50%"></i></div>
  <div id="dg" class="abs c" style="left:0;top:540px;width:1080px;font-size:100px;font-weight:700;line-height:120px">Değil,</div>
  <div id="gn" class="abs c" style="left:0;top:660px;width:1080px;font-size:210px;font-weight:800;color:#9635F0;letter-spacing:-4px;line-height:240px">Günler.</div>
</div>
<div id="g2" class="layer clip" data-start="2.2" data-duration="4.4" data-track-index="2">
  <div class="abs" style="left:56px;top:415px;width:8px;height:{3*168}px;border-radius:4px;background:#E3D3F7"></div>
  {steps_html}
  <div id="trail" class="abs" style="left:50px;top:300px;width:20px;height:300px;border-radius:10px;background:linear-gradient(to bottom,rgba(150,53,240,0),#9635F0);transform-origin:50% 100%"></div>
  <div id="tok" class="abs" style="left:40px;top:393px;width:48px;height:48px;border-radius:50%;background:#9635F0;box-shadow:0 8px 20px rgba(150,53,240,.5)"></div>
</div>
<div id="g3" class="layer clip" data-start="6.55" data-duration="3.05" data-track-index="3">
  <div class="abs" id="h3" style="left:80px;top:150px;width:920px"><h1 style="font-size:88px;font-weight:800;line-height:1.1;letter-spacing:-1px"><span class="ln"><span>Günler İçinde</span></span><span class="ln"><span><b style="color:#9635F0">Canlıda</b></span></span></h1></div>
  <div id="card" class="abs tile" style="left:100px;top:470px;width:880px;padding:40px;transform-origin:50% 0">
    <div style="display:flex;justify-content:space-between;align-items:center"><div style="font-size:48px;font-weight:700">İlk Proje</div><div id="live" style="font-weight:700;font-size:30px;color:#0B6F64;background:#D8F5F0;border-radius:40px;padding:12px 26px;display:flex;align-items:center;gap:12px;height:58px"><u style="width:14px;height:14px;border-radius:50%;background:#14B8A6"></u>Canlıda</div></div>
    <div class="row r" style="margin-top:26px"><b>Satın Alma Talebi</b><span class="ok k">✓</span></div>
    <div class="row r"><b>Yönetici Onayı</b><span class="ok k">✓</span></div>
    <div class="row r"><b>Sipariş Oluşturuldu</b><span class="ok k">✓</span></div>
  </div>
</div>
<div id="g4" class="layer clip" data-start="9.6" data-duration="2.7" data-track-index="4">
  <div class="abs" id="h4" style="left:80px;top:170px;width:920px"><h1 style="font-size:92px;font-weight:800;line-height:1.1;letter-spacing:-1px"><span class="ln"><span>Workiom Ekibi</span></span><span class="ln"><span><b style="color:#9635F0">Yanınızda</b></span></span></h1></div>
  <div id="u1" class="cust tile" style="left:100px"><b>Müşteri 1</b><s style="width:72%"></s><s style="width:90%"></s><s style="width:54%"></s></div>
  <div id="u2" class="cust tile" style="left:560px"><b>Müşteri 2</b><s style="width:60%"></s><s style="width:88%"></s><s style="width:70%"></s></div>
  <div id="d1" class="duo" style="left:420px;top:590px">{duo}</div>
  <div id="d2" class="duo" style="left:880px;top:590px">{duo}</div>
</div>
<div id="g5" class="layer clip" data-start="11.3" data-duration="3.7" data-track-index="5">
  <div id="g5bg" class="layer" style="background:#24003B;opacity:0"></div>
  <div class="blob" id="o1" style="left:{230-1000}px;top:{1000-1000}px"></div>
  <div class="blob" id="o2" style="left:{850-1000}px;top:{1100-1000}px"></div>
  <div class="blob" id="o3" style="left:{540-1000}px;top:{1300-1000}px"></div>
  {lockup(480,560,46,58,34,34,50)}
</div>
<div id="bandA" class="band clip" data-start="6.1" data-duration="1.1" data-track-index="7" style="top:0;background:#9635F0"></div>
<div id="bandB" class="band clip" data-start="6.1" data-duration="1.1" data-track-index="7" style="top:450px;background:#4E86F7"></div>
<div id="bandC" class="band clip" data-start="6.1" data-duration="1.1" data-track-index="7" style="top:900px;background:#0A7F73"></div>
{STRIP}'''
    js = r'''
(function(){
  const tl=gsap.timeline({paused:true}); const W=1080;
  // 1 · hook (every word legible at t=0 for the cover)
  tl.fromTo("#wk,#dg,#gn",{y:22},{y:0,duration:.35,ease:"power4.out",stagger:.08},0);
  tl.fromTo("#strike",{scaleX:0},{scaleX:1,duration:.4,ease:"power3.out"},.7);
  tl.to("#wk",{opacity:.55,duration:.3,ease:"power2.out"},1.1);
  tl.to("#bug",{opacity:0,duration:.25},2.0);
  // whip pan to the steps
  tl.fromTo("#g1",{x:0,filter:"blur(0px)"},{x:-W,filter:"blur(26px)",duration:.5,ease:"power4.in"},2.0);
  tl.fromTo("#g2",{x:W,filter:"blur(26px)"},{x:0,filter:"blur(0px)",duration:.5,ease:"power4.out"},2.2);
  // 2 · express line
  for(let i=0;i<4;i++) tl.fromTo("#s"+i,{x:90,opacity:0},{x:0,opacity:1,duration:.4,ease:"circ.out"},2.9+i*.35);
  tl.fromTo("#tok",{opacity:0,scale:.4},{opacity:1,scale:1,duration:.25,ease:"power2.out"},3.9);
  tl.fromTo("#trail",{opacity:0,scaleY:0},{opacity:1,scaleY:1,duration:.3,ease:"power4.in"},4.0);
  tl.to("#tok",{y:2*168,duration:.7,ease:"power4.in"},4.1);
  tl.to("#trail",{y:2*168,duration:.7,ease:"power4.in"},4.1);
  [4.3,4.5,4.7].forEach((t,i)=>tl.to("#n"+i,{backgroundColor:"#0A7F73",duration:.2,ease:"power2.out"},t));
  tl.to("#tok",{y:3*168,duration:.5,ease:"expo.out"},4.8);
  tl.to("#trail",{y:3*168,opacity:0,scaleY:.2,duration:.5,ease:"expo.out"},4.8);
  tl.to("#n3",{backgroundColor:"#0A7F73",duration:.25,ease:"power2.out"},5.3);
  tl.fromTo("#s3",{scale:1},{scale:1.03,duration:.3,ease:"power2.out"},5.3);
  tl.to("#tok",{backgroundColor:"#0A7F73",duration:.25},5.3);
  // split-stack cover
  [["#bandA",-W],["#bandB",W],["#bandC",-W]].forEach(([s,x],i)=>{
    tl.fromTo(s,{x:x},{x:0,duration:.35,ease:"power3.out"},6.15+i*.07);
    tl.to(s,{x:-x,duration:.4,ease:"power3.in"},6.62+i*.07);
  });
  // 3 · live (push-in, then a held frame on "Canlıda")
  tl.fromTo("#h3 .ln > span",{yPercent:110},{yPercent:0,duration:.6,ease:"expo.out",stagger:.1},6.8);
  tl.fromTo("#card",{scaleY:.7,opacity:0},{scaleY:1,opacity:1,duration:.6,ease:"expo.out"},6.8);
  tl.fromTo("#g3 .r",{opacity:0,y:20},{opacity:1,y:0,duration:.35,ease:"circ.out",stagger:.15},7.1);
  tl.fromTo("#g3 .k",{scale:0},{scale:1,duration:.3,ease:"power3.out",stagger:.15},7.4);
  tl.fromTo("#live",{opacity:0,scale:.7},{opacity:1,scale:1,duration:.4,ease:"expo.out"},7.9);
  tl.fromTo("#card",{scale:1},{scale:1.04,duration:1.3,ease:"sine.inOut"},6.7);
  // 4 · beside you (hard cut on the downbeat)
  tl.fromTo("#h4 .ln > span",{yPercent:110},{yPercent:0,duration:.5,ease:"sine.inOut",stagger:.1},9.7);
  tl.fromTo("#u1",{x:W},{x:0,duration:.6,ease:"sine.inOut"},9.8);
  tl.fromTo("#u2",{x:W},{x:0,duration:.6,ease:"sine.inOut"},9.95);
  tl.fromTo("#d1",{scale:0},{scale:1,duration:.4,ease:"power3.out"},10.5);
  tl.fromTo("#d2",{scale:0},{scale:1,duration:.4,ease:"power3.out"},10.75);
  // ink bleed to the closing frame
  ["#o1","#o2","#o3"].forEach((s,i)=>tl.fromTo(s,{scale:0},{scale:1,duration:.9,ease:"sine.inOut"},11.4+i*.12));
  tl.to("#g5bg",{opacity:1,duration:.1},12.3);
  tl.fromTo("#logo",{opacity:0,scale:.96},{opacity:1,scale:1,duration:.6,ease:"power3.out"},12.4);
  tl.fromTo("#prog",{opacity:0,y:14},{opacity:1,y:0,duration:.45,ease:"power2.out"},12.55);
  tl.fromTo("#slogan .ln > span",{yPercent:110},{yPercent:0,duration:.6,ease:"expo.out",stagger:.1},12.7);
  tl.fromTo("#url",{opacity:0},{opacity:1,duration:.4,ease:"power2.out"},12.9);
  tl.to({}, {duration:.01}, 14.99);
  window.__timelines=window.__timelines||{}; window.__timelines["main"]=tl;
})();
'''
    project("ln-4x5-15s", W,H,D, css, body, js)

if __name__=="__main__":
    film_b(); film_c()
