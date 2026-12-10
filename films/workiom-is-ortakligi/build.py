#!/usr/bin/env python3
"""Generates the three HyperFrames projects (ln-4x5-25s, ln-1x1-25s, ln-4x5-15s) from one template."""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GSAP = os.environ.get("GSAP_JS", "/tmp/claude-0/s/706096559607/scratchpad/hf/node_modules/gsap/dist/gsap.min.js")

PROJECTS = {
  "ln-4x5-25s": dict(W=1080, H=1350, D=25.0, sq=False, mode="25"),
  "ln-1x1-25s": dict(W=1080, H=1080, D=25.0, sq=True,  mode="25"),
  "ln-4x5-15s": dict(W=1080, H=1350, D=15.0, sq=False, mode="15"),
}

FONTS = "".join(
  f'@font-face{{font-family:"Rubik";font-weight:{w};font-display:block;src:url("assets/fonts/rubik-{w}-{s}.woff2") format("woff2");unicode-range:{r}}}\n'
  for w in (400,500,600,700,800)
  for s, r in (("latin","U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122"),
               ("latin-ext","U+0100-02BA,U+02BD-02C5,U+1E00-1EFF,U+2C60-2C7F,U+A720-A7FF")))

ICON = {
 "doc":'<path d="M7 4h7l4 4v12H7z" fill="#fff"/>',
 "user":'<circle cx="12" cy="9" r="3.4" fill="#fff"/><path d="M5.5 20c.8-4 3.3-5.6 6.5-5.6s5.7 1.6 6.5 5.6z" fill="#fff"/>',
 "spark":'<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z" fill="#fff"/>',
 "box":'<path d="M12 3l8 4v10l-8 4-8-4V7z" fill="#fff"/>',
 "shield":'<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z" fill="currentColor"/>',
 "refresh":'<path d="M12 5a7 7 0 016.6 4.7L21 9v-5l-2 2a9.5 9.5 0 00-7-3 9 9 0 109 9h-2.5A6.5 6.5 0 1112 5z" fill="#fff"/>',
 "wrench":'<path d="M14.5 3a5 5 0 00-4.6 6.9L3.5 16.3l4.2 4.2 6.4-6.4A5 5 0 0021 9.5l-3 3-3-.5-.5-3 3-3A5 5 0 0014.5 3z" fill="#fff"/>',
}
def ic(color, key, cls=""):
    return f'<i class="ic {cls}" style="background:{color}"><svg viewBox="0 0 24 24">{ICON[key]}</svg></i>'

