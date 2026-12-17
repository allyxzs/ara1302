
"""core.py — local-history archive audit (pure, testable, stdlib only)."""
import hashlib, json, re, unicodedata
from .demo import DEMO
FIELDS = ["title","year","type","source","creator","description","location","tags"]
CONDITION_RISK = {"good":5,"fair":25,"fragile":55,"poor":75,"critical":95}
def _norm(s):
    s = unicodedata.normalize("NFKD", str(s).lower())
    return re.sub(r"[^a-z0-9]+"," ", "".join(c for c in s if not unicodedata.combining(c))).strip()
def checksum(rec):
    canon = json.dumps(rec, sort_keys=True, ensure_ascii=False, separators=(",",":"))
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()[:16]
def completeness(rec):
    done = 0
    for f in FIELDS:
        v = rec.get(f)
        if isinstance(v, list):
            done += 1 if v else 0
        elif v not in (None, "", 0):
            done += 1
    return round(100*done/len(FIELDS))
def risk(rec, reference_year):
    cond = CONDITION_RISK.get(str(rec.get("condition","fair")).lower(), 40)
    age = max(0, reference_year - int(rec.get("year") or reference_year))
    score = cond*0.55 + min(25, age/8) + (0 if rec.get("digitized") else 15)
    if int(rec.get("copies") or 1) <= 1:
        score += 5
    return max(0, min(100, round(score)))
def audit(raw):
    if not isinstance(raw, dict) or not isinstance(raw.get("records"), list) or not raw["records"]:
        raise ValueError("records must be a non-empty array")
    ref = int(raw.get("reference_year") or 2026)
    records = raw["records"]
    for r in records:
        if not isinstance(r, dict) or not str(r.get("id","")).strip() or not str(r.get("title","")).strip():
            raise ValueError("every record needs id and title")
        if not isinstance(r.get("year"), (int,float)) or not (0 <= r["year"] <= 2100):
            raise ValueError(f"invalid year for {r.get('id')}")
    enriched = []
    for r in records:
        enriched.append({"id":r["id"],"title":r["title"],"year":int(r["year"]),
            "type":r.get("type","unknown"),"condition":r.get("condition","fair"),
            "digitized":bool(r.get("digitized")),"completenessPct":completeness(r),
            "riskScore":risk(r,ref),"checksum":checksum(r)})
    priority = sorted(enriched, key=lambda x:(-x["riskScore"], x["year"], x["id"]))
    seen, duplicates = {}, []
    for r in records:
        key = (_norm(r["title"]), int(r["year"]))
        if key in seen: duplicates.append({"title":r["title"],"year":int(r["year"]),"ids":[seen[key], r["id"]]})
        else: seen[key] = r["id"]
    decades, types = {}, {}
    for r in records:
        d = f"{int(r['year'])//10*10}s"; decades[d] = decades.get(d,0)+1
        t = str(r.get("type","unknown")); types[t] = types.get(t,0)+1
    digitized = sum(1 for r in records if r.get("digitized"))
    urgent = [p["id"] for p in priority if p["riskScore"] >= 70]
    recommendations = []
    if urgent: recommendations.append("digitise-and-stabilise-urgent-first")
    if duplicates: recommendations.append("review-possible-duplicates")
    if any(p["completenessPct"] < 60 for p in enriched): recommendations.append("complete-missing-metadata")
    if digitized < len(records): recommendations.append("plan-digitisation-backlog")
    if not recommendations: recommendations.append("routine-preservation-review")
    return {"collection":raw.get("collection",""),"referenceYear":ref,"records":len(records),
        "digitized":digitized,"digitizedPct":round(100*digitized/len(records)),
        "metadataCompletenessPct":round(sum(p["completenessPct"] for p in enriched)/len(enriched)),
        "averageRisk":round(sum(p["riskScore"] for p in enriched)/len(enriched)),
        "urgent":urgent,"priorityQueue":priority,"duplicates":duplicates,
        "byDecade":dict(sorted(decades.items())),"byType":dict(sorted(types.items())),
        "recommendations":recommendations}
def grafico_svg(result=None):
    r = result or audit(DEMO)
    items = list(r["byDecade"].items()); mx = max(v for _,v in items)
    bars = []
    for i,(k,v) in enumerate(items):
        h = round(180*v/mx); x = 70+i*95; y = 250-h
        bars.append(f'<rect x="{x}" y="{y}" width="58" height="{h}" rx="8" fill="#22d3ee"/>'
            f'<text x="{x+29}" y="{y-8}" text-anchor="middle" fill="#f7f2e9" font-size="15">{v}</text>'
            f'<text x="{x+29}" y="278" text-anchor="middle" fill="#d8cfc0" font-size="12">{k}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 310" font-family="sans-serif">'
        '<rect width="720" height="310" fill="#0d1417"/>'
        '<text x="36" y="42" fill="#f7f2e9" font-size="24" font-weight="bold">ARA 1302 · records per decade</text>'
        '<line x1="50" y1="250" x2="690" y2="250" stroke="#22d3ee"/>'+"".join(bars)+"</svg>\n")

