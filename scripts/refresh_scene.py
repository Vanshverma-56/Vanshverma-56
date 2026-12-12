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
project = html.escape(projects[slot % len(projects)])
stamp = now.strftime("%H:%M IST")
weather = html.escape(f'{condition} · {round(current["temperature_2m"])}°C · {current["cloud_cover"]}% cloud cover')
svg = f\'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1000 400" role="img" aria-label="Mumbai weather and scenery">
<image width="1000" height="400" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{encoded}"/>
<rect width="1000" height="400" fill="#071630" opacity="{.65 if night else 0}"/>
<rect width="1000" height="400" fill="#b8c9d3" opacity="{cloud:.2f}"/>
<rect x="22" y="22" width="405" height="150" rx="12" fill="#071320" opacity=".78"/>
<g font-family="Verdana,sans-serif" fill="#ffffff"><text x="42" y="65" font-size="30" font-weight="bold">VANSH VERMA</text><text x="42" y="91" font-size="14">SYSTEMS · AI · DATA</text><text x="42" y="122" font-size="20">Mumbai · {stamp}</text><text x="42" y="150" font-size="14">{weather}</text></g>
<g transform="translate(610 310)"><rect width="360" height="60" rx="4" fill="#182c2c" stroke="#bb9c70" stroke-width="4"/><text x="18" y="36" fill="#e9e6c9" font-family="monospace" font-size="14">{project}</text></g></svg>\'''
(ROOT / "assets" / "mumbai-scene.svg").write_text(svg, encoding="utf-8")