def css(sq):
    return FONTS + """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(W)spx;height:%(H)spx;overflow:hidden;background:#FBF8F4}
#root{position:relative;width:%(W)spx;height:%(H)spx;overflow:hidden;color:#24003B;font-family:"Rubik",sans-serif;background:#FBF8F4}
.layer{position:absolute;left:0;top:0;width:100%%;height:100%%}
#bg{background:radial-gradient(560px 460px at 88%% 8%%,#E7D8FB,transparent),radial-gradient(560px 480px at 8%% 96%%,#D4F1EE,transparent),#FBF8F4}
.scene{position:absolute;left:0;top:0;width:%(W)spx;height:%(H)spx}
.tile{background:#fff;border-radius:36px;box-shadow:0 26px 60px rgba(75,20,120,.15)}
.tag{display:inline-block;font-size:28px;font-weight:700;letter-spacing:4px;color:#7A22D4;background:#EFE3FC;border-radius:30px;padding:10px 22px}
h1{font-weight:800;font-size:%(h1)spx;line-height:1.12;letter-spacing:-1px;text-align:left}
h1 b{color:#9635F0;font-weight:800}
.ln{display:block;overflow:hidden;padding:4px 0 10px}.ln>span{display:inline-block}
.abs{position:absolute}
.ic{width:68px;height:68px;border-radius:20px;display:grid;place-items:center;flex:none}.ic svg{width:36px;height:36px}
.row{display:flex;gap:22px;align-items:center;background:#F4F1F8;border-radius:24px;padding:20px 24px;margin-top:14px;position:relative}
.row b{display:block;font-size:34px;font-weight:600}.row .sub{font-size:28px;color:#5B4A6E;display:block}
.subs{position:relative;height:36px;width:480px}.subs span{position:absolute;left:0;top:0;white-space:nowrap}
.lbl{font-size:22px;font-weight:700;letter-spacing:4px;color:#6B5A80;margin:26px 0 8px}
.badge{font-weight:700;font-size:28px;color:#0B6F64;background:#D8F5F0;border-radius:40px;padding:12px 26px;display:flex;align-items:center;gap:12px;height:56px}
.badge u{width:14px;height:14px;border-radius:50%%;background:#14B8A6}
.field{background:#F4F1F8;border-radius:22px;padding:16px 24px;margin-top:18px}.field small{display:block;font-size:20px;font-weight:700;letter-spacing:3px;color:#6B5A80}.field div{font-size:31px;font-weight:600;margin-top:4px;white-space:nowrap}
.chips{display:flex;gap:10px;margin-left:auto}.chips u{width:46px;height:46px;border-radius:14px;background:#DBE7FE;display:grid;place-items:center;color:#fff;font-size:26px;font-weight:700;text-decoration:none}
.disc{position:absolute;border-radius:50%%;background:radial-gradient(circle,#EFE3FC 0 46%%,#F6EFFD 47%% 100%%)}
.core{position:absolute;width:300px;height:300px;border-radius:50%%;background:#fff;box-shadow:0 26px 60px rgba(75,20,120,.22);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;font-size:30px;font-weight:700}
.core .ic{width:64px;height:64px}
.bead{position:absolute;background:#fff;border-radius:26px;box-shadow:0 18px 40px rgba(75,20,120,.16);padding:18px 26px;display:flex;align-items:center;gap:16px;font-size:29px;font-weight:600;white-space:nowrap}
.bead i{width:42px;height:42px;border-radius:12px;flex:none}
.dot{position:absolute;width:26px;height:26px;border-radius:50%%}
.cols{position:absolute;left:70px;right:70px;bottom:90px;display:flex;gap:22px;align-items:flex-end}
.col{flex:1 1 0;min-width:0;border-radius:30px;box-shadow:0 22px 50px rgba(75,20,120,.15);padding:28px 20px;display:flex;flex-direction:column;gap:16px;background:#fff;position:relative}
.col b{font-size:30px;line-height:1.15;font-weight:700}.col .ic{width:64px;height:64px}
.col .cap{font-size:28px;font-weight:600;line-height:1.2}
.prow{display:flex;align-items:center;gap:20px;background:#F4F1F8;border-radius:22px;padding:22px 26px;margin-top:14px;font-size:29px}
.prow b{flex:1.1;font-size:31px;font-weight:600}.prow .st{position:relative;flex:1.3;height:44px}
.pill{position:absolute;left:0;top:0;font-weight:700;font-size:28px;border-radius:30px;padding:8px 20px;white-space:nowrap}
.prow .r{flex:.7;color:#5B4A6E;text-align:right}
.toast{position:absolute;left:50px;background:#fff;border-radius:30px;box-shadow:0 26px 60px rgba(75,20,120,.25);padding:26px 40px 26px 26px;display:flex;gap:26px;align-items:center}
.toast b{display:block;font-size:36px;font-weight:700}.toast .t2{font-size:30px;color:#0B6F64;font-weight:600}
.shield{width:84px;height:84px;border-radius:26px;display:grid;place-items:center;background:#D8F5F0;color:#14B8A6}.shield svg{width:46px;height:46px}
#g7{background:#24003B;color:#fff}
.lockup{position:absolute;left:0;width:100%%;text-align:center}
.lockup img{width:560px;display:block;margin:0 auto}
.prog{color:#FDBD10;font-weight:700;font-size:28px;letter-spacing:5px}
.slogan{font-size:58px;font-weight:700;line-height:1.16;margin:34px 80px 0}
.slogan .ln{text-align:center}
.url{margin-top:50px;font-size:34px;font-weight:500;color:#E6D6FA}
#strip{position:absolute;left:0;right:0;bottom:0;height:14px;display:flex}#strip s{flex:1}
#bug{position:absolute;left:70px;top:62px;height:46px}
""" % dict(W=1080, H=1080 if sq else 1350, h1=76 if sq else 84)

