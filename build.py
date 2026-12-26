"""Offline calculations and figures for Taza. Python 3.9+."""
import argparse, csv, gzip, hashlib, io, json
from html import escape
from pathlib import Path
from statistics import mean, median
from collections import defaultdict
import calendar

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def save(name, text):
    path = here / name
    if args.check:
        if text.encode() != path.read_bytes():
            raise ValueError("Difference in " + name)
        print("Verified", name)
    else:
        path.write_bytes(text.encode())


def table(name, rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(name + ".csv", stream.getvalue())
    if name == "data":
        save("records.json", json.dumps(rows, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def dot(x, y, radius, color):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')


def trace(points, color, width=4):
    path = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    svg.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>')


def share(n, total):
    return round(100*n/total, 2) if total else None

ink, muted, teal, clay, pale = "#132f3a", "#465e68", "#006d68", "#bb461e", "#cbd8d8"
svg = []


def text(x, y, value, size=20, color=ink, anchor="start", weight=400):
    svg.append(f'<text x="{x:.2f}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill):
    assert w >= 0 and h >= 0 and x >= 0 and x + w <= 1040
    svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" fill="{fill}"/>')


def begin(height, tag, title, sub):
    svg.clear()
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                '<rect width="100%" height="100%" fill="white"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    text(44, 43, tag, 17, teal, weight=700)
    text(44, 95, title, 37, weight=700)
    text(44, 133, sub, 21, muted)


def finish(height, name="chart"):
    rect(44, height - 57, 952, 1, pale)
    text(44, height - 25, credit, 17, muted)
    text(996, height - 25, "Taza · taza.ae", 19, teal, "end", 700)
    svg.append("</g></svg>")
    save(name + ".svg", "\n".join(svg) + "\n")

credit = "Modified Copernicus Climate Change Service information 2026 · ERA5"
raw = (here/"inputs/monthly.csv").read_bytes()
assert hashlib.sha256(raw).hexdigest() == "e219b1ca5db6cc6be132dc1c09694f0a21433499993d7e42808729f589d358ef"
data = []
for r in csv.DictReader(io.StringIO(raw.decode())):
    item = {k:int(v) if k in ("year","month") else float(v) for k,v in r.items()}
    item["sea_minus_air_c"] = round(item["sea_c"] - item["coast_air_c"],2)
    data.append(item)
lookup = {(r["year"],r["month"]):r for r in data}
assert len(data) == len(lookup) == 540
table("data",data)

summary = []
for first,last in [(1981,2025),(1981,1990),(1991,2000),(2001,2010),(2011,2020),(2016,2025),(1991,2020)]:
    for m in range(1,13):
        group = [lookup[y,m] for y in range(first,last+1)]
        def avg(key):
            return round(mean(r[key] for r in group),3)
        summary.append(dict(first=first,last=last,month=m,years=len(group),sea_c=avg("sea_c"),
                            coast_air_c=avg("coast_air_c"),gap_c=avg("sea_minus_air_c"),
                            sea_warmer=sum(r["sea_minus_air_c"]>0 for r in group),
                            **{f"sea_ge{n}":sum(r["sea_c"]>=n for r in group) for n in range(30,35)}))
table("calendar",summary)
matched = []
for point in ("coast","coast_west","suburbs","inland"):
    key = point + "_air_c"
    for y in range(1981,2026):
        options = []
        for spring in (3,4,5):
            for autumn in (9,10,11):
                a,b = lookup[y,spring],lookup[y,autumn]
                diff = round(b[key]-a[key],2)
                options.append(dict(point=point,year=y,spring=spring,autumn=autumn,
                                    spring_air_c=a[key],autumn_air_c=b[key],air_change_c=diff,
                                    spring_sea_c=a["sea_c"],autumn_sea_c=b["sea_c"],
                                    sea_change_c=round(b["sea_c"]-a["sea_c"],2)))
        matched.append(min(options,key=lambda r:abs(r["air_change_c"])))
table("matched",matched)
peaks=[]
for y in range(1981,2026):
    group = [lookup[y,m] for m in range(1,13)]
    air,sea = [max(group,key=lambda r:r[key]) for key in ("coast_air_c","sea_c")]
    peaks.append(dict(year=y,air_peak_month=air["month"],sea_peak_month=sea["month"],
                      lag_months=sea["month"]-air["month"],sea_peak_c=sea["sea_c"],air_peak_c=air["coast_air_c"],
                      **{f"sea_ge{n}":sum(r["sea_c"]>=n for r in group) for n in range(30,35)}))
table("peaks",peaks)

tag = "DUBAI     /     COASTAL AIR AND OFFSHORE WATER     •     1981–2025"
coast = [r for r in matched if r["point"]=="coast"]
close = [r["sea_change_c"] for r in coast if abs(r["air_change_c"])<=1]
assert len(close)==37 and median(close)==3.6 and min(close)>0
begin(681,tag,"Similar air, warmer water in autumn",
      "Autumn minus spring sea temperature for each year’s closest match in coastal air, in °C.")
for x, name, color in [(44,"Air within 1 °C  ·  37 pairs",teal),(475,"Air more than 1 °C apart  ·  8 pairs",clay)]:
    rect(x,166,19,19,color)
    text(x+29,184,name,20,color,weight=700)
for i in range(7):
    y = 549-i*54
    rect(89,y,905,1,pale)
    text(70,y+6,i,18,muted,"end")
for i, row in enumerate(coast):
    x,h = 92+20*i,row["sea_change_c"]*54
    rect(x,549-h,14,h,teal if abs(row["air_change_c"])<=1 else clay)
    if i%5==0:
        text(x+7,582,row["year"],18,ink,"middle")
text(44,611,"Air selects the pair before the water comparison. Each sea estimate samples three dates.",19,muted)
finish(681)

begin(695,tag,"May and November have similar sea temperatures",
      "Average of the 45 estimates for each calendar month, in °C.")
for x, name, color in [(44,"Sea surface",teal),(305,"Coastal air",clay)]:
    dot(x+8,180,7,color)
    text(x+25,187,name,21,color,weight=700)
for t in range(20,37,4):
    y=545-(t-20)*19
    rect(100,y,894,1,pale)
    text(83,y+6,f"{t}°",19,muted,"end")
for key,color in [("sea_c",teal),("coast_air_c",clay)]:
    pts=[(119+i*78,545-(r[key]-20)*19) for i,r in enumerate(summary[:12])]
    trace(pts,color)
    for i,(x,y) in enumerate(pts):
        dot(x,y,6,color)
        if key=="sea_c":
            text(x,592,months[i],19,ink,"middle")
            if i in (4,10):
                text(x,round(y)+ (36 if i==4 else -22),f'{summary[i][key]:.2f}°',21,color,"middle",700)
text(44,625,"In May the air averages 30.67 °C. In November it averages 25.84 °C.",20,ink)
finish(695,"seasons")
begin(675,"DUBAI     /     ONE OFFSHORE ERA5 GRID POINT","More months reach 32 °C in the later decade",
      "Months meeting each sea temperature threshold, out of 120 in each ten-year window.")
for x, name, color in [(44,"1981–1990",teal),(330,"2016–2025",clay)]:
    rect(x,166,19,19,color)
    text(x+28,183,name,21,color,weight=700)
for i,n in enumerate(range(30,35)):
    y = 234+72*i
    text(44,y+29,f"≥ {n} °C",22,ink,weight=700)
    for j, (start,color) in enumerate([(1981,teal),(2016,clay)]):
        v = sum(r[f"sea_ge{n}"] for r in peaks if start<=r["year"]<start+10)
        rect(165,y+24*j,v*15,20,color)
        text(175+v*15,y+17+24*j,v,19,color,weight=700)
text(44,600,"Thresholds overlap. A month at 34 °C also appears in all four rows above it.",19,muted)
finish(675,"thresholds")
