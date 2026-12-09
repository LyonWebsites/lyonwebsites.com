import json, html, sys
sys.path.insert(0,'_tools')
from batch_2026_12_09 import P
FOOT_T='\n\n---\nDon\'t want emails like this? Just reply "no thanks" and I won\'t contact you again.\nLyon Websites · 3540 NW 56th St, Unit 205, Oklahoma City, OK 73112'
out=[]
for p in P:
    demo=f"https://lyonwebsites.com/demo/{p['slug']}/"
    n=p['name']
    t=(f"Hi there,\n\nI came across {n} and saw {p['hook']}, but I couldn't find a full website for the business. "
       f"So I built you a free demo to show what one could look like:\n\n{demo}\n\n"
       "I build websites for Oklahoma City small businesses: fixed prices starting at $399 (or $0 down at $99/month), "
       "built to look great on phones, and live in about a week. You can see the packages at https://lyonwebsites.com\n\n"
       "If you like the demo, just reply and I'll send you a free quote. No pressure either way.\n\n"
       "Thanks,\nWilliam\nLyon Websites\n(405) 540-6408 (call or text)"+FOOT_T)
    e=html.escape
    h=(f'<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5">Hi there,<br><br>'
       f"I came across {e(n)} and saw {e(p['hook'])}, but I couldn't find a full website for the business. "
       f'So I built you a free demo to show what one could look like:<br><br><a href="{demo}"><b>See your demo website</b></a><br><a href="{demo}">{demo}</a><br><br>'
       'I build websites for Oklahoma City small businesses: fixed prices starting at $399 (or $0 down at $99/month), '
       'built to look great on phones, and live in about a week. You can see the packages at <a href="https://lyonwebsites.com">lyonwebsites.com</a>.<br><br>'
       "If you like the demo, just reply and I'll send you a free quote. No pressure either way.<br><br>"
       'Thanks,<br>William<br>Lyon Websites<br>(405) 540-6408 (call or text)<br><br>'
       '<span style="color:#777;font-size:12px">---<br>Don\'t want emails like this? Just reply "no thanks" and I won\'t contact you again.<br>Lyon Websites · 3540 NW 56th St, Unit 205, Oklahoma City, OK 73112</span></div>')
    out.append({"from":"William at Lyon Websites <william@lyonwebsites.com>","replyTo":["lyonwebsites4you@gmail.com"],"to":[p['email']],
      "subject":f"A free demo website for {n}","text":t,"html":h,
      "headers":{"List-Unsubscribe":"<mailto:lyonwebsites4you@gmail.com?subject=unsubscribe>"},"tags":[{"name":"campaign","value":"okc-2026-12-09"}]})
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
print(len(out))
