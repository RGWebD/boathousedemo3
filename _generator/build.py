import os,json,shutil,html,re
from data import *
OUT=os.path.join(os.path.dirname(__file__),'..','site')
E=html.escape
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Serif+Display:ital@0;1&family=IBM+Plex+Mono:wght@500;600&family=Outfit:wght@400;500;600&display=swap" rel="stylesheet">'
M,J=LOC['melbourne'],LOC['jacksonville']
AREAS_D=[dict(loc=a[0],slug=a[1],town=a[2],dist=a[3],water=a[4],body=a[5],svc=a[6]) for a in AREAS]
SV={s['slug']:s for s in SERVICES}
def buoy(s): return f'<span class="buoy {"g" if s["c"]=="g" else ""}" aria-hidden="true">{s["n"]}</span>'
def biz_ld(l):
    return {"@type":"AutomotiveBusiness" if False else "Store","additionalType":"https://schema.org/MarineStore" ,"@id":BASE+f"locations/{l['slug']}.html#store","name":f"{NAME} — {l['city']}","url":BASE+f"locations/{l['slug']}.html","telephone":l['phone'],"email":EMAIL,
     "address":{"@type":"PostalAddress","streetAddress":l['street'],"addressLocality":l['city'],"addressRegion":"FL","postalCode":l['zip'],"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":l['lat'],"longitude":l['lng']},
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"08:30","closes":"17:30"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"09:00","closes":"17:00"}],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":l['rating'],"reviewCount":l['count']},"image":BASE+"img/store-aisle.webp","logo":BASE+"img/icon-512.png"}
def head(title,desc,path,ld,R):
    lds=''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{BASE}{path}"><meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0c2340"><link rel="icon" href="{R}favicon.png"><link rel="apple-touch-icon" href="{R}img/icon-180.png">{FONTS}<link rel="stylesheet" href="{R}styles.css">{lds}</head><body>'''
def nav(R):
    dd=''.join(f'<a href="{R}services/{s["slug"]}.html">{buoy(s)}{E(s["title"])}</a>' for s in SERVICES)
    mn=''.join(f'<a href="{R}services/{s["slug"]}.html">— {E(s["title"])}</a>' for s in SERVICES)
    return f'''<div class="prog" aria-hidden="true"></div><a class="sr" href="#main">Skip to content</a><header class="hdr"><div class="wrap"><a class="brand" href="{R}index.html" aria-label="{NAME} home"><img src="{R}img/logo-light.png" alt="" width="96" height="30"><span><b>Boathouse</b><small>Discount Marine</small></span></a>
<nav class="nav" aria-label="Main"><div class="dd"><button aria-expanded="false" aria-haspopup="true">Services ▾</button><div class="ddp"><a href="{R}services.html"><span class="buoy g" aria-hidden="true">⚓</span><b>All services</b></a>{dd}</div></div><a href="{R}locations/melbourne.html">Melbourne</a><a href="{R}locations/jacksonville.html">Jacksonville</a><a href="{R}gallery.html">Gallery</a><a href="{R}about.html">About</a><a href="{R}contact.html">Contact</a></nav>
<div class="hcta"><a class="btn brass sm" href="tel:{M['tel']}">MLB {M['phone']}</a><a class="btn ghost sm" href="tel:{J['tel']}">JAX {J['phone']}</a></div><button class="burger" aria-expanded="false" aria-controls="mnav">Menu</button></div>
<nav class="mnav" id="mnav" hidden aria-label="Mobile"><a href="{R}index.html">Home</a><a href="{R}services.html">Services</a>{mn}<a href="{R}locations/melbourne.html">Melbourne store</a><a href="{R}locations/jacksonville.html">Jacksonville store</a><a href="{R}gallery.html">Gallery</a><a href="{R}about.html">About</a><a href="{R}contact.html">Contact</a></nav></header><main id="main">'''
def foot(R,extra_js=''):
    sv=''.join(f'<a href="{R}services/{s["slug"]}.html">{E(s["title"])}</a>' for s in SERVICES)
    ar=''.join(f'<a href="{R}areas/{a["slug"]}.html">{E(a["town"])}</a>' for a in AREAS_D)
    return f'''</main><footer class="foot"><div class="wrap"><div><img src="{R}img/logo-light.png" alt="{NAME}" width="180" height="57" style="width:180px"><p>Florida's one-stop shop for marine supplies, OEM parts, trailers and certified service. Two locations — same great prices.</p><p><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:+13213021114">Direct: {DIRECT}</a></p></div>