def html(name, P):
    W,H,D,sq,mode = P["W"],P["H"],P["D"],P["sq"],P["mode"]
    # vertical layout (4:5 vs 1:1)
    L = dict(
      q_top = 0, hl_top = 0,
      card_top = 250 if not sq else 190,
      g4_head = 110 if not sq else 60, core_cy = 760 if not sq else 600, dy = 1.0 if not sq else .8,
      col_h = [380,520,660,800] if not sq else [250,340,430,520],
      g6_head = 110 if not sq else 60, list_top = 470 if not sq else 300, toast_top = 1020 if not sq else 770)
    cy = L["core_cy"]; dy = L["dy"]
    beads = [("İK İşe Alım","#B845C4",-300,-250),("Proje Yönetimi","#0A6CF0",300,-250),("Sözleşmeler","#9635F0",-335,60),("Fatura Onayı","#1B4BA8",335,60),("Saha Operasyonu","#E4007F",0,330)]
    beads_html = ""
    for i,(n,c,dx,y) in enumerate(beads):
        beads_html += f'<div class="bead" id="b{i}" style="left:{540+dx}px;top:{cy+int(y*dy)}px"><i style="background:{c}"></i>{n}</div>'
    import math
    dots_html = ""
    for i,(n,c,dx,y) in enumerate(beads):
        a = math.atan2(y*dy, dx)
        dots_html += f'<div class="dot" id="d{i}" style="left:{540+math.cos(a)*188:.0f}px;top:{cy+math.sin(a)*188:.0f}px;background:{c}"></div>'
    cols = [("İlk Proje","#9635F0","doc",""),("Genişleme","#4E86F7","spark",""),("Yıllık Yenileme","#14B8A6","refresh",""),("Hizmetleriniz",None,None,"Gelirin Tamamı Sizde")]
    cols_html = ""
    for i,(t,c,k,cap) in enumerate(cols):
        last = i==3
        style = f'height:{L["col_h"][i]}px' + (';background:#FDBD10' if last else '')
        icon = ic(c,k) if c else ic("#24003B","wrench")
        flex = [1,1.1,1.2,1.45][i]
        style += f';flex-grow:{flex}'
        cols_html += f'<div class="col" id="c{i}" style="{style}">{icon}<b>{t}</b>' + (f'<span class="cap" id="cap">{cap}</span>' if cap else '') + '</div>'
    rows6 = [("Yeni Müşteri","Korunuyor","#D8F5F0","#0B6F64","90 Gün","Onay Bekliyor","#ECE7F3","#4D3A63"),
             ("Müşteri","Demo Planlandı","#DBE7FE","#1C47A8","Sürüyor",None,None,None),
             ("Müşteri","Teklif Aşamasında","#FFF0C2","#7A5200","Sürüyor",None,None,None)]
    p6 = ""
    for i,(a,b,bg,fg,c,b2,bg2,fg2) in enumerate(rows6):
        if b2:
            pills = f'<span class="pill" data-layout-allow-overlap id="pillA" style="background:{bg2};color:{fg2}">{b2}</span><span class="pill" data-layout-allow-overlap id="pillB" style="background:{bg};color:{fg}">{b}</span>'
        else:
            pills = f'<span class="pill" style="background:{bg};color:{fg}">{b}</span>'
        p6 += f'<div class="prow" id="pr{i}"><b>{a}</b><div class="st">{pills}</div><span class="r">{c}</span></div>'
    toast_cy_y = L["toast_top"] + 68
    body = f'''
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="{W}" data-height="{H}">
  <div id="bg" class="layer clip" data-start="0" data-duration="{D}" data-track-index="0"></div>
  <img id="bug" class="clip" src="assets/brand/workiom-logo-on-light.svg" alt="Workiom" data-start="0" data-duration="{{BUGEND}}" data-track-index="9">

  <div id="g12" class="scene clip" data-start="0" data-duration="{{G12END}}" data-track-index="1">
    <div id="q" class="abs tile" style="left:100px;top:{H//2-130}px;width:880px;padding:50px 56px;transform-origin:50% 50%">
      <span class="tag">MÜŞTERİ</span>
      <div id="qt" style="font-size:66px;font-weight:700;line-height:1.14;margin-top:22px">Yapay Zekayı İşimize Nasıl Katarız?</div>
      <div id="dots" style="display:flex;gap:12px;margin-top:32px"><u style="width:18px;height:18px;border-radius:50%;background:#9635F0"></u><u style="width:18px;height:18px;border-radius:50%;background:#9635F0"></u><u style="width:18px;height:18px;border-radius:50%;background:#9635F0"></u></div>
    </div>
    <div id="hl" data-layout-ignore data-layout-allow-overlap class="abs" style="left:80px;top:{H//2-120 + (40 if not sq else 20)}px;width:920px">
      <h1><span class="ln"><span>Cevabı İlk Toplantıda</span></span><span class="ln"><span><b id="canli" style="position:relative;display:inline-block;isolation:isolate">Canlı<i id="und" style="position:absolute;left:0;right:0;bottom:-2px;height:12px;border-radius:8px;background:#FDBD10;opacity:.0;transform-origin:0 50%;z-index:-1"></i></b> Kurun</span></span></h1>
    </div>
  </div>

  <div id="g3" class="scene clip" data-start="{{G3S}}" data-duration="{{G3D}}" data-track-index="2">
    <div id="card" class="abs tile" style="left:100px;top:{L['card_top']}px;width:880px;padding:44px;transform-origin:50% 50%">
      <div style="display:flex;justify-content:space-between;align-items:flex-start"><div><div style="font-size:46px;font-weight:700">Satın Alma Talebi</div><div style="font-size:28px;color:#5B4A6E;margin-top:6px">Toplantıda Birlikte Kuruldu</div></div><div class="badge" id="live"><u></u>Canlıda</div></div>
      <div class="field" id="field"><div id="fieldv">Yedek Parça Alımı · Üretim</div></div>
      
      <div class="row" id="r1">{ic("#9635F0","doc")}<div><b>Talep Oluşturuldu</b><span class="sub">Formdan Otomatik Kayıt</span></div></div>
      <div class="row" id="r2">{ic("#FF0073","user")}<div><b>Yönetici Onayı</b><span class="sub">Onaylandı</span></div></div>
      <div class="row" id="r3">{ic("#4E86F7","spark")}<div><b>Satın Alma Agent'ı</b><div class="subs"><span class="sub" id="s3a">3 Tedarikçiden Teklif İstedi</span><span class="sub" id="s3b" style="opacity:0">Teklifleri Takip Ediyor</span></div></div><div class="chips" id="chips"><u>✓</u><u>✓</u><u>✓</u></div></div>
      <div class="row" id="r4">{ic("#14B8A6","box")}<div><b>Sipariş Oluşturuldu</b><span class="sub">Teslimat Takibi Başladı</span></div></div>
    </div>
  </div>

  <div id="g4" class="scene clip" data-start="{{G4S}}" data-duration="{{G4D}}" data-track-index="3">
    <div class="abs" id="h4" style="left:80px;top:{L['g4_head']}px;width:920px"><h1 style="font-size:{64 if not sq else 60}px"><span class="ln"><span>Bir Departmandan</span></span><span class="ln"><span><b>Şirket Geneline</b></span></span></h1></div>
    <div class="disc" id="disc" style="left:{540-int(350*dy)}px;top:{cy-int(350*dy)}px;width:{int(700*dy)}px;height:{int(700*dy)}px"></div>
    <div class="core" id="core" style="left:390px;top:{cy-150}px">{ic("#FF0073","doc")}<span>Satın Alma</span></div>
    {dots_html}
    {beads_html}
  </div>

  <div id="g5" class="scene clip" data-start="{{G5S}}" data-duration="{{G5D}}" data-track-index="4">
    <div class="abs" id="h5" style="left:80px;top:{L['g4_head']}px;width:920px"><h1 style="font-size:{64 if not sq else 60}px"><span class="ln"><span>Her Müşteri,</span></span><span class="ln"><span><b>Büyüyen Bir İş İlişkisi</b></span></span></h1></div>
    <div class="cols" id="cols">{cols_html}</div>
  </div>

  <div id="g6" class="scene clip" data-start="{{G6S}}" data-duration="{{G6D}}" data-track-index="5">
    <div class="abs" data-layout-ignore id="h6" style="left:80px;top:{L['g6_head']}px;width:920px"><h1 style="font-size:{60 if not sq else 56}px"><span class="ln"><span>Getirdiğiniz Müşteri</span></span><span class="ln"><span><b>Sizin Adınıza Korunur</b></span></span></h1></div>
    <div id="plist" data-layout-ignore class="abs tile" style="left:100px;top:{L['list_top']}px;width:880px;padding:36px"><div style="font-size:40px;font-weight:700">Fırsatlarım</div>{p6}</div>
    <div id="toast" data-layout-ignore class="toast" style="top:{L['toast_top']}px"><div class="shield" id="shield"><svg viewBox="0 0 24 24">{ICON['shield']}</svg></div><div><b>Fırsat Kaydı Onaylandı</b><span class="t2">90 Gün Koruma</span></div></div>
  </div>

  <div id="g7" class="scene clip" data-start="{{G7S}}" data-duration="{{G7D}}" data-track-index="6" style="clip-path:circle(0px at 118px {toast_cy_y}px)">
    <div class="lockup" style="top:{H//2-250 if not sq else H//2-230}px">
      <img id="logo" src="assets/brand/workiom-logo-on-dark.svg" alt="Workiom">
      <div class="prog" id="prog" style="margin-top:46px">WORKİOM İŞ ORTAKLIĞI PROGRAMI</div>
      <div class="slogan" id="slogan"><span class="ln"><span>Yapay Zeka ve Ekipler</span></span><span class="ln"><span>Aynı Takımda, İşler Yolunda</span></span></div>
      <div class="url" id="url">workiom.com/tr/is-ortakligi</div>
    </div>
  </div>
  <div id="strip" class="clip" data-start="0" data-duration="{D}" data-track-index="10"><s style="background:#FF0073"></s><s style="background:#9635F0"></s><s style="background:#4E86F7"></s><s style="background:#FDBD10"></s></div>
</div>'''
    return body, dict(cy=cy, toast_y=toast_cy_y, col1y=H-90-L["col_h"][0]+60, H=H)

