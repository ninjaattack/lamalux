#!/usr/bin/env python3
"""Проверка пачек перевода одного языка: python3 -I tools/i18n_check.py <lang>. Длины, плейсхолдеры <1>…</1>, пустые строки, длинное тире."""
import json, re, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent / "work" / "i18n"
lang = sys.argv[1]; ok = True
ph = lambda s: sorted(re.findall(r"<(\d+)/?>", s))
for src_f in sorted((W / "chunks" / lang).glob("*.json")):
    out_f = W / "out" / lang / src_f.name
    if not out_f.exists():
        print("MISSING", src_f.name); ok = False; continue
    try:
        src, dst = json.loads(src_f.read_text(encoding="utf-8")), json.loads(out_f.read_text(encoding="utf-8"))
    except Exception as e:
        print("BAD JSON", src_f.name, e); ok = False; continue
    if len(src) != len(dst):
        print("LENGTH", src_f.name, len(src), len(dst)); ok = False; continue
    if src_f.name == "slugs.json":
        for a, b in zip(src, dst):
            if not re.fullmatch(r"[a-z0-9-]+", str(b)): print("SLUG", a, "->", b); ok = False
        continue
    for i, (a, b) in enumerate(zip(src, dst)):
        if not isinstance(b, str) or not b.strip(): print("EMPTY", src_f.name, i, a[:60]); ok = False
        elif ph(a) != ph(b): print("PLACEHOLDERS", src_f.name, i, a[:80], "=>", b[:80]); ok = False
        elif "—" in b: print("EM DASH", src_f.name, i); ok = False
print("ALL OK" if ok else "FIX THE ABOVE")