<div><h4>Melbourne</h4><p>{M['street']}<br>Melbourne, FL {M['zip']}</p><a href="tel:{M['tel']}">{M['phone']}</a><h4 style="margin-top:16px">Jacksonville</h4><p>{J['street']}<br>Jacksonville, FL {J['zip']}</p><a href="tel:{J['tel']}">{J['phone']}</a><p class="mono" style="margin-top:12px">Mon–Sat 8:30–5:30 · Sun 9–5</p></div>
<div><h4>Services</h4>{sv}</div><div><h4>Areas</h4>{ar}<h4 style="margin-top:16px">More</h4><a href="{R}gallery.html">Gallery</a><a href="{R}about.html">About</a><a href="{R}contact.html">Contact</a></div>
<p class="legal">© 2026 {NAME}. All rights reserved. · <span aria-hidden="true">Psst — type “ahoy”.</span></p></div></footer>
<div class="mbar"><a class="btn brass sm" href="tel:{M['tel']}">Call Melbourne</a><a class="btn ghost sm" href="tel:{J['tel']}">Call Jacksonville</a></div><script src="{R}script.js" defer></script>{extra_js}</body></html>'''
WAVES='<svg class="waves" viewBox="0 0 2880 70" preserveAspectRatio="none" aria-hidden="true"><g class="wv1"><path d="M0 40c240-40 480 40 720 0s480-40 720 0 480 40 720 0 480-40 720 0v30H0z"/></g></svg>'
def phero(R,crumbs,kick,title,sub,flag_b,flag_s,ctas=None):
    cr=' / '.join(f'<a href="{R}{h}">{E(t)}</a>' if h else E(t) for t,h in crumbs)
    c=ctas or f'<a class="btn brass" href="tel:{M["tel"]}">Call Melbourne</a><a class="btn ghost" href="tel:{J["tel"]}">Call Jacksonville</a>'
    return f'<section class="phero chart"><div class="wrap"><div><p class="crumbs">{cr}</p><p class="eyebrow">{E(kick)}</p><h1 class="h1">{title}</h1><p class="lead">{sub}</p><div class="ctas">{c}</div></div><div class="flag" aria-hidden="true"><div><small>{E(flag_s)}</small><b>{E(flag_b)}</b><small>Boathouse</small></div></div></div>{WAVES}</section>'
def cta(R,title,sub,word="CAST OFF"):
    return f'<section class="cta chart"><div class="ghostword" aria-hidden="true">{word}</div><div class="wrap"><p class="eyebrow" style="justify-content:center">Cast off</p><h2>{title}</h2><p>{sub}</p><div class="ctas"><a class="btn brass" href="tel:{M["tel"]}">Melbourne {M["phone"]}</a><a class="btn ghost" href="tel:{J["tel"]}">Jacksonville {J["phone"]}</a></div></div></section>'
def sh(k,t,p='',dark=False): return f'<div class="sh" data-r><p class="eyebrow">{E(k)}</p><h2>{t}</h2>{f"<p>{p}</p>" if p else ""}</div>'
def entries(revs):
    return '<div class="log">'+''.join(f'<article class="entry" data-r><div class="meta"><span>Log · {LOC[l]["city"]}</span><span class="stars" aria-label="5 out of 5 stars">★★★★★</span></div><blockquote>“{E(t)}”</blockquote><cite>{E(n)} · Google review</cite></article>' for n,l,t in revs)+'</div>'
def tide():
    rows=''.join(f'<tr data-d="{(i+1)%7}"><td>{d}</td><td>{h}</td></tr>' for i,(d,h) in enumerate(HOURS))
    return f'<div class="tide"><div class="th"><span class="mono">Tide board · store hours</span><span data-status><span class="dot"></span> <span>Hours</span></span></div><table><tbody>{rows}</tbody></table><p class="mono" style="padding:10px 20px;margin:0;color:#5b6b7c">Both stores · Service dept. by appointment, Mon–Fri</p></div>'
def odo(v):
    out=''
    for ch in str(v):
        if ch.isdigit(): out+=f'<span class="odo" data-d="{ch}" aria-hidden="true"><span>0<br>1<br>2<br>3<br>4<br>5<br>6<br>7<br>8<br>9</span></span>'
        else: out+=f'<span aria-hidden="true">{ch}</span>'
    return out+f'<span class="sr">{v}</span>'
def loccard(l,R):
    return f'''<article class="loc" data-r><div class="top"><p class="mono" style="color:var(--brass);margin:0">Port of call · {l['short']}</p><h3>{l['city']}</h3></div><iframe title="Map to the {l['city']} store" loading="lazy" src="https://maps.google.com/maps?q={l['lat']},{l['lng']}&z=15&output=embed"></iframe><div class="bd"><p><b>{l['street']}</b><br>{l['city']}, FL {l['zip']}</p><p><a href="tel:{l['tel']}">{l['phone']}</a></p><p class="mono">★ {l['rating']} · {l['count']} Google reviews</p><p>{E(l['blurb'])}</p></div><div class="acts"><a class="btn navy sm" href="tel:{l['tel']}">Call</a><a class="btn out sm" href="{l['dir']}" target="_blank" rel="noopener">Directions</a><a class="btn out sm" href="{R}locations/{l['slug']}.html">Store page</a></div></article>'''
def svcards(R,slugs=None,cls='g4'):
    ss=[SV[s] for s in slugs] if slugs else SERVICES
    return f'<div class="grid {cls}">'+''.join(f'<a class="card" data-r href="{R}services/{s["slug"]}.html">{buoy(s)}<h3>{E(s["title"])}</h3><p>{E(s["short"])}</p><span class="go">MARKER {s["n"]} ▸</span></a>' for s in ss)+'</div>'
def bc(items): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+p} for i,(n,p) in enumerate(items)]}
def write(path,s):
    fp=os.path.join(OUT,path);os.makedirs(os.path.dirname(fp),exist_ok=True);open(fp,'w').write(s)
PAGES=[]
def page(path,title,desc,body,ld=(),js=''):
    R='../'*path.count('/');PAGES.append((path,title,desc))
    write(path,head(title,desc,path,ld,R)+nav(R)+body(R)+foot(R,js))
exec(open(os.path.join(os.path.dirname(__file__),'pages.py')).read())