T25 = dict(
  carryA=2.4,carryB=3.0,hl=3.0,und=3.8,ex12=4.4,
  g3in=4.4,field=5.4,r=[5.9,6.8,7.7],chipsOut=8.1,chipsBack=9.0,subSwap=9.0,r4=9.5,live=10.1,dolly=11.0,
  h4=11.6,beads=[12.0,12.35,12.7,13.05,13.4],shape=14.2,
  h5=14.85,cols=[14.9,15.4,15.9,16.4],cap=17.1,ex5=18.4,
  g6in=18.4,list=[19.1,19.4,19.7],toast=19.8,shield=20.6,iris=21.3,
  logo=21.8,prog=22.0,slogan=22.2,url=22.7, colDur=.8)
T15 = dict(
  carryA=.45,carryB=1.05,hl=.9,und=1.3,ex12=2.3,
  g3in=2.3,field=2.9,r=[3.2,3.5,3.8],chipsOut=3.95,chipsBack=4.5,subSwap=99,r4=4.75,live=5.2,dolly=6.0,
  h4=6.65,beads=[6.8,7.0,7.2,7.4,7.6],shape=8.3,
  h5=8.65,cols=[8.7,8.95,9.2,9.45],cap=9.7,ex5=10.9,
  g6in=10.9,list=[11.2,11.3,11.4],toast=11.3,shield=11.7,iris=12.1,
  logo=12.4,prog=12.5,slogan=12.6,url=12.7, colDur=.55)

