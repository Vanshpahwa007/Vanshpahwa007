import json, os, urllib.request
from datetime import datetime, timezone

USER = "Vanshpahwa007"
req = urllib.request.Request(f"https://api.github.com/users/{USER}/events/public?per_page=100")
if os.getenv("GITHUB_TOKEN"):
    req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
now = datetime.now(timezone.utc)
ages = [(now - datetime.fromisoformat(e["created_at"].replace("Z", "+00:00"))).days
        for e in json.load(urllib.request.urlopen(req)) if e["type"] == "PushEvent"]
week = sum(a < 7 for a in ages)
active = bool(ages) and min(ages) < 3
mood = "SHIPPING" if active else "RECHARGING"
color = "#3fb950" if active else "#d29922"
eyes = ('<rect x="72" y="70" width="16" height="16"/><rect x="112" y="70" width="16" height="16"/>' if active
        else '<rect x="72" y="78" width="16" height="4"/><rect x="112" y="78" width="16" height="4"/>')
bar = min(week, 10)
cells = "".join(f'<rect x="{230+i*38}" y="112" width="30" height="16" rx="3" fill="{color if i < bar else "#30363d"}"/>' for i in range(10))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 180" font-family="ui-monospace,Menlo,Consolas,monospace">
<style>.pet{{animation:bob 2s ease-in-out infinite}}.eye{{animation:blink 4s infinite;transform-origin:100px 78px}}
@keyframes bob{{50%{{transform:translateY(-7px)}}}}@keyframes blink{{95%{{transform:scaleY(.1)}}}}
@media(prefers-reduced-motion:reduce){{.pet,.eye{{animation:none}}}}</style>
<rect width="640" height="180" rx="12" fill="#0d1117"/>
<g class="pet"><rect x="96" y="28" width="8" height="18" fill="#8b949e"/><rect x="92" y="20" width="16" height="12" fill="{color}"/>
<rect x="52" y="46" width="96" height="70" rx="10" fill="#58a6ff"/><rect x="62" y="56" width="76" height="48" rx="6" fill="#0d1117"/>
<g class="eye" fill="{color}">{eyes}</g><rect x="88" y="92" width="24" height="4" fill="{color}"/>
<rect x="68" y="120" width="64" height="30" rx="6" fill="#58a6ff"/><rect x="72" y="152" width="18" height="10" fill="#8b949e"/><rect x="110" y="152" width="18" height="10" fill="#8b949e"/></g>
<text x="230" y="58" fill="#e6edf3" font-size="22" font-weight="700">BYTE · {mood}</text>
<text x="230" y="88" fill="#8b949e" font-size="14">{week} push{"" if week == 1 else "es"} in the last 7 days</text>
{cells}</svg>'''
os.makedirs("assets", exist_ok=True)
open("assets/pet.svg", "w", encoding="utf-8").write(svg)
print(mood, week)
