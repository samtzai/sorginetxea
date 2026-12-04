#!/usr/bin/env python3
"""Construye atrezzo.html y ../atrezzo.pdf (A4) con Chrome sin cabeza.  Uso: python3 build_atrezzo.py [p03_testamento ...]"""
import importlib, subprocess, sys, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ORDEN = ["p01_portada", "p02_billetes", "p03_testamento", "p04_nota1848", "p05_nanas", "p05b_traduccion",
         "p06_notas_medico", "p06b_croquis", "p07_precontrato", "p07b_reverso", "p08_prensa", "p09_plano",
         "p10_secretos", "p10b_objetos", "p11_fuego_piedras"]
solo = sys.argv[1:]
paginas, css = [], [(HERE / "atrezzo.css").read_text(encoding="utf-8")]
for m in ORDEN:
    if solo and m not in solo: continue
    try: mod = importlib.import_module("paginas." + m)
    except ModuleNotFoundError as e:
        if e.name == "paginas." + m: print("falta", m); continue
        raise
    paginas.append(mod.html()); css.append(getattr(mod, "CSS", ""))
doc = ('<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Atrezzo · Sorgin-etxea · Bilbao 1920</title>'
       '<style>' + "\n".join(css) + '</style></head><body>' + "\n".join(paginas) + "</body></html>")
(HERE / "atrezzo.html").write_text(doc, encoding="utf-8")
out = HERE.parent / ("atrezzo.pdf" if not solo else "atrezzo_prueba.pdf")
chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser") or "chromium"
subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                "--allow-file-access-from-files", "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                f"--print-to-pdf={out}", (HERE / "atrezzo.html").as_uri()], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(out, out.stat().st_size // 1024, "KB")
