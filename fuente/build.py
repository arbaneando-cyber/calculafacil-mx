"""Arma la web de calculadoras en ../sitio a partir de calculadoras.py.
Uso: python3 build.py"""
import datetime
import html
import json
import os
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from calculadoras import C  # noqa: E402
from productos import PRODUCTOS  # noqa: E402

CONF = json.load(open(os.path.join(AQUI, "config.json"), encoding="utf-8"))
BASE = CONF["url"].rstrip("/")
NOMBRE = CONF["nombre"]
HOY = datetime.date.today().isoformat()
SALIDA = os.path.join(AQUI, "..", "sitio")

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#1d2433;background:#f6f7fb;line-height:1.6;font-size:18px}
a{color:#0b6e4f}header{background:#0b6e4f;color:#fff}header .w{display:flex;align-items:center;justify-content:space-between;padding:14px 20px}
header a{color:#fff;text-decoration:none;font-weight:700;font-size:1.15rem}.w{max-width:860px;margin:0 auto;padding:0 20px}
h1{font-size:1.9rem;line-height:1.25;margin:28px 0 8px}h2{font-size:1.35rem;margin-top:36px}.intro{font-size:1.1rem;color:#3a4256}
.calc{background:#fff;border-radius:14px;box-shadow:0 2px 12px rgba(20,30,60,.08);padding:22px;margin:22px 0}
label{display:block;font-weight:600;margin:14px 0 6px}input,select{width:100%;font-size:1.1rem;padding:12px;border:1.5px solid #c9cfdb;border-radius:10px;background:#fff}
.ayuda{font-size:.9rem;color:#5b6478;margin-top:4px}button{margin-top:20px;width:100%;font-size:1.15rem;font-weight:700;padding:14px;border:0;border-radius:10px;background:#0b6e4f;color:#fff;cursor:pointer}
#resultado{margin-top:22px;border-top:2px dashed #dfe3ec;padding-top:16px}#resultado:empty{display:none}
.grande{font-size:1.8rem;font-weight:800;color:#0b6e4f;margin:4px 0 10px}.grande.alerta,.alerta{color:#b42318}.grande.aviso{color:#b54708}
p.alerta{background:#fef3f2;padding:10px 14px;border-radius:8px}.nota{font-size:.92rem;color:#5b6478}
table{width:100%;border-collapse:collapse;margin:10px 0}td,th{padding:8px 6px;border-bottom:1px solid #eceff5;text-align:left;vertical-align:top}td:last-child{text-align:right;white-space:nowrap}
.prod{background:#fff8e6;border:2px solid #f5c451;border-radius:14px;padding:18px 20px;margin:26px 0}.prod b{font-size:1.1rem}
.btn{display:inline-block;margin-top:10px;background:#d97706;color:#fff;text-decoration:none;font-weight:700;padding:12px 18px;border-radius:10px}
.btn2{display:inline-block;margin:10px 0 0 10px}details{background:#fff;border-radius:10px;padding:12px 16px;margin:10px 0}summary{font-weight:700;cursor:pointer}
.lista{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:14px 0}.lista a{display:block;background:#fff;border-radius:12px;padding:16px;text-decoration:none;color:#1d2433;box-shadow:0 1px 6px rgba(20,30,60,.07)}
.lista a b{color:#0b6e4f;display:block;margin-bottom:4px}.miga{font-size:.9rem;margin-top:18px}footer{margin:50px 0 0;padding:24px 0;background:#e9ecf3;font-size:.9rem;color:#4a5266}
"""

JS_AYUDAS = """var UMA=117.31,SM=315.04,MES=365/12;
function dinero(x){return '$'+(Math.round(x*100)/100).toLocaleString('es-MX',{minimumFractionDigits:2,maximumFractionDigits:2});}
function num(x,d){return Number(x).toLocaleString('es-MX',{minimumFractionDigits:d,maximumFractionDigits:d});}"""


def e(t):
    return html.escape(str(t), quote=True)


def pagina(titulo, desc, ruta, cuerpo, jsonld):
    url = f"{BASE}{ruta}"
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in jsonld)
    return f"""<!doctype html><html lang="es-MX"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-snippet:-1"><meta property="og:type" content="website">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:locale" content="es_MX"><meta property="og:site_name" content="{e(NOMBRE)}">
{CONF.get('verificacion_google', '')}
<style>{CSS}</style>{ld}</head><body>
<header><div class="w"><a href="/">{e(NOMBRE)}</a></div></header>
<main class="w">{cuerpo}</main>
<footer><div class="w"><p><b>{e(NOMBRE)}</b>: calculadoras gratis en español, con fórmulas explicadas y fuentes oficiales. Los resultados son estimaciones informativas; no sustituyen la asesoría de un profesional, del IMSS, del SAT ni de tu médico.</p>
<p><a href="/">Todas las calculadoras</a> · Actualizado el {HOY}</p></div></footer>
</body></html>"""


def campo_html(f):
    t = f.get("type", "number")
    if t == "select":
        ops = "".join(f'<option value="{e(v)}"{" selected" if v == f["value"] else ""}>{e(l)}</option>' for v, l in f["opciones"])
        ctrl = f'<select id="{f["id"]}">{ops}</select>'
    elif t in ("time", "date"):
        ctrl = f'<input id="{f["id"]}" type="{t}" value="{e(f["value"])}">'
    else:
        ctrl = f'<input id="{f["id"]}" type="number" inputmode="decimal" value="{e(f["value"])}" step="{f.get("step", "any")}">'
    ay = f'<div class="ayuda">{e(f["ayuda"])}</div>' if f.get("ayuda") else ""
    return f'<label for="{f["id"]}">{e(f["label"])}</label>{ctrl}{ay}'


def prod_html(k):
    p = PRODUCTOS[k]
    g = ""
    if p.get("gratis"):
        g = f'<a class="btn2" href="{e(p["gratis"][1])}" rel="noopener">{e(p["gratis"][0])}</a>'
    return (f'<aside class="prod"><b>¿Quieres ir más a fondo? {e(p["nombre"])}</b><p>{e(p["gancho"])}</p>'
            f'<a class="btn" href="{e(p["url"])}" rel="noopener">Ver {e(p["nombre"])}</a>{g}</aside>')


def calc_pagina(c, todas):
    ruta = f"/{c['slug']}/"
    ids = [f["id"] for f in c["campos"]]
    tipos = {f["id"]: f.get("type", "number") for f in c["campos"]}
    lect = ",".join(
        f'{i}:' + (f'document.getElementById("{i}").value' if tipos[i] in ("time", "date") else f'parseFloat(document.getElementById("{i}").value)||0')
        for i in ids)
    script = f"""<script>(function(){{{JS_AYUDAS}
function calc(v){{{c['js']}}}
function go(){{var v={{{lect}}};var r=document.getElementById('resultado');try{{r.innerHTML=calc(v);}}catch(err){{r.innerHTML='<p class="alerta">Revisa los datos.</p>';}}}}
document.getElementById('f').addEventListener('submit',function(ev){{ev.preventDefault();go();document.getElementById('resultado').scrollIntoView({{behavior:'smooth',block:'start'}});}});
go();}})();</script>"""
    faqs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in c["faqs"])
    rel = [x for x in todas if x["categoria"] == c["categoria"] and x["slug"] != c["slug"]][:4]
    rel += [x for x in todas if x["categoria"] != c["categoria"]][: max(0, 4 - len(rel))]
    rel_html = "".join(f'<a href="/{x["slug"]}/"><b>{e(x["h1"])}</b>{e(x["categoria"])}</a>' for x in rel)
    cuerpo = f"""<p class="miga"><a href="/">Inicio</a> › {e(c['categoria'])}</p>
<h1>{e(c['h1'])}</h1><p class="intro">{e(c['intro'])}</p>
<form id="f" class="calc">{''.join(campo_html(f) for f in c['campos'])}<button type="submit">Calcular</button><div id="resultado" aria-live="polite"></div></form>
{prod_html(c['producto'])}
<h2>Cómo se calcula</h2>{c['explicacion']}
<h2>Preguntas frecuentes</h2>{faqs}
<p class="nota"><b>Fuentes:</b> {e(c['fuentes'])}</p>
<h2>Otras calculadoras</h2><div class="lista">{rel_html}</div>{script}"""
    ld = [
        {"@context": "https://schema.org", "@type": "WebApplication", "name": c["h1"], "url": BASE + ruta,
         "description": c["desc"], "applicationCategory": "UtilitiesApplication", "operatingSystem": "Cualquiera",
         "inLanguage": "es-MX", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "MXN"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faqs"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": c["h1"], "item": BASE + ruta}]},
    ]
    return ruta, pagina(c["titulo"], c["desc"], ruta, cuerpo, ld)


def inicio(todas):
    cats = []
    for c in todas:
        if c["categoria"] not in cats:
            cats.append(c["categoria"])
    secciones = ""
    for cat in cats:
        items = "".join(f'<a href="/{x["slug"]}/"><b>{e(x["h1"])}</b>{e(x["desc"][:110])}…</a>' for x in todas if x["categoria"] == cat)
        secciones += f"<h2>{e(cat)}</h2><div class='lista'>{items}</div>"
    cuerpo = f"""<h1>{e(NOMBRE)}: calculadoras gratis en español</h1>
<p class="intro">{e(CONF['descripcion'])}</p>{secciones}"""
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": NOMBRE, "url": BASE + "/", "inLanguage": "es-MX",
           "description": CONF["descripcion"]},
          {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "url": f"{BASE}/{x['slug']}/", "name": x["h1"]} for i, x in enumerate(todas)]}]
    return pagina(f"{NOMBRE}: calculadoras gratis de pensión, aguinaldo, Airbnb, negocio y más", CONF["descripcion"], "/", cuerpo, ld)


def escribir(ruta, txt):
    p = os.path.join(SALIDA, ruta.strip("/"), "index.html") if ruta.endswith("/") else os.path.join(SALIDA, ruta.lstrip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(txt)


def main():
    slugs = [c["slug"] for c in C]
    assert len(slugs) == len(set(slugs)), "slug repetido"
    for c in C:
        assert c["producto"] in PRODUCTOS, c["slug"]
    if os.path.isdir(SALIDA):
        shutil.rmtree(SALIDA)
    os.makedirs(SALIDA)
    escribir("/", inicio(C))
    for c in C:
        ruta, txt = calc_pagina(c, C)
        escribir(ruta, txt)
    urls = [BASE + "/"] + [f"{BASE}/{c['slug']}/" for c in C]
    escribir("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
             + "".join(f"<url><loc>{u}</loc><lastmod>{HOY}</lastmod></url>" for u in urls) + "</urlset>\n")
    escribir("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    llms = f"# {NOMBRE}\n\n> {CONF['descripcion']}\n\n## Calculadoras\n\n" + "".join(
        f"- [{c['h1']}]({BASE}/{c['slug']}/): {c['desc']}\n" for c in C)
    escribir("/llms.txt", llms)
    escribir("/_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n/*.html\n  Cache-Control: public, max-age=300\n")
    if CONF.get("indexnow_key"):
        escribir(f"/{CONF['indexnow_key']}.txt", CONF["indexnow_key"])
    for nombre, txt in CONF.get("archivos_extra", {}).items():
        escribir("/" + nombre, txt)
    print(f"Listo: {len(C)} calculadoras en {os.path.abspath(SALIDA)}")


if __name__ == "__main__":
    main()