JS = r'''
(function(){
  const T = %(T)s, W=%(W)d, H=%(H)d, CY=%(cy)d, TY=%(toast_y)d, C1Y=%(col1y)d, SQ=%(sq)s;
  const tl = gsap.timeline({paused:true});
  const q = (s)=>gsap.utils.toArray(s);
  const dy = SQ?.8:1;
  // ---- 1 · question (visible from frame 0 so the first frame works as a cover)
  tl.fromTo("#q",{scale:.985},{scale:1,duration:.6,ease:"power2.out"},0);
  tl.fromTo("#dots u",{opacity:.35},{opacity:1,duration:.3,ease:"sine.inOut",stagger:.25,repeat:1,yoyo:true},0.3);
  // object carry: the question shrinks to the top, the answer opens below it
  tl.to("#q",{y:-(SQ?270:330),scale:.62,duration:.6,ease:"power3.inOut"},T.carryA);
  tl.to("#dots, #q .tag",{opacity:0,duration:.2,ease:"power2.out"},T.carryA);
  tl.fromTo("#hl .ln > span",{yPercent:105},{yPercent:0,duration:.7,ease:"expo.out",stagger:.12},T.hl);
  tl.fromTo("#und",{opacity:1,scaleX:0},{scaleX:1,duration:.45,ease:"power2.out"},T.und);
  tl.to("#bug",{opacity:0,duration:.3,ease:"power2.out"},T.ex12);
  tl.fromTo("#g12",{y:0},{y:-H,duration:.6,ease:"power3.inOut"},T.ex12);
  // ---- 2 · proof moment: Satın Alma Talebi
  tl.fromTo("#g3",{y:H},{y:0,duration:.6,ease:"power3.inOut"},T.g3in);
  tl.fromTo("#field",{opacity:0,y:20},{opacity:1,y:0,duration:.35,ease:"power2.out"},T.field-.15);
  tl.fromTo("#fieldv",{clipPath:"inset(0%% 100%% 0%% 0%%)"},{clipPath:"inset(0%% 0%% 0%% 0%%)",duration:.7,ease:"steps(20)"},T.field);
  ["#r1","#r2","#r3"].forEach((s,i)=>tl.fromTo(s,{opacity:0,y:36},{opacity:1,y:0,duration:.55,ease:"power4.out"},T.r[i]));
  tl.fromTo("#chips u",{x:-380,opacity:0},{x:0,opacity:1,duration:.6,ease:"power3.out",stagger:.1},T.chipsOut);
  tl.to("#chips u",{backgroundColor:"#0A7F73",duration:.3,ease:"power2.inOut",stagger:.08},T.chipsBack);
  tl.to("#s3a",{opacity:0,duration:.25,ease:"power2.out"},T.subSwap);
  tl.to("#s3b",{opacity:1,duration:.25,ease:"power2.out"},T.subSwap+.1);
  tl.fromTo("#r4",{opacity:0,y:36},{opacity:1,y:0,duration:.55,ease:"power4.out"},T.r4);
  tl.fromTo("#live",{opacity:0,scale:.7},{opacity:1,scale:1,duration:.5,ease:"expo.out"},T.live);
  // dolly-out: the card steps back and becomes one tile of the company
  tl.to("#card",{scale:.3,opacity:0,duration:.8,ease:"power3.inOut"},T.dolly);
  // ---- 3 · expansion: orbit of apps
  tl.fromTo("#core",{scale:.5,opacity:0},{scale:1,opacity:1,duration:.5,ease:"power3.out"},T.dolly+.45);
  tl.fromTo("#disc",{scale:.4,opacity:0},{scale:1,opacity:1,duration:.7,ease:"power3.out"},T.dolly+.45);
  tl.fromTo("#h4 .ln > span",{yPercent:105},{yPercent:0,duration:.6,ease:"expo.out",stagger:.1},T.h4);
  const cx=540, cyy=CY;
  for(let i=0;i<5;i++){
    tl.fromTo("#b"+i,{x:(i==2?1:i==3?-1:0)*0, opacity:0, scale:.3, left:cx, top:cyy},{opacity:1, scale:1, left:"%(blf)s"[0] ? undefined : undefined, duration:.01},T.beads[i]);
  }
  tl.fromTo("#g4",{opacity:1},{opacity:1,duration:.01},0);
  // ---- 4 · four income lines
  tl.fromTo("#h5 .ln > span",{yPercent:105},{yPercent:0,duration:.6,ease:"expo.out",stagger:.1},T.h5);
  for(let i=0;i<4;i++) tl.fromTo("#c"+i,{y:H*.4,opacity:0},{y:0,opacity:1,duration:T.colDur,ease:"sine.inOut"},T.cols[i]);
  tl.fromTo("#cap",{opacity:0,y:10},{opacity:1,y:0,duration:.4,ease:"power2.out"},T.cap);
  // ---- 5 · protected customer (parallax slide in, toast, iris out)
  tl.to("#g5 #h5",{x:-260,opacity:0,duration:.4,ease:"power3.in"},T.ex5);
  tl.to("#g5 #cols",{x:-%(W)d,duration:.7,ease:"power3.inOut"},T.ex5);
  tl.fromTo("#h6",{x:W*.4,opacity:0},{x:0,opacity:1,duration:.55,ease:"power3.out"},T.g6in+.25);
  tl.fromTo("#plist",{x:W},{x:0,duration:.7,ease:"power3.inOut"},T.g6in);
  ["#pr0","#pr1","#pr2"].forEach((s,i)=>tl.fromTo(s,{opacity:0,y:20},{opacity:1,y:0,duration:.4,ease:"power2.out"},T.list[i]));
  tl.fromTo("#toast",{x:-W*.6,opacity:0},{x:0,opacity:1,duration:.6,ease:"power2.out"},T.toast);
  tl.to("#pillA",{opacity:0,duration:.3,ease:"power2.inOut"},T.shield);
  tl.fromTo("#pillB",{opacity:0},{opacity:1,duration:.3,ease:"power2.inOut"},T.shield);
  tl.to("#shield",{backgroundColor:"#14B8A6",color:"#ffffff",duration:.4,ease:"power2.inOut"},T.shield);
  tl.fromTo("#shield",{scale:1},{scale:1.12,duration:.2,ease:"power2.out",yoyo:true,repeat:1},T.shield);
  // focal iris from the shield opens the closing frame
  tl.fromTo("#g7",{clipPath:"circle(0px at 118px "+TY+"px)"},{clipPath:"circle(1900px at 118px "+TY+"px)",duration:.8,ease:"power2.inOut"},T.iris);
  // ---- 6 · close
  tl.fromTo("#logo",{opacity:0,scale:.96},{opacity:1,scale:1,duration:.7,ease:"expo.out"},T.logo);
  tl.fromTo("#prog",{opacity:0,y:14},{opacity:1,y:0,duration:.5,ease:"power2.out"},T.prog);
  tl.fromTo("#slogan .ln > span",{yPercent:105},{yPercent:0,duration:.7,ease:"expo.out",stagger:.12},T.slogan);
  tl.fromTo("#url",{opacity:0},{opacity:1,duration:.5,ease:"power2.out"},T.url);
  tl.to({}, {duration:.01}, %(D)s-.01);
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = tl;
})();
'''

