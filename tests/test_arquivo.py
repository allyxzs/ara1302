
import json, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"src"))
from arquivo_local.core import audit, checksum, completeness, grafico_svg, risk
from arquivo_local.demo import DEMO
from arquivo_local.web import PAGINA
ROOT = Path(__file__).resolve().parent.parent
class CoreTests(unittest.TestCase):
    def setUp(self): self.r = audit(DEMO)
    def test_counts(self):
        self.assertEqual(self.r["records"],8); self.assertEqual(self.r["digitized"],3)
        self.assertEqual(self.r["digitizedPct"],38)
    def test_duplicate_detected(self):
        self.assertEqual(len(self.r["duplicates"]),1)
        self.assertEqual(self.r["duplicates"][0]["ids"],["PH-002","PH-003"])
    def test_priority_sorted_by_risk(self):
        scores=[p["riskScore"] for p in self.r["priorityQueue"]]
        self.assertEqual(scores,sorted(scores,reverse=True)); self.assertTrue(self.r["urgent"])
    def test_completeness_and_checksum(self):
        full=[r for r in DEMO["records"] if r["id"]=="MP-003"][0]
        sparse=[r for r in DEMO["records"] if r["id"]=="PH-003"][0]
        self.assertEqual(completeness(full),100); self.assertLess(completeness(sparse),60)
        self.assertEqual(checksum(full),checksum(dict(full))); self.assertEqual(len(checksum(full)),16)
    def test_risk_orders_condition(self):
        base={"year":1900,"digitized":False,"copies":1}
        self.assertGreater(risk({**base,"condition":"critical"},2026),risk({**base,"condition":"good"},2026))
        self.assertGreater(risk({**base,"condition":"fair"},2026),
                           risk({**base,"condition":"fair","digitized":True,"copies":3},2026))
    def test_coverage(self):
        self.assertEqual(sum(self.r["byDecade"].values()),8)
        self.assertEqual(self.r["byType"]["photo"],3)
    def test_validation(self):
        with self.assertRaises(ValueError): audit({"records":[]})
        with self.assertRaises(ValueError): audit({"records":[{"id":"X","title":"T","year":9999}]})
        with self.assertRaises(ValueError): audit({"records":[{"title":"T","year":1900}]})
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("ARA 1302",grafico_svg())
class I18nTests(unittest.TestCase):
    def test_same_keys(self):
        m=re.search(r"const I18N=(\{.*?\});let lang",PAGINA,re.S); d=json.loads(m.group(1))
        self.assertEqual(sorted(d["pt"]),sorted(d["en"])); self.assertEqual(sorted(d["es"]),sorted(d["en"]))
        self.assertTrue(all(v for lang in d.values() for v in lang.values()))
    def test_selector_localstorage_default(self):
        for token in ['data-lang="en"','data-lang="pt"','data-lang="es"',
                      "localStorage.getItem('ara1302-lang')||'en'","localStorage.setItem('ara1302-lang'",
                      "document.documentElement.lang"]:
            self.assertIn(token,PAGINA)
    def test_readmes_crosslink(self):
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            s=(ROOT/f).read_text(encoding="utf-8")
            self.assertIn("README.pt-BR.md",s); self.assertIn("README.es.md",s); self.assertIn("assets/demo.gif",s)
class ServerTests(unittest.TestCase):
    def test_health_demo_audit_page(self):
        import threading, urllib.request
        from http.server import ThreadingHTTPServer
        from arquivo_local.server import Handler
        srv=ThreadingHTTPServer(("127.0.0.1",0),Handler); port=srv.server_address[1]
        t=threading.Thread(target=srv.serve_forever,daemon=True); t.start()
        try:
            h=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(h,{"ok":True,"agente":"ara1302","porta":13020})
            d=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            self.assertEqual(d["result"]["records"],8)
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/audit",
                data=json.dumps(DEMO).encode(),headers={"Content-Type":"application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["records"],8)
            html=urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode()
            self.assertIn("ARA 1302",html)
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
