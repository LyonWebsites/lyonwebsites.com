import sys, json, os, html
cfg=json.load(open(sys.argv[1])); out=sys.argv[2]
e=lambda s: html.escape(s)
tel=''.join(c for c in cfg['phone'] if c.isdigit())
svc=''.join(f'<div class="s"><h3>{e(n)}</h3><p>{e(d)}</p></div>' for n,d in cfg['services'])
hrs=''.join(f'<li><span>{e(d)}</span><span>{e(h)}</span></li>' for d,h in cfg['hours'])
street=cfg['address'][:1].isdigit()
maps='https://www.google.com/maps/search/?api=1&query='+cfg['address'].replace(' ','+')
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(cfg['name'])} | {e(cfg['tagline'])}</title><meta name="robots" content="noindex">
<style>
:root{{--a:{cfg['accent']};--bg:#0d0d0f;--p:#17171b;--t:#f3f1ec;--m:#a9a6a0}}
*{{box-sizing:border-box;margin:0}}body{{font:16px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--t)}}
a{{color:inherit}}.w{{max-width:1080px;margin:auto;padding:0 22px}}
.bar{{background:var(--a);color:#111;text-align:center;font:600 13px system-ui;padding:8px}}
header{{display:flex;justify-content:space-between;align-items:center;padding:18px 0}}
.logo{{font:800 22px Georgia,serif;letter-spacing:.02em}}.logo span{{color:var(--a)}}
.btn{{display:inline-block;white-space:nowrap;background:var(--a);color:#111;font-weight:700;padding:14px 26px;border-radius:999px;text-decoration:none}}
.btn.o{{background:none;color:var(--t);border:1px solid #444}}
.hero{{padding:80px 0 70px;background:radial-gradient(ellipse at 70% 0,color-mix(in srgb,var(--a) 30%,transparent),transparent 60%)}}
.hero h1{{font:800 clamp(38px,7vw,68px)/1.05 Georgia,serif;max-width:14ch}}.hero p{{color:var(--m);font-size:19px;margin:18px 0 30px;max-width:46ch}}
.cta{{display:flex;gap:12px;flex-wrap:wrap}}.stars{{margin-top:26px;color:var(--a);font-weight:700}}
section{{padding:64px 0}}h2{{font:800 34px Georgia,serif;margin-bottom:26px}}
.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}}
.s{{background:var(--p);border:1px solid #26262c;border-radius:18px;padding:24px}}.s h3{{color:var(--a);font-size:19px}}.s p{{color:var(--m)}}
.info{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px}}
ul{{list-style:none;padding:0}}li{{display:flex;justify-content:space-between;border-bottom:1px solid #26262c;padding:9px 0}}
blockquote{{background:var(--p);border-left:3px solid var(--a);padding:18px 22px;border-radius:12px;color:var(--m)}}
footer{{padding:34px 0;color:var(--m);font-size:14px;text-align:center}}
.logo{{min-width:0}}@media(max-width:480px){{header .btn{{padding:10px 14px;font-size:14px}}.logo{{font-size:18px}}}}
.call{{position:fixed;bottom:16px;right:16px;box-shadow:0 10px 30px rgba(0,0,0,.5)}}
</style></head><body>
<div class="bar">Demo website made for {e(cfg['name'])} by Lyon Websites · <a href="https://lyonwebsites.com/#pricing">Make it yours</a></div>
<div class="w"><header><div class="logo">{cfg['logo']}</div><a class="btn" href="tel:{tel}">Call {e(cfg['phone'])}</a></header></div>
<div class="hero"><div class="w"><h1>{e(cfg['headline'])}</h1><p>{e(cfg['sub'])}</p>
<div class="cta"><a class="btn" href="tel:{tel}">{e(cfg['cta'])}</a>{'' if not street else f'<a class="btn o" href="{maps}">Get directions</a>'}</div>
{('<div class="stars">'+('' if cfg.get('nostars') else '★★★★★ ')+e(cfg['rating'])+'</div>') if cfg.get('rating') else ''}</div></div>
<section><div class="w"><h2>{e(cfg['svc_title'])}</h2><div class="g">{svc}</div></div></section>
<section><div class="w info"><div><h2>{e(cfg.get('visit_title','Visit us'))}</h2><p>{e(cfg['address'])}</p>{'' if not street else f'<p style="margin:14px 0"><a class="btn o" href="{maps}">Open in Google Maps</a></p>'}{('<blockquote>'+e(cfg['quote'])+'</blockquote>') if cfg.get('quote') else ''}</div>
<div><h2>Hours</h2><ul>{hrs}</ul></div></div></section>
<footer>© 2026 {e(cfg['name'])} · {e(cfg['address'])} · <a href="tel:{tel}">{e(cfg['phone'])}</a></footer>
<a class="btn call" href="tel:{tel}">📞 Call now</a>
</body></html>'''
os.makedirs(out,exist_ok=True); open(os.path.join(out,'index.html'),'w').write(page)
