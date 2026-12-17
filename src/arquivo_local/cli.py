
"""cli.py — demo | audit <file.json> | grafico [path] | serve | --version"""
import json, sys
from pathlib import Path
from .core import audit, grafico_svg
from .demo import DEMO
def main(argv=None):
    args = [a for a in (argv if argv is not None else sys.argv[1:]) if not a.startswith("--lang")]
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version","version"): print("ara1302 1.0.0")
        elif cmd == "demo": print(json.dumps(audit(DEMO), ensure_ascii=False, indent=2))
        elif cmd == "audit":
            if len(args) < 2: raise ValueError("usage: ara1302 audit <file.json>")
            print(json.dumps(audit(json.loads(Path(args[1]).read_text(encoding="utf-8"))), ensure_ascii=False, indent=2))
        elif cmd == "grafico":
            svg = grafico_svg()
            if len(args) > 1: Path(args[1]).write_text(svg, encoding="utf-8")
            else: sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import serve; serve()
        else:
            print("usage: ara1302 [demo|audit <file.json>|grafico [path]|serve|--version] [--lang en|pt|es]", file=sys.stderr); return 2
    except Exception as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