def make(name, P):
    out = os.path.join(HERE, "projects", name)
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out+"/assets/js"); 
    shutil.copytree(HERE+"/assets/fonts", out+"/assets/fonts")
    os.makedirs(out+"/assets/brand")
    for f in ("workiom-logo-on-dark.svg","workiom-logo-on-light.svg"): shutil.copy(HERE+"/assets/brand/"+f, out+"/assets/brand/"+f)
    shutil.copy(GSAP, out+"/assets/js/gsap.min.js")
    T = T25 if P["mode"]=="25" else T15
    body, g = html(name, P)
    D = P["D"]
    sub = dict(BUGEND=f'{T["ex12"]+.4:.2f}', G12END=f'{T["ex12"]+.8:.2f}',
               G3S=f'{T["g3in"]:.2f}', G3D=f'{T["dolly"]+1.0-T["g3in"]:.2f}',
               G4S=f'{T["dolly"]+.4:.2f}', G4D=f'{T["shape"]+.7-T["dolly"]-.4:.2f}',
               G5S=f'{T["shape"]-.1:.2f}', G5D=f'{T["ex5"]+.8-T["shape"]+.1:.2f}',
               G6S=f'{T["g6in"]:.2f}', G6D=f'{T["iris"]+.9-T["g6in"]:.2f}',
               G7S=f'{T["iris"]:.2f}', G7D=f'{D-T["iris"]:.2f}')
    for k,v in sub.items(): body = body.replace("{"+k+"}", v)
    page = f'''<!doctype html>
<html lang="tr"><head><meta charset="UTF-8"><meta name="viewport" content="width={P["W"]}, height={P["H"]}">
<script src="assets/js/gsap.min.js"></script>
<style>{css(P["sq"])}</style></head><body>{body}
<script>{JS_MAIN(T,P,g)}</script></body></html>'''
    open(out+"/index.html","w",encoding="utf8").write(page)
    json.dump({"$schema":"https://hyperframes.heygen.com/schema/hyperframes.json","registry":"https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry","paths":{"blocks":"compositions","components":"compositions/components","assets":"assets"}}, open(out+"/hyperframes.json","w"), indent=2)
    json.dump({"id":name,"name":name}, open(out+"/meta.json","w"))
    print("built", out)

