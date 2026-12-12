import base64, datetime, html, json, pathlib, re, urllib.request
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
now = datetime.datetime.now(ZoneInfo("Asia/Kolkata"))
url = "https://api.open-meteo.com/v1/forecast?latitude=19.076&longitude=72.8777&current=temperature_2m,weather_code,cloud_cover&daily=sunrise,sunset&timezone=Asia%2FKolkata&forecast_days=1"
req = urllib.request.Request(url, headers={"User-Agent": "VanshProfile/1.0"})
with urllib.request.urlopen(req, timeout=20) as response:
    data = json.load(response)
current = data["current"]
rise = datetime.datetime.fromisoformat(data["daily"]["sunrise"][0]).replace(tzinfo=now.tzinfo)
setting = datetime.datetime.fromisoformat(data["daily"]["sunset"][0]).replace(tzinfo=now.tzinfo)
night = not rise <= now < setting
slot = int(now.timestamp()) // 600
scene = "coast" if slot % 2 else "mountain"
source = (ROOT / "scenery" / (scene + ".svg")).read_text(encoding="utf-8")
encoded = re.search(r"base64,([^\"]+)", source).group(1)
height = 333 if scene == "coast" else 500
code = current["weather_code"]
condition = "Clear" if code == 0 else "Partly cloudy" if code <= 3 else "Cloudy / fog" if code <= 48 else "Rain" if code <= 67 else "Snow" if code <= 77 else "Showers" if code <= 82 else "Storm"
cloud = min(.5, max(0, current["cloud_cover"] / 200))
projects = ["BareMetalOs · ARM64 systems", "container-engine · Linux containers", "modular-gpt-engine · Transformer models", "mcp-power-bridge · Tools and protocols", "GalaxyLens · Interactive exploration", "Mochi-Desktop · Desktop software"]
project_lines = "".join(
    f'<text class="project p{i}" x="18" y="36">{html.escape(label)}</text>'
    for i, label in enumerate(projects)
)
animation_style = """
<style>
.project { opacity: 0; animation: projectFade 48s infinite; }
.p1 { animation-delay: 8s } .p2 { animation-delay: 16s }
.p3 { animation-delay: 24s } .p4 { animation-delay: 32s }
.p5 { animation-delay: 40s }
@keyframes projectFade { 0% { opacity: 0 } 3% { opacity: 1 } 13% { opacity: 1 } 16.66%,100% { opacity: 0 } }
.leaf { animation: drift 12s linear infinite; opacity: 0; }
.leaf.two { animation-delay: -4s; animation-duration: 15s }
.leaf.three { animation-delay: -8s; animation-duration: 17s }
@keyframes drift { 0% { transform: translate(0,0) rotate(0deg); opacity: 0 } 10% { opacity: .8 } 85% { opacity: .65 } 100% { transform: translate(350px,-75px) rotate(300deg); opacity: 0 } }
.glow { animation: shimmer 7s ease-in-out infinite alternate }
@keyframes shimmer { from { opacity: .18 } to { opacity: .34 } }
@media (prefers-reduced-motion: reduce) { .leaf, .glow, .project { animation: none } .p0 { opacity: 1 } }
</style>
"""
stamp = now.strftime("%H:%M IST")
weather = html.escape(f'{condition} · {round(current["temperature_2m"])}°C · {current["cloud_cover"]}% cloud cover')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1000 400" role="img" aria-label="Mumbai weather and scenery">
{animation_style}
<defs><radialGradient id="light"><stop stop-color="#ffd993"/><stop offset="1" stop-color="#ffd993" stop-opacity="0"/></radialGradient></defs>
<image width="1000" height="400" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{encoded}"/>
<rect width="1000" height="400" fill="#071630" opacity="{.43 if night else 0}"/>
<rect width="1000" height="400" fill="#b8c9d3" opacity="{cloud:.2f}"/>
<ellipse class="glow" cx="760" cy="85" rx="360" ry="220" fill="url(#light)" opacity=".22"/>
<g fill="#dcbd77"><ellipse class="leaf" cx="130" cy="340" rx="6" ry="2"/><ellipse class="leaf two" cx="290" cy="290" rx="5" ry="2"/><ellipse class="leaf three" cx="30" cy="360" rx="4" ry="2"/></g>
<rect x="22" y="22" width="305" height="112" rx="10" fill="#071320" opacity=".72"/>
<g font-family="Verdana,sans-serif" fill="#ffffff"><text x="36" y="51" font-size="22" font-weight="bold">VANSH VERMA</text><text x="36" y="72" font-size="11">SYSTEMS · AI · DATA</text><text x="36" y="95" font-size="15">Mumbai · {stamp}</text><text x="36" y="117" font-size="11">{weather}</text></g>
<g transform="translate(610 310)"><rect width="360" height="60" rx="4" fill="#182c2c" stroke="#bb9c70" stroke-width="4"/><g fill="#e9e6c9" font-family="monospace" font-size="14">{project_lines}</g></g></svg>'''
(ROOT / "assets" / "mumbai-scene.svg").write_text(svg, encoding="utf-8")