def JS_MAIN(T,P,g):
    # bead flight is generated explicitly (positions are known at build time)
    import math
    beads = [(-300,-250),(300,-250),(-335,60),(335,60),(0,330)]
    dy = .8 if P["sq"] else 1.0
    flights=""; 
    for i,(dx,y) in enumerate(beads):
        flights += f'''
  tl.fromTo("#b{i}",{{xPercent:-50,yPercent:-50,x:{-dx},y:{-int(y*dy)},opacity:0,scale:.4}},{{xPercent:-50,yPercent:-50,x:0,y:0,opacity:1,scale:1,duration:.6,ease:"power3.inOut"}},T.beads[{i}]);
  tl.fromTo("#d{i}",{{xPercent:-50,yPercent:-50,scale:0,opacity:0}},{{xPercent:-50,yPercent:-50,scale:1,opacity:1,duration:.3,ease:"power2.out"}},T.beads[{i}]+.5);'''
    js = JS % dict(T=json.dumps(T), W=P["W"], H=P["H"], cy=g["cy"], toast_y=g["toast_y"], col1y=g["col1y"], sq=str(P["sq"]).lower(), D=P["D"], blf="")
    # replace placeholder loop with explicit flights
    start = js.index("  const cx=540")
    end = js.index("  // ---- 4 ·")
    js = js[:start] + flights + f'''
  // match-cut by shape: the orbit shrinks into the first step of the income staircase
  tl.to("#h4",{{opacity:0,duration:.2,ease:"power2.in"}},T.shape);
  tl.to("#g4",{{x:{126-540},y:{g["col1y"]-P["H"]//2},scale:.1,opacity:0,transformOrigin:"50% 50%",duration:.6,ease:"power3.in"}},T.shape);
''' + js[end:]
    return js

if __name__=="__main__":
    for n,P in PROJECTS.items():
        if len(sys.argv)>1 and n not in sys.argv[1:]: continue
        make(n,P)
