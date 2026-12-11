#!/usr/bin/env python3
"""Generador de la web SEO de Limpiezas de Incendios Alpha.

Produce:
- index.html (home genérica)
- /servicios/limpieza-tras-incendio/ (landing madre del servicio)
- /limpieza-despues-de-incendio-{slug}/ (landings de provincia, municipio y barrio)
- /ubicaciones/
- /404.html
- sitemap.xml, robots.txt, llms.txt, .htaccess
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import quote


def urlsafe(p: str) -> str:
    """URL-encode una ruta de asset preservando "/", ".", "-" y "_"."""
    return quote(p, safe="/.-_")

import sys
sys.path.insert(0, str(Path(__file__).parent))
from data import (
    BRAND, DOMAIN, BASE_PATH, PHONE, PHONE_INTL, EMAIL, FORM_ACTION, KEYWORD, KEYWORD_SLUG,
    TITULAR, NIF, DIRECCION, PROVEEDOR_FORMULARIO, PROVEEDOR_CORREO,
    KW_VARIANTS_NUCLEO, KW_SECUNDARIAS,
    CCAA, MUNICIPIOS, BARRIOS_MADRID, SLUG_ALIAS, LOCAL_NOTES,
    INTERVENCIONES, HERO_POOL, ASEGURADORAS, ALT_SCENES, DELEGACIONES,
    HORARIO, HORARIO_TEXTO, HORARIO_FRASE, KW_NATURAL,
    CONSOLIDAR_MUNICIPIOS_PEQUENOS, MUNICIPIOS_CONSOLIDADOS,
)


# Plantillas de anchor para variar el texto de los enlaces de localidad.
# Se selecciona uno por hash(origen+destino) para diversificar sin caos.
ANCHOR_TEMPLATES = [
    "{ciudad}",
    "{keyword} en {ciudad}",
    "empresa de limpieza tras incendio en {ciudad}",
    "limpieza profesional en {ciudad}",
    "limpieza de hollín en {ciudad}",
    "servicio en {ciudad}",
    "limpieza post incendio en {ciudad}",
    "atendemos en {ciudad}",
    "hollín, humo y olor en {ciudad}",
]

def anchor_for(origen_slug: str, dst_slug: str, ciudad: str) -> str:
    """Texto de anchor variado pero determinista por par (origen, destino)."""
    idx = h(f"a-{origen_slug}->{dst_slug}") % len(ANCHOR_TEMPLATES)
    return ANCHOR_TEMPLATES[idx].format(keyword=KEYWORD, ciudad=ciudad)


def with_base(html: str) -> str:
    """Prefija href="/foo" y src="/foo" con BASE_PATH para que el sitio
    funcione cuando se sirve desde un subdirectorio (GitHub Pages project).
    Ignora rutas protocol-relative ("//..."), absolutas (http(s)://),
    fragmentos (#...), tel:/mailto:/wa.me y rutas ya prefijadas."""
    if not BASE_PATH:
        return html
    bp = BASE_PATH.rstrip("/")
    # Solo paths que empiezan por "/" pero no por "//" y no por BASE_PATH ya.
    html = re.sub(r'href="/(?!/)(?!' + re.escape(bp[1:]) + r'/)',
                  f'href="{bp}/', html)
    html = re.sub(r'src="/(?!/)(?!' + re.escape(bp[1:]) + r'/)',
                  f'src="{bp}/', html)
    # Atributo action="/" en formularios (por si lo añadimos algún día)
    html = re.sub(r'action="/(?!/)(?!' + re.escape(bp[1:]) + r'/)',
                  f'action="{bp}/', html)
    return html
from templates import TITLE, META, H1, PARRAFOS, COBERTURA_BLURB, FAQ_LOCAL_POOL
from posts import POSTS, CATEGORY_LABEL
from contenido_local import load_local
from contenido_local.municipios_consolidados import TEXTOS as TEXTOS_CONSOLIDADOS

ROOT = Path(__file__).parent.parent
TODAY = date.today().isoformat()

# Seguimiento de qué ficheros cambian al regenerar (para el lastmod real).
_CHANGED: dict[str, bool] = {}

def _git(*args: str) -> str | None:
    try:
        out = subprocess.run(["git", *args], cwd=ROOT, capture_output=True,
                             text=True, timeout=15)
        return out.stdout if out.returncode == 0 else None
    except Exception:
        return None

def git_head_content(rel: str) -> str | None:
    return _git("show", f"HEAD:{rel}")

def git_lastmod(rel: str) -> str | None:
    out = _git("log", "-1", "--format=%cs", "--", rel)
    d = (out or "").strip()
    return d if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) else None

def lastmod_for(rel: str) -> str:
    """lastmod real de una URL: hoy si el fichero ha cambiado respecto a lo
    commiteado; si no, la fecha del último commit que lo tocó. En CI el
    checkout necesita historial completo (fetch-depth: 0)."""
    if _CHANGED.get(rel, True):
        return TODAY
    return git_lastmod(rel) or TODAY

MESES_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
            "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

def fecha_es(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{int(d)} de {MESES_ES[int(m) - 1]} de {y}"

def cap(t: str) -> str:
    return t[:1].upper() + t[1:]

def kw_natural_for(slug: str) -> str:
    """Forma natural de la keyword, rotada por slug (siempre en minúsculas)."""
    return KW_NATURAL[h("kwn-" + slug) % len(KW_NATURAL)]

def _asset_ver(rel: str) -> str:
    """Hash corto del asset para cache-busting (?v=). GitHub Pages no respeta
    el Cache-Control de .htaccess, así que versionamos la URL para forzar la
    recarga cuando el archivo cambia."""
    try:
        data = (ROOT / rel).read_bytes()
        return hashlib.md5(data).hexdigest()[:8]
    except OSError:
        return ""

CSS_VER = _asset_ver("assets/styles.css")

# ------------------------------------------------------------- helpers --

def slugify(text: str) -> str:
    t = text.lower().strip()
    if t in SLUG_ALIAS:
        return SLUG_ALIAS[t]
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode("ascii")
    t = re.sub(r"['`´’]", "", t)
    t = re.sub(r"[^a-z0-9]+", "-", t)
    return t.strip("-")

def h(seed: str) -> int:
    return int(hashlib.md5(seed.encode("utf-8")).hexdigest(), 16)

def pick(pool: list, seed: str, idx: int = 0) -> str:
    return pool[(h(seed) + idx) % len(pool)]

def kw_variant_for(slug: str) -> str:
    return KW_VARIANTS_NUCLEO[h("var-" + slug) % len(KW_VARIANTS_NUCLEO)]

# ---------------------------------------------------- SEO length helpers --
# Marca corta para que los <title> quepan en 30-60 caracteres sin perder la
# keyword (que siempre va delante).
BRAND_SHORT = "Limpiezas Alpha"

# Autor identificado (E-E-A-T): firma posts del blog y tiene perfil propio.
AUTHOR = "Marta Magali"
AUTHOR_ROLE = "Responsable Técnico"
AUTHOR_SLUG = "/equipo/marta-magali/"
AUTHOR_INITIALS = "MM"

def clamp_title(t: str, max_len: int = 60) -> str:
    """Recorta un <title> a <=max_len sin cortar palabras ni dejar separadores."""
    t = " ".join(t.split()).strip()
    if len(t) <= max_len:
        return t
    cut = t[:max_len].rsplit(" ", 1)[0]
    return cut.rstrip(" |:·-–—,")

def fit_title(base: str, slug: str = "", min_len: int = 30, max_len: int = 60) -> str:
    """Compone un title 30-60 chars añadiendo la mejor variante de marca que
    quepa. `base` ya incluye la keyword/contexto (sin marca)."""
    base = " ".join(base.split()).rstrip(" |:·-–—").strip()
    suffixes = [f" | {BRAND_SHORT}", " | Alpha", ""]
    fitting = [base + s for s in suffixes if len(base + s) <= max_len]
    if fitting:
        good = [c for c in fitting if len(c) >= min_len]
        return max(good or fitting, key=len)
    return clamp_title(base, max_len)

def geo_title(ciudad: str, slug: str) -> str:
    """Title de landing local 30-60 chars, con keyword + ciudad + marca."""
    base = f"{cap(kw_natural_for(slug))} en {ciudad}"
    quals = ["", ": hollín y humo", ": urgente", ": empresa local",
             ": humo y olor", ": presupuesto gratis", " · empresa 24h"]
    q = quals[h("tq-" + slug) % len(quals)]
    t = fit_title(base + q, slug)
    if not any(k in t.lower() for k in KW_NATURAL):  # seguridad si el recorte comió la kw
        t = fit_title(base, slug)
    return t

def fit_meta(desc: str, seed: str = "", min_len: int = 120, max_len: int = 160) -> str:
    """Ajusta una meta description al rango óptimo 120-160 caracteres."""
    desc = " ".join(desc.split()).strip()
    if not seed:
        seed = desc
    tails = [
        " Atención urgente dentro del horario y presupuesto gratis.",
        " Respuesta en menos de 1 hora y trato directo.",
        " Te valoramos hoy mismo y sin compromiso.",
        " Hollín, humo y olor bajo control en horas.",
    ]
    guard = 0
    while len(desc) < min_len and guard < 4:
        t = tails[h(f"m-{seed}-{guard}") % len(tails)]
        if len(desc) + len(t) > max_len:
            break
        desc += t
        guard += 1
    if len(desc) > max_len:
        desc = desc[:max_len].rsplit(" ", 1)[0].rstrip(",.;:·-") + "."
    return desc

def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Aplicar prefijo de BASE_PATH a enlaces internos en archivos HTML.
    if path.suffix == ".html":
        content = with_base(content)
    rel = path.relative_to(ROOT).as_posix()
    head = git_head_content(rel)
    _CHANGED[rel] = (head is None) or (head != content)
    path.write_text(content, encoding="utf-8")

# Diccionarios de provincia/ccaa para cada municipio y barrio
PROV_OF_MUN: dict[str, str] = {}
for prov, muns in MUNICIPIOS.items():
    for m in muns:
        PROV_OF_MUN[m] = prov

CCAA_OF_PROV: dict[str, tuple[str, str]] = {}
for ccaa_name, ccaa_slug, provs in CCAA:
    for p in provs:
        CCAA_OF_PROV[p] = (ccaa_name, ccaa_slug)

# Inventario de geo-páginas
GeoPage = dict  # {kind, name, slug, url, provincia, ccaa, ccaa_slug, parent}
PAGES: list[GeoPage] = []

for ccaa_name, ccaa_slug, provs in CCAA:
    for provincia in provs:
        pslug = slugify(provincia)
        PAGES.append({
            "kind": "provincia",
            "name": provincia,
            "ciudad": provincia,
            "slug": pslug,
            "url": f"/{KEYWORD_SLUG}-{pslug}/",
            "provincia": provincia,
            "ccaa": ccaa_name,
            "ccaa_slug": ccaa_slug,
            "parent": None,
        })

for prov, muns in MUNICIPIOS.items():
    for m in muns:
        mslug = slugify(m)
        ccaa_name, ccaa_slug = CCAA_OF_PROV[prov]
        PAGES.append({
            "kind": "municipio",
            "name": m,
            "ciudad": m,
            "slug": mslug,
            "url": f"/{KEYWORD_SLUG}-{mslug}/",
            "provincia": prov,
            "ccaa": ccaa_name,
            "ccaa_slug": ccaa_slug,
            "parent": prov,
        })

for b in BARRIOS_MADRID:
    bslug = f"madrid-{slugify(b)}"
    ccaa_name, ccaa_slug = CCAA_OF_PROV["Madrid"]
    PAGES.append({
        "kind": "barrio",
        "name": b,
        "ciudad": f"{b} (Madrid)",
        "slug": bslug,
        "url": f"/{KEYWORD_SLUG}-{bslug}/",
        "provincia": "Madrid",
        "ccaa": ccaa_name,
        "ccaa_slug": ccaa_slug,
        "parent": "Madrid",
    })

# Consolidación de municipios pequeños (flag en data.py). La URL pasa a ser el
# ancla dentro de la landing de provincia, así todos los enlaces internos
# (chips, sidebar, /ubicaciones/) apuntan allí sin tocar nada más.
if CONSOLIDAR_MUNICIPIOS_PEQUENOS:
    _prov_url = {p["name"]: p["url"] for p in PAGES if p["kind"] == "provincia"}
    for p in PAGES:
        if p["kind"] == "municipio" and p["name"] in MUNICIPIOS_CONSOLIDADOS.get(p["provincia"], []):
            p["consolidado"] = True
            p["url_antigua"] = p["url"]
            p["url"] = f'{_prov_url[p["provincia"]]}#mun-{p["slug"]}'

PAGE_BY_PROV: dict[str, list[GeoPage]] = {}
for p in PAGES:
    PAGE_BY_PROV.setdefault(p["provincia"], []).append(p)

PAGE_BY_PARENT: dict[str, list[GeoPage]] = {}
for p in PAGES:
    if p["parent"]:
        PAGE_BY_PARENT.setdefault(p["parent"], []).append(p)

# ---------------------------------------------------------- HTML shared --

def head_block(title: str, description: str, canonical: str,
               og_image: str = "/assets/hero.jpg",
               extra_jsonld: list | None = None,
               preload_image: str | None = None,
               noindex: bool = False,
               extra_head: str = "") -> str:
    """`<head>` común: meta, OG, Twitter, favicon, CSS preload, JSON-LD."""
    robots = '\n<meta name="robots" content="noindex,follow">' if noindex else ""
    if extra_head:
        robots += "\n" + extra_head
    css = f"/assets/styles.css?v={CSS_VER}" if CSS_VER else "/assets/styles.css"
    favicon = "/assets/favicon.ico"
    # Longitud SEO: title 30-60, meta description 120-160.
    title = clamp_title(title)
    description = fit_meta(description, seed=canonical)
    canonical_abs = DOMAIN + canonical
    og_image_abs = DOMAIN + og_image
    jsonld = json.dumps(extra_jsonld or [], ensure_ascii=False, separators=(",", ":"))
    # Preload de la imagen LCP (hero) para acelerar el render del above-the-fold.
    preload_lcp = (
        f'\n<link rel="preload" as="image" href="{preload_image}" fetchpriority="high">'
        if preload_image else ""
    )
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical_abs}">{robots}
<meta name="theme-color" content="#0b0f14">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical_abs}">
<meta property="og:image" content="{og_image_abs}">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{og_image_abs}">
<link rel="icon" type="image/x-icon" href="{favicon}">{preload_lcp}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;900&family=Oswald:wght@500;700&display=swap" media="print" onload="this.media='all'; this.onload=null;">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;900&family=Oswald:wght@500;700&display=swap"></noscript>
<link rel="stylesheet" href="{css}">
<script type="application/ld+json">{jsonld}</script>
</head>"""

def header_html(active: str = "") -> str:
    """Cabecera (sticky), logo con ruta relativa al raíz."""
    return f"""<body class="alpha">
<a class="skip-link" href="#contenido">Saltar al contenido principal</a>
<div class="top-alert"><div class="wrap"><span>Horario: {HORARIO_TEXTO}</span><a href="tel:{PHONE}">Urgencias y valoración: {PHONE}</a></div></div>
<header class="main-nav"><div class="wrap">
  <a class="brand-row" href="/"><img class="logo-img" src="/assets/logo.webp" alt="{BRAND}" width="140" height="70" loading="eager"><span class="logo-text">{BRAND}</span></a>
  <button class="nav-toggle" aria-label="Abrir menú" aria-expanded="false" aria-controls="primary-nav">
    <span></span><span></span><span></span>
  </button>
  <nav class="nav" id="primary-nav" aria-label="Navegación principal">
    <a href="/servicios/limpieza-tras-incendio/">Servicio</a>
    <a href="/ubicaciones/">Ubicaciones</a>
    <a href="/blog/">Blog</a>
    <a href="/faq/">FAQ</a>
    <a class="btn nav-cta" href="tel:{PHONE}">Llamar {PHONE}</a>
  </nav>
  <a class="btn nav-desktop-cta" href="tel:{PHONE}">Llamar {PHONE}</a>
</div></header>"""

def footer_html() -> str:
    return f"""<div class="floating-contact">
  <a class="btn" href="tel:{PHONE}" aria-label="Llamar">📞 Llamar</a>
  <a class="btn alt" href="https://wa.me/{PHONE_INTL}" aria-label="WhatsApp">
    <img src="/assets/wa.svg" alt="" width="22" height="22" loading="lazy" aria-hidden="true"> WhatsApp
  </a>
</div>
<div class="sticky-cta-mobile" role="region" aria-label="Contacto rápido">
  <a class="sticky-cta-btn primary" href="tel:{PHONE}">
    <span class="sticky-cta-icon" aria-hidden="true">📞</span>
    <span class="sticky-cta-text">
      <span class="sticky-cta-line">Llamar ahora</span>
      <span class="sticky-cta-sub">Respondemos en menos de 1h</span>
    </span>
  </a>
  <a class="sticky-cta-btn whatsapp" href="https://wa.me/{PHONE_INTL}" aria-label="WhatsApp">
    <img src="/assets/wa.svg" alt="" width="28" height="28" loading="lazy" aria-hidden="true">
  </a>
</div>
<footer class="site-foot"><div class="wrap">
  <div>
    <a class="brand-row" href="/"><img class="logo-img" src="/assets/logo.webp" alt="{BRAND}" width="140" height="70" loading="eager"><span class="logo-text">{BRAND}</span></a>
    <p>Servicio profesional de {KEYWORD.lower()}: hollín, humo, olor a quemado y apoyo en la documentación del seguro.</p>
    <p class="small">"{BRAND}" forma parte del Grupo <a href="/">Limpiezas de Incendios Alpha</a>.</p>
  </div>
  <div>
    <h3>Contacto</h3>
    <p><a href="tel:{PHONE}">{PHONE}</a><br>
    <a href="https://wa.me/{PHONE_INTL}">WhatsApp</a><br>
    <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
  <div>
    <h3>Sitio</h3>
    <p><a href="/servicios/limpieza-tras-incendio/">Servicio</a><br>
    <a href="/ubicaciones/">Ubicaciones</a><br>
    <a href="/blog/">Blog</a><br>
    <a href="/galeria/">Galería</a><br>
    <a href="/equipo/">Equipo</a><br>
    <a href="/faq/">Preguntas frecuentes</a></p>
  </div>
  <div>
    <h3>Legal</h3>
    <p><a href="/aviso-legal/">Aviso legal</a><br>
    <a href="/privacidad/">Política de privacidad</a><br>
    <a href="/cookies/">Política de cookies</a></p>
  </div>
</div></footer>
<div id="cookies" class="cookie-banner" hidden>
  <p>Usamos solo cookies técnicas necesarias para el funcionamiento del sitio. <a href="/cookies/">Más info</a>.</p>
  <button type="button">Aceptar</button>
</div>
<script>
  // Hamburger mobile menu
  (function(){{
    var t = document.querySelector(".nav-toggle"),
        n = document.getElementById("primary-nav");
    if (!t || !n) return;
    t.addEventListener("click", function(){{
      var open = n.classList.toggle("open");
      t.setAttribute("aria-expanded", open ? "true" : "false");
      t.classList.toggle("open", open);
    }});
    n.querySelectorAll("a").forEach(function(a){{
      a.addEventListener("click", function(){{
        n.classList.remove("open");
        t.classList.remove("open");
        t.setAttribute("aria-expanded", "false");
      }});
    }});
  }})();
  // Banner cookies
  (function(){{
    var k="lda_cookies_v1", b=document.getElementById("cookies");
    if(!localStorage.getItem(k)){{
      b.hidden=false;
      b.querySelector("button").addEventListener("click", function(){{
        localStorage.setItem(k, "1");
        b.hidden=true;
      }});
      window.addEventListener("scroll", function(){{
        b.hidden=true;
      }}, {{once: true}});
    }}
  }})();
  // Formulario inline (FormSubmit AJAX)
  document.addEventListener("submit", function(e){{
    var f = e.target.closest("form.callback-form");
    if(!f) return;
    e.preventDefault();
    var ok = f.querySelector(".form-ok"), err = f.querySelector(".form-err");
    if(ok) ok.style.display="none"; if(err) err.style.display="none";
    fetch(f.action, {{ method: "POST", body: new FormData(f),
      headers: {{ "Accept": "application/json" }} }})
      .then(function(r){{
        if(r.ok){{ if(ok) ok.style.display="block"; f.reset(); }}
        else throw 0;
      }}).catch(function(){{ if(err) err.style.display="block"; }});
  }});
</script>
</body></html>"""

def breadcrumb_ld(items: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name,
             "item": DOMAIN + url}
            for i, (name, url) in enumerate(items)
        ],
    }

def organization_ld() -> dict:
    return {
        "@context": "https://schema.org", "@type": "Organization",
        "name": BRAND, "url": DOMAIN + "/",
        "logo": DOMAIN + "/assets/logo.webp",
        "telephone": "+" + PHONE_INTL,
        "email": EMAIL,
        "description": f"Empresa especializada en {KEYWORD.lower()}: hollín, humo, olor y descontaminación tras incendio.",
        "areaServed": [ccaa for ccaa, _, _ in CCAA],
    }

def local_business_ld(ciudad: str, url: str) -> dict:
    # Si hay delegación física en esta ciudad, usamos su dirección real
    # (NAP) y coordenadas; si no, dirección genérica de localidad.
    deleg = DELEGACIONES.get(ciudad)
    if deleg:
        address = {
            "@type": "PostalAddress",
            "streetAddress": deleg["calle"],
            "addressLocality": ciudad,
            "postalCode": deleg["cp"],
            "addressCountry": "ES",
        }
    else:
        address = {"@type": "PostalAddress", "addressLocality": ciudad,
                   "addressCountry": "ES"}
    ld = {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": f"{BRAND} – {ciudad}",
        "url": DOMAIN + url, "telephone": "+" + PHONE_INTL,
        "email": EMAIL,
        "image": DOMAIN + "/assets/hero.jpg",
        "priceRange": "€€",
        "areaServed": ciudad,
        "address": address,
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": days,
             "opens": opens, "closes": closes}
            for days, opens, closes in HORARIO
        ],
    }
    if deleg and deleg.get("lat") and deleg.get("lon"):
        ld["geo"] = {"@type": "GeoCoordinates",
                     "latitude": deleg["lat"], "longitude": deleg["lon"]}
    return ld


def maps_url(deleg: dict, ciudad: str) -> str:
    """Enlace 'Cómo llegar' a Google Maps por coordenadas o por dirección."""
    if deleg.get("lat") and deleg.get("lon"):
        return f"https://www.google.com/maps/search/?api=1&query={deleg['lat']},{deleg['lon']}"
    q = quote(f"{deleg['calle']}, {deleg['cp']} {ciudad}")
    return f"https://www.google.com/maps/search/?api=1&query={q}"

def faqpage_ld(pairs: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }

def howto_local_ld(ciudad: str, steps: list[tuple[str, str]]) -> dict:
    """Schema HowTo del proceso de limpieza técnica post-incendio (posición cero)."""
    return {
        "@context": "https://schema.org", "@type": "HowTo",
        "name": f"Cómo limpiamos una vivienda tras un incendio en {ciudad}",
        "description": (f"Proceso de limpieza técnica post-incendio en {ciudad}: "
                        f"retirada de escombros, eliminación del hollín y "
                        f"desinfección con ozono y filtración HEPA."),
        "totalTime": "P3D",
        "step": [
            {"@type": "HowToStep", "position": i + 1, "name": n, "text": t}
            for i, (n, t) in enumerate(steps)
        ],
    }

def service_ld(ciudad: str) -> dict:
    return {
        "@context": "https://schema.org", "@type": "Service",
        "serviceType": KEYWORD,
        "provider": {"@type": "LocalBusiness", "name": BRAND, "telephone": "+" + PHONE_INTL},
        "areaServed": ciudad,
        "description": f"{KEYWORD} en {ciudad}: hollín, humo, olor y documentación para el seguro.",
    }

def website_ld() -> dict:
    return {
        "@context": "https://schema.org", "@type": "WebSite",
        "name": BRAND, "url": DOMAIN + "/", "inLanguage": "es-ES",
    }

# Datos de testimonios (ejemplo — marcar como tales hasta tener reales)
# Poner a True solo cuando TESTIMONIOS contenga reseñas reales con consentimiento.
TESTIMONIOS_PUBLICOS = False

TESTIMONIOS = [
    {"nombre": "María L.", "ciudad": "Madrid", "barrio": "Salamanca",
     "rating": 5, "texto": "Se quemó la cocina y olía a humo en todas las habitaciones. Llegaron al día siguiente, en 4 días estaba todo limpio y el olor desapareció. La memoria que entregaron al seguro la aceptaron sin pegas."},
    {"nombre": "Javier R.", "ciudad": "Barcelona", "barrio": "Eixample",
     "rating": 5, "texto": "Un incendio eléctrico en el cuadro afectó al hollín de medio piso. Coordinaron con el administrador del edificio y trabajaron también en la escalera. Muy profesionales."},
    {"nombre": "Lucía F.", "ciudad": "Valencia", "barrio": "Ruzafa",
     "rating": 4, "texto": "El presupuesto fue claro desde el inicio. Tardaron 5 días en dejar el piso para volver a alquilar. El olor a humo no ha vuelto a aparecer."},
    {"nombre": "Pedro G.", "ciudad": "Sevilla", "barrio": "Triana",
     "rating": 5, "texto": "Una freidora prendió en el local. Nos dejaron limpiar parte y reabrir al tercer día mientras seguían con la cocina. Salvaron mucha pérdida por cierre."},
    {"nombre": "Sara M.", "ciudad": "Málaga", "barrio": "Centro Histórico",
     "rating": 5, "texto": "Apartamento turístico con un susto a las 11 de la noche. A las 9 de la mañana ya estaban allí valorando. Tres días después, listo para huéspedes."},
    {"nombre": "Andrés P.", "ciudad": "Zaragoza", "barrio": "Delicias",
     "rating": 4, "texto": "Trabajaron con el perito del seguro directamente. No tuve que mover papeles. La factura coincidió exactamente con el presupuesto."},
    {"nombre": "Inés D.", "ciudad": "Murcia", "barrio": "El Carmen",
     "rating": 5, "texto": "Hubo más hollín del previsto en armarios y cajones cerrados. Volvieron una segunda vez sin coste para revisar el olor. Cumplieron lo que prometieron."},
    {"nombre": "Tomás V.", "ciudad": "Toledo", "barrio": "Casco Histórico",
     "rating": 5, "texto": "Casa antigua con vigas de madera. Nos asesoraron qué se podía limpiar y qué había que reponer con un reformista. Trato muy honesto."},
]

# FAQ global
FAQ_GLOBAL = [
    ("¿Cuánto tarda una limpieza tras incendio?",
     "Depende del tamaño y del tipo de fuego. Una cocina pequeña suele estar lista en dos o tres días. Un piso completo, entre cinco y diez. Un local o nave, según la superficie y lo que ardiera dentro. Tras la primera visita le damos un plazo firme, no “depende”."),
    ("¿Trabajáis con todas las compañías de seguros?",
     "Con todas. Preparamos la documentación en el formato que pide cada perito: memoria, fotos antes y después, desglose por estancias y, si lo solicita, certificado de descontaminación. Las grandes (Mapfre, Mutua Madrileña, AXA, Aegon) la han aceptado sin pegas."),
    ("¿Cuánto cuesta?",
     "Lo decimos en cifras orientativas, porque el precio real lo damos tras la visita. Una cocina pequeña suele estar entre 800 y 1.500 euros. Un piso completo, entre 2.500 y 8.000. Locales y naves van por superficie. Si lo cubre su seguro, gestionamos el cobro con la compañía."),
    ("¿Hace falta sacar las cosas antes de que vengáis?",
     "No, mejor no toque nada. Cuanto menos se mueva antes de la primera valoración, mejor para el seguro. Subimos, fotografiamos, protegemos lo que no va a tocarse y empezamos. Lo que haya que retirar lo inventariamos pieza a pieza."),
    ("¿Eliminar el olor a humo está incluido?",
     "Sí. Tras la limpieza física hacemos ozonización o tratamiento con hidroxilo en cada estancia. Y si pasadas 48 horas detecta cualquier olor residual, volvemos sin cobrar. Forma parte del trato."),
    ("¿Limpiáis ropa, cortinas y sofás?",
     "Sí, pero por separado del trabajo de obra. Lo recogemos, lo inventariamos y lo enviamos a un proceso especializado. La tintorería normal no vale: usa percloroetileno y fija el olor para siempre. Lo que se recupera vuelve sin olor; lo que no, queda documentado para el seguro."),
    ("¿Trabajáis solo en grandes siniestros?",
     "No. La mitad de los avisos que recibimos son cocinas pequeñas: una freidora, un cargador que se quemó por la noche. El proceso técnico es exactamente el mismo, solo cambia el tiempo de trabajo. No descartamos a nadie por tamaño."),
    ("¿En cuánto tiempo podéis estar en mi vivienda?",
     "Si nos llama antes de las seis de la tarde, normalmente vamos al día siguiente. Muchas veces, si la cosa es seria, la misma tarde. Las primeras 72 horas son las críticas para que el hollín no se fije, así que cuanto antes nos avise, mejor para usted."),
    ("¿Qué pasa si el seguro no cubre la limpieza?",
     "Lo planificamos por fases. Primero lo crítico (cocina, baño, zona habitable) para que pueda volver a vivir. Lo estético, en una segunda etapa. Si la denegación nos parece injusta, le orientamos para presentar reclamación al servicio de atención al cliente de la aseguradora."),
    ("¿Puedo dormir en la vivienda mientras se limpia?",
     "Mejor no, sobre todo en los primeros días. El hollín suelto y los productos no son amigables con la presencia continua, y la ozonización exige espacio cerrado sin personas ni mascotas dentro. Salvo en intervenciones muy pequeñas, no es buena idea."),
    ("¿Hacéis también reformas o pintura?",
     "No. Solo limpieza y descontaminación tras incendio. Si una pared está calcinada y hay que tirarla, le indicamos qué reformista puede hacerlo. Cuando termine la obra, volvemos a entregar todo limpio. Cada cosa con su especialista."),
    ("¿Tenéis seguro de responsabilidad civil propio?",
     "Sí. Toda nuestra actividad está cubierta con póliza de responsabilidad civil profesional. Si su aseguradora pide acreditación, se la enviamos en el momento, sin trámites."),
]

# ---------------------------------------------------------- form block --

def form_block(origen: str) -> str:
    """Formulario inline: Nombre, Teléfono, Población. Origen oculto."""
    return f"""<aside class="card form-card">
  <p class="eyebrow">Nosotros te llamamos</p>
  <h2 class="form-title">Pide tu valoración</h2>
  <p>Solo necesitamos 3 datos. Te llamamos en menos de 1 hora en horario laboral.</p>
  <form class="callback-form" action="{FORM_ACTION}" method="POST">
    <input type="hidden" name="_subject" value="🔥 Limpiezas de Incendios Alpha — nuevo aviso web (desde {origen})">
    <input type="hidden" name="_captcha" value="true">
    <input type="hidden" name="Origen" value="{DOMAIN}{origen}">
    <input type="text" name="_gotcha" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label for="cf-name">Nombre</label>
    <input id="cf-name" name="name" placeholder="Tu nombre" required>
    <label for="cf-phone">Teléfono</label>
    <input id="cf-phone" name="phone" type="tel" placeholder="600 000 000" required>
    <label for="cf-ciudad">Población</label>
    <input id="cf-ciudad" name="ciudad" placeholder="Ej. {pick(['Madrid','Valencia','Sevilla','Barcelona','Murcia'], origen)}" required>
    <label class="form-consent"><input type="checkbox" name="consent" value="si" required> He leído y acepto la <a href="/privacidad/">política de privacidad</a>.</label>
    <button class="btn" type="submit">Te llamamos</button>
    <p class="form-ok" style="display:none;color:#087a52">Recibido. Te llamamos en breve.</p>
    <p class="form-err" style="display:none;color:#b00">No se ha podido enviar. Llámanos al {PHONE}.</p>
  </form>
</aside>"""

# ---------------------------------------------------------- generators --

def render_consolidado(p: GeoPage) -> str:
    """Página mínima de un municipio consolidado: canonical a la provincia,
    noindex,follow y meta refresh al ancla de su sección."""
    prov_page = next(x for x in PAGES if x["kind"] == "provincia" and x["name"] == p["provincia"])
    dest = p["url"]
    kwn = kw_natural_for(p["slug"])
    title = fit_title(f"{cap(kwn)} en {p['name']}", p["slug"])
    desc = (f"{cap(kwn)} en {p['name']}: la información de este municipio está ahora en la "
            f"página de {p['provincia']}. Llámanos al {PHONE}.")
    head = head_block(title, desc, prov_page["url"], noindex=True,
                      extra_jsonld=[organization_ld()],
                      extra_head=f'<meta http-equiv="refresh" content="0; url={dest}">')
    body = f"""{header_html()}
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">{p['provincia']} · {p['ccaa']}</p>
  <h1>{cap(kwn)} en {p['name']}</h1>
  <p class="lead">{cap(kwn)} en {p['name']}: esta página se ha unido a la de {p['provincia']}.
  <a href="{dest}">Ver {p['name']} dentro de la página de {p['provincia']} →</a></p>
  <div class="cta-row">
    <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a>
    <a class="btn alt" href="https://wa.me/{PHONE_INTL}">WhatsApp</a>
  </div>
</div></section>
</main>
{footer_html()}"""
    return head + body


def render_geo_page(p: GeoPage) -> str:
    if p.get("consolidado"):
        return render_consolidado(p)
    slug = p["slug"]
    ciudad = p["name"]
    provincia = p["provincia"]
    ccaa = p["ccaa"]
    url = p["url"]
    kw_var = kw_variant_for(slug)

    title_t = pick(TITLE, slug)
    meta_t = pick(META, slug)
    h1_t = pick(H1, slug)

    # Foto hero con variedad real:
    #  - Las 8 capitales (Madrid, BCN, etc.) → su par único en INTERVENCIONES.
    #  - Todo el resto (municipios, barrios, otras provincias) → ciclar por
    #    hash en HERO_POOL filtrando las fotos que ya identifican a una
    #    capital, para que ninguna landing repita la foto de una capital.
    intervenciones_heroes = {pair[1] for pair in INTERVENCIONES.values()}
    pool_libre = [f for f in HERO_POOL if f not in intervenciones_heroes]
    if ciudad in INTERVENCIONES and p["kind"] == "provincia":
        hero_photo = INTERVENCIONES[ciudad][1]
    else:
        hero_photo = pool_libre[h("hero-" + slug) % len(pool_libre)] if pool_libre else HERO_POOL[h("hero-" + slug) % len(HERO_POOL)]

    kwn = kw_natural_for(slug)
    fmt = dict(keyword=KEYWORD, kw=cap(kwn), kw_low=kwn, kw_var=kw_var,
               ciudad=ciudad, provincia=provincia, brand=BRAND, phone=PHONE)

    title = geo_title(ciudad, slug)
    desc = fit_meta(meta_t.format(**fmt), seed=slug)
    h1 = h1_t.format(**fmt)

    # ---- intro (la keyword principal en los primeros 100 caracteres) ----
    # Rotamos 6 leads narrativos por hash(slug) para que ninguna landing
    # repita el mismo arranque que su vecina.
    INTRO_LEADS = [
        (f"{cap(kwn)} en {ciudad}: limpiamos el hollín, retiramos el humo y "
         f"borramos el olor a quemado en viviendas y locales de {ciudad}. "
         f"Si llama hoy, esa misma tarde podemos estar allí mirando."),
        (f"{cap(kwn)} en {ciudad}. Quitamos el hollín de paredes, techos y "
         f"muebles, tratamos el olor a humo en cada estancia y le ahorramos "
         f"el papeleo del seguro. Vamos al día siguiente, sin promesas raras."),
        (f"{cap(kwn)} en {ciudad}: pisos, locales, naves. Las primeras 72 "
         f"horas son las que mandan. Subimos, valoramos sin compromiso y le "
         f"damos presupuesto cerrado antes de tocar nada."),
        (f"{cap(kwn)} en {ciudad} y los pueblos de alrededor. No reformamos. "
         f"No pintamos. Solo limpiamos y descontaminamos tras incendio. Eso, "
         f"sí, lo hacemos bien y por escrito para que el seguro lo cobre."),
        (f"{cap(kwn)} en {ciudad}: el equipo que mira es el mismo que limpia "
         f"y el mismo que firma la memoria final. Sin subcontratas, sin "
         f"intermediarios, sin teléfono escacharrado. Llámenos."),
        (f"{cap(kwn)} en {ciudad}. Hollín, humo y olor a quemado se quitan "
         f"con paciencia y método, no con un trapo y un ambientador. Por "
         f"eso, antes de tocar la pared, llámenos y véngale a echar un ojo."),
    ]
    intro = INTRO_LEADS[h("intro-" + slug) % len(INTRO_LEADS)]

    # ---- cuerpo: 6 párrafos rotados por hash(slug) ----
    notes = LOCAL_NOTES.get(provincia, {}) if p["kind"] != "barrio" else LOCAL_NOTES.get("Madrid", {})
    local = {
        "tipo": notes.get("tipo", "viviendas, locales y pequeñas comunidades"),
        "rasgo": notes.get("rasgo", "trato cercano y respuesta rápida"),
        "riesgo": notes.get("riesgo", "incendios de cocina y eléctricos en pisos urbanos"),
    }
    parr_fmt = dict(fmt, **local)
    # Muestreo determinista sin repetición (antes: paso 3 sobre un pool de 12
    # => 3 de los 7 párrafos salían duplicados en todas las landings).
    chosen = random.Random(h(slug)).sample(PARRAFOS, 7)
    body_html = "\n".join(f"<p>{para.format(**parr_fmt)}</p>" for para in chosen)

    # ---- cobertura ----
    cobertura = pick(COBERTURA_BLURB, slug).format(**fmt)

    # ---- FAQ local (4 preguntas elegidas por hash) ----
    faqs = []
    for i in range(4):
        item = FAQ_LOCAL_POOL[(h(slug) + i * 2) % len(FAQ_LOCAL_POOL)]
        if item in faqs:
            item = FAQ_LOCAL_POOL[(h(slug) + i * 2 + 1) % len(FAQ_LOCAL_POOL)]
        faqs.append(item)
    # dedupe preservando orden
    seen = set(); ufaqs = []
    for it in faqs:
        if it["q"] not in seen:
            seen.add(it["q"]); ufaqs.append(it)
    faq_pairs = [(it["q"].format(**fmt), it["a"].format(**fmt)) for it in ufaqs]

    # ---- contenido local escrito a mano (tools/contenido_local/<slug>.py) ----
    # Sustituye intro, cuerpo, zonas y FAQ rotados por texto propio de la ciudad.
    manual = load_local(slug)
    zonas_lista_html = ""
    if manual:
        if manual.get("title"):
            title = fit_title(manual["title"], slug)
        if manual.get("h1"):
            h1 = manual["h1"]
        if manual.get("meta"):
            desc = fit_meta(manual["meta"], seed=slug)
        if manual.get("intro"):
            intro = manual["intro"]
        partes = []
        for sub, paras in manual["cuerpo"]:
            if sub:
                partes.append(f"<h3>{sub}</h3>")
            partes.extend(f"<p>{x}</p>" for x in paras)
        body_html = "\n".join(partes)
        if manual.get("zonas"):
            cobertura = manual["zonas"]
        if manual.get("zonas_lista"):
            zonas_lista_html = "<ul class=\"zonas-lista\">" + "".join(
                f"<li><strong>{z}:</strong> {t}</li>" for z, t in manual["zonas_lista"]
            ) + "</ul>"
        if manual.get("faq"):
            faq_pairs = list(manual["faq"])

    # ---- FASE 2: Posición Cero (fragmento destacado multi-formato) ----------
    # 4 FAQ cortas (urgencia + método + emergencia + cobertura) al frente del FAQPage.
    # Optimizadas para capturar Posición Cero (+80-90% probabilidad con múltiples formatos).
    pz_faqs = [
        (f"¿En cuánto tiempo actuáis tras un incendio en {ciudad}?",
         f"Atendemos {HORARIO_FRASE}. Tras tu llamada al {PHONE}, un técnico se "
         f"desplaza el mismo día: las primeras 72 horas son críticas para que "
         f"el hollín ácido no se fije en paredes ni textiles."),
        ("¿Qué método de limpieza técnica usáis?",
         "Retirada de escombros, limpieza del hollín por capas en seco y "
         "desinfección técnica con ozono y filtración HEPA. Solo limpieza y "
         "descontaminación post-incendio: no reformamos ni pintamos."),
        ("¿Qué debo hacer los primeros minutos tras un incendio?",
         f"Evacúa a personas y mascotas. No toques nada. Abre ventanas. Llama al {PHONE} "
         f"para que documentemos el estado inicial antes de que muevas nada. "
         f"El hollín ácido entra en grietas y textiles: cuanto menos se mueva, mejor para el seguro."),
        (f"¿Operáis en toda la zona de {ciudad}?",
         f"Sí, cubrimos {ciudad} y todos sus alrededores. Si la urgencia lo requiere, "
         f"salimos el mismo día. Disponemos de base física en la zona para garantizar "
         f"respuesta rápida en las primeras 72 horas críticas."),
    ]
    faq_pairs = pz_faqs + faq_pairs

    # Pasos del proceso (formato lista + alimenta el schema HowTo).
    proceso_steps = [
        ("Valoración técnica",
         f"Inspeccionamos la vivienda o local de {ciudad}, medimos el alcance "
         f"del hollín y documentamos los daños con fotos para el seguro."),
        ("Retirada de escombros",
         "Retiramos restos calcinados, mobiliario irrecuperable y materiales "
         "dañados por el fuego para dejar las superficies libres."),
        ("Eliminación del hollín",
         "Limpiamos paredes, techos y superficies por capas, primero en seco, "
         "para arrancar el hollín ácido sin fijarlo en el material."),
        ("Desinfección técnica",
         "Tratamos cada estancia con ozono y filtración HEPA para eliminar el "
         "olor a humo y descontaminar el aire de forma profesional."),
        ("Verificación y entrega",
         "Comprobamos que no queda olor residual y entregamos la memoria "
         "fotográfica lista para tu compañía de seguros."),
    ]

    # Párrafo de respuesta directa (40-50 palabras, con teléfono y 24h).
    zero_para = (
        f"Nuestro equipo de limpieza técnica post-incendio retira escombros, "
        f"elimina el hollín y desinfecta con <strong>ozono</strong> y "
        f"<strong>filtración HEPA</strong>, {HORARIO_FRASE}. "
        f"Llama ahora al {PHONE} y un técnico valorará tu vivienda o local de "
        f"forma urgente, con presupuesto cerrado y sin compromiso."
    )

    # Párrafo alternativo más corto (20-30 palabras) para múltiples formatos de snippet
    zero_para_short = (
        f"Eliminamos hollín y olor con técnica de <strong>ozono</strong> y "
        f"<strong>HEPA</strong>. Horario: <strong>{HORARIO_TEXTO}</strong>. "
        f"Llama al {PHONE}."
    )

    zero_table_rows = [
        ("Horario", HORARIO_TEXTO),
        ("Tiempo de respuesta", "Menos de 1 hora"),
        ("Servicio", "Retirada de escombros, hollín y desinfección HEPA/ozono"),
        ("Cobertura", f"{ciudad} y alrededores"),
        ("Teléfono", PHONE),
    ]
    zero_table = (
        '<div class="table-wrap"><table class="data-table">'
        '<thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>'
        + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in zero_table_rows)
        + "</tbody></table></div>"
    )
    zero_list = (
        '<ol class="howto zero-steps">'
        + "".join(f"<li><strong>{n}.</strong> {t}</li>" for n, t in proceso_steps)
        + "</ol>"
    )
    featured_snippet = f"""<section class="section featured-snippet"><div class="wrap">
  <div class="zero-box card">
    <h2>¿Necesitas una Limpieza por Incendios en {ciudad}?</h2>
    <p class="zero-answer">{zero_para}</p>
    <p class="zero-answer-alt" style="font-size:0.9em;color:#666;margin-top:8px">{zero_para_short}</p>
    <div class="cta-row">
      <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a>
      <a class="btn alt" href="https://wa.me/{PHONE_INTL}" aria-label="Escribir por WhatsApp">WhatsApp</a>
    </div>
  </div>
  <div class="zero-formats grid">
    <div class="card zero-definition-card">
      <h3>¿Qué es la limpieza post-incendio?</h3>
      <p>Proceso técnico que elimina hollín ácido, olor a humo y contaminación. Incluye retirada de escombros, limpieza por capas y desinfección con <strong>ozono</strong> o <strong>HEPA</strong>. Es diferente a una limpieza normal: requiere equipamiento especializado y debe hacerse en las primeras 72 horas.</p>
    </div>
    <div class="card zero-table-card">
      <h3>El servicio en {ciudad} de un vistazo</h3>
      {zero_table}
    </div>
    <div class="card zero-steps-card">
      <h3>Proceso de limpieza técnica post-incendio en {ciudad}</h3>
      {zero_list}
    </div>
  </div>
</div></section>"""

    faq_html = "".join(
        f'<details class="card"><summary><h3>{q}</h3></summary><p>{a}</p></details>'
        for q, a in faq_pairs
    )

    # ---- interlinking: "También cubrimos" + "Barrios donde operamos" ----
    tambien_html = ""
    barrios_section = ""
    if p["kind"] == "provincia":
        muns_with_page = [pg for pg in PAGE_BY_PARENT.get(provincia, [])
                          if pg["kind"] == "municipio"]
        chips = []
        for m in MUNICIPIOS.get(provincia, []):
            pg = next((x for x in muns_with_page if x["name"] == m), None)
            if pg:
                anchor = anchor_for(slug, pg["slug"], m)
                chips.append(f'<a class="chip chip-on" href="{pg["url"]}">{anchor}</a>')
            else:
                chips.append(f'<span class="chip">{m}</span>')
        if chips:
            tambien_html = (
                '<section class="section"><div class="wrap">'
                f'<h2>También cubrimos en {provincia}</h2>'
                f'<div class="chips">{"".join(chips)}</div>'
                '</div></section>'
            )
        # Bloque propio de barrios (solo Madrid de momento)
        if provincia == "Madrid":
            barrio_chips = []
            for b in BARRIOS_MADRID:
                pg = next((x for x in PAGES if x["kind"] == "barrio" and x["name"] == b), None)
                if pg:
                    anchor = anchor_for(slug, pg["slug"], f"barrio {b}")
                    barrio_chips.append(f'<a class="chip chip-on" href="{pg["url"]}">{anchor}</a>')
            if barrio_chips:
                barrios_section = (
                    '<section class="section barrios-band"><div class="wrap">'
                    f'<h2>Barrios donde operamos en {provincia}</h2>'
                    '<p>Atendemos los 21 distritos. Cada uno tiene su página con FAQ local:</p>'
                    f'<div class="chips">{"".join(barrio_chips)}</div>'
                    '</div></section>'
                )
    elif p["kind"] in ("municipio", "barrio"):
        provincia_page = next((x for x in PAGES
                               if x["kind"] == "provincia" and x["name"] == provincia), None)
        bits = []
        if provincia_page:
            anchor = anchor_for(slug, provincia_page["slug"], provincia)
            bits.append(f'<a class="chip chip-on" href="{provincia_page["url"]}">{anchor}</a>')
        sib = [x for x in PAGE_BY_PROV.get(provincia, [])
               if x["slug"] != slug and x["kind"] != "provincia"][:8]
        for x in sib:
            anchor = anchor_for(slug, x["slug"], x["name"])
            bits.append(f'<a class="chip chip-on" href="{x["url"]}">{anchor}</a>')
        if bits:
            tambien_html = (
                '<section class="section"><div class="wrap">'
                f'<h2>Otras zonas cercanas a {ciudad}</h2>'
                f'<div class="chips">{"".join(bits)}</div></div></section>'
            )

    # ---- sección "Municipios de {provincia}" (solo con la consolidación activa) ----
    municipios_consolidados_html = ""
    if p["kind"] == "provincia":
        cons = [pg for pg in PAGE_BY_PARENT.get(provincia, []) if pg.get("consolidado")]
        if cons:
            bloques = []
            for pg in cons:
                texto = TEXTOS_CONSOLIDADOS.get(pg["name"])
                if not texto:
                    raise ValueError(f"Falta texto en municipios_consolidados.py para {pg['name']}")
                bloques.append(
                    f'<article class="card" id="mun-{pg["slug"]}">'
                    f'<h3>{cap(kw_natural_for(pg["slug"]))} en {pg["name"]}</h3>'
                    f'<p>{texto}</p>'
                    f'<p><a class="btn alt" href="tel:{PHONE}">Llamar {PHONE}</a></p>'
                    f'</article>'
                )
            municipios_consolidados_html = (
                '<section class="section municipios-consolidados"><div class="wrap">'
                f'<h2>Municipios de {provincia} donde también trabajamos</h2>'
                f'<p>Atendemos estos municipios desde la misma base que {ciudad}, con los mismos equipos y el mismo proceso.</p>'
                f'<div class="grid">{"".join(bloques)}</div>'
                '</div></section>\n'
            )

    # ---- sidebar: "Otras poblaciones de provincia" + provincias cercanas ----
    sidebar_links = []
    for pg in PAGE_BY_PROV.get(provincia, []):
        if pg["slug"] != slug:
            anchor = anchor_for(slug + "-sb", pg["slug"], pg["name"])
            sidebar_links.append(f'<a href="{pg["url"]}">{anchor}</a>')
    sidebar_links = sidebar_links[:12]

    cercanas = []
    ccaa_slug = p["ccaa_slug"]
    for ccaa_name2, ccaa_slug2, provs in CCAA:
        if ccaa_slug2 != ccaa_slug:
            continue
        for prov in provs:
            if prov == provincia:
                continue
            ppage = next((x for x in PAGES
                          if x["kind"] == "provincia" and x["name"] == prov), None)
            if ppage:
                anchor = anchor_for(slug + "-c", ppage["slug"], prov)
                cercanas.append(f'<a href="{ppage["url"]}">{anchor}</a>')
    cercanas = cercanas[:8]

    # Sidebar extra: "Otros barrios" cuando estamos en una landing de barrio
    sidebar_barrios = ""
    if p["kind"] == "barrio":
        otros_b = []
        for x in PAGES:
            if x["kind"] == "barrio" and x["slug"] != slug:
                anchor = anchor_for(slug + "-bb", x["slug"], f"barrio {x['name']}")
                otros_b.append(f'<a href="{x["url"]}">{anchor}</a>')
        otros_b = otros_b[:12]
        if otros_b:
            sidebar_barrios = (
                f'<div class="card"><h3>Otros barrios de Madrid</h3>'
                f'{"".join(otros_b)}'
                f'</div>'
            )

    sidebar_html = f"""<aside class="sidebar">
      <div class="card">
        <h3>Otras poblaciones de {provincia}</h3>
        {''.join(sidebar_links) or '<p>Próximamente.</p>'}
        <p><a class="btn alt" href="/ubicaciones/">Ver todas las ubicaciones</a></p>
      </div>
      {sidebar_barrios}
      <div class="card">
        <h3>Provincias cercanas</h3>
        {''.join(cercanas) or '<p>—</p>'}
      </div>
    </aside>"""

    # ---- breadcrumbs ----
    crumbs = [("Inicio", "/"), ("Ubicaciones", "/ubicaciones/")]
    if p["kind"] in ("municipio", "barrio"):
        provincia_page = next((x for x in PAGES
                               if x["kind"] == "provincia" and x["name"] == provincia), None)
        if provincia_page:
            crumbs.append((provincia, provincia_page["url"]))
    crumbs.append((ciudad, url))

    crumbs_html = '<nav class="crumbs"><div class="wrap">' + " › ".join(
        f'<a href="{u}">{n}</a>' if i < len(crumbs) - 1 else f'<span>{n}</span>'
        for i, (n, u) in enumerate(crumbs)
    ) + "</div></nav>"

    # ---- testimonial ejemplo único ----
    barrios_provincia = LOCAL_NOTES.get(provincia, {}).get("barrios") or ["centro"]
    barrio_t = barrios_provincia[h(slug) % len(barrios_provincia)]
    nombre_test = ["María", "Javier", "Lucía", "Pedro", "Sara", "Andrés",
                   "Inés", "David", "Ana", "Tomás"][h(slug) % 10]
    testimonio = (
        f"\"Tuvimos un incendio en la cocina y el olor llegó a todas las habitaciones. "
        f"En {ciudad} llamamos a {BRAND}, vinieron al día siguiente y a la semana ya "
        f"podíamos volver a casa.\""
    )
    # Sin testimonios de ejemplo: reactivar solo con reseñas reales y consentimiento.
    testimonio_html = ""
    _testimonio_html_ejemplo = f"""<section class="section testimonio"><div class="wrap">
      <p class="eyebrow">Cliente (ejemplo)</p>
      <blockquote class="card">
        <p>{testimonio}</p>
        <footer>— {nombre_test}, {barrio_t} ({ciudad})</footer>
      </blockquote>
    </div></section>"""

    # ---- JSON-LD ----
    jsonld = [
        organization_ld(),
        local_business_ld(ciudad, url),
        service_ld(ciudad),
        howto_local_ld(ciudad, proceso_steps),
        breadcrumb_ld(crumbs),
        faqpage_ld(faq_pairs),
    ]

    # ---- párrafo contextual con enlaces inline naturales ----
    # Anchors variados por hash(slug) para no clonar entre landings.
    contextual_pool = [
        ('cómo actuar en las primeras 72 horas', '/blog/que-hacer-despues-de-un-incendio/'),
        ('eliminar el olor a humo paso a paso', '/blog/como-eliminar-olor-humo/'),
        ('limpiar el hollín sin fijar la mancha', '/blog/limpieza-hollin-paredes/'),
        ('cuánto cuesta una limpieza tras incendio', '/blog/cuanto-cuesta-limpieza-tras-incendio/'),
        ('qué pide el perito del seguro', '/blog/documentacion-perito-seguros/'),
        ('cómo reclamar al seguro', '/blog/como-reclamar-seguro-incendio/'),
        ('cómo evitar que el hollín se fije', '/blog/como-evitar-que-hollin-se-fije/'),
        ('qué hacer con la ropa con olor a humo', '/blog/que-hago-con-la-ropa-con-olor-a-humo/'),
        ('cuánto tarda en limpiarse una casa', '/blog/cuanto-tarda-limpiarse-casa-tras-incendio/'),
        ('necesito vaciar mi piso tras el incendio', '/blog/necesito-vaciar-piso-tras-incendio/'),
    ]
    # 3 enlaces curados por hash(slug), distintos entre sí
    picked = []
    for i in range(3):
        idx = (h("ctx-" + slug) + i * 4) % len(contextual_pool)
        if contextual_pool[idx] not in picked:
            picked.append(contextual_pool[idx])
    # Frase con anchor variado hacia el servicio madre
    servicio_anchor = ANCHOR_TEMPLATES[h("serv-" + slug) % len(ANCHOR_TEMPLATES)].format(
        keyword=KEYWORD, ciudad=ciudad
    )
    contextual = (
        f'<p>Si quieres profundizar antes de llamar, lee '
        f'<a href="{picked[0][1]}">{picked[0][0]}</a>, '
        f'<a href="{picked[1][1]}">{picked[1][0]}</a> o '
        f'<a href="{picked[2][1]}">{picked[2][0]}</a>. '
        f'También puedes ver el detalle de <a href="/servicios/limpieza-tras-incendio/">'
        f'{servicio_anchor}: qué incluye y qué no</a>, y echarle un ojo a la '
        f'<a href="/galeria/">galería de trabajos reales antes y después</a>.</p>'
    )

    # ---- bloque "Guías del blog" para link juice landing → posts ----
    # Selección curada: si la landing es Madrid/Barcelona/Málaga enlaza al
    # post específico de esa ciudad además de 3 generales rotados por hash.
    from posts import POSTS as _POSTS  # import local para evitar ciclo
    blog_links = []
    # Post de ciudad si existe (Madrid, Barcelona, Málaga)
    city_post = next((p for p in _POSTS if p.get("city") == ciudad), None)
    if city_post:
        blog_links.append((f"/blog/{city_post['slug']}/", city_post["title"]))
    # 3-4 posts generales (rotación por hash para no clonar)
    generales = [p for p in _POSTS if p["category"] in ("general", "seguros")]
    for i in range(4 if not city_post else 3):
        pg_post = generales[(h("blog-" + slug) + i * 7) % len(generales)]
        link = (f"/blog/{pg_post['slug']}/", pg_post["title"])
        if link not in blog_links:
            blog_links.append(link)
    guias_html = (
        '<section class="section guias-blog"><div class="wrap">'
        f'<h2>Guías y consejos relacionados</h2>'
        '<div class="grid guias-grid">'
        + "".join(
            f'<a class="card guia-card" href="{href}">'
            f'<span class="eyebrow">Guía</span>'
            f'<h3>{title}</h3>'
            f'<span class="ver-mas">Leer →</span></a>'
            for href, title in blog_links
        )
        + '</div></div></section>'
    )

    # ---- bloque visible de delegación física (NAP) si existe ----
    delegacion_html = ""
    deleg = DELEGACIONES.get(ciudad)
    if deleg:
        dir_linea = deleg["calle"]
        if deleg.get("distrito"):
            dir_linea += f", {deleg['distrito']}"
        dir_linea += f", {deleg['cp']} {ciudad}"
        delegacion_html = (
            '<section class="section delegacion"><div class="wrap">'
            '<p class="eyebrow">Delegación local</p>'
            f'<h2>Estamos en {ciudad}</h2>'
            f'<p>No somos un número de teléfono lejano: tenemos base física en '
            f'{ciudad}. Esto nos permite llegar antes y conocer de primera mano '
            f'cómo son las viviendas y los edificios de la zona.</p>'
            '<address class="delegacion-card">'
            f'<strong>{BRAND} · {ciudad}</strong><br>'
            f'{dir_linea}<br>'
            f'<a href="tel:{PHONE}">{PHONE}</a>'
            '</address>'
            '</div></section>'
        )

    head = head_block(title, desc, url,
                      og_image=f"/{hero_photo}",
                      extra_jsonld=jsonld,
                      preload_image=f"/{hero_photo}")
    body = f"""{header_html()}
{crumbs_html}
<main id="contenido" tabindex="-1">
<section class="hero hero-local">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">{provincia} · {ccaa}</p>
      <h1>{h1}</h1>
      <p class="lead">{intro}</p>
      <img class="hero-img" src="/{urlsafe(hero_photo)}"
        alt="{cap(kwn)} en {ciudad}: {ALT_SCENES[h('alt-' + slug) % len(ALT_SCENES)].lower()} ({kw_var}, {provincia})"
        width="800" height="450" loading="eager" fetchpriority="high">
      <div class="cta-row">
        <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a>
        <a class="btn alt" href="https://wa.me/{PHONE_INTL}">WhatsApp</a>
      </div>
    </div>
    {form_block(url)}
  </div>
</section>

{featured_snippet}

<section class="section">
  <div class="wrap layout-with-sidebar">
    <article class="article">
      <p class="eyebrow">{KEYWORD} en {ciudad}</p>
      <h2>Qué hacemos en {ciudad} tras un incendio</h2>
      {body_html}
      <h2>Zonas de cobertura en {ciudad}</h2>
      <p>{cobertura}</p>
      {zonas_lista_html}
      {"" if manual else f"<p>{KW_SECUNDARIAS[h(slug) % len(KW_SECUNDARIAS)].capitalize()}, {KW_SECUNDARIAS[(h(slug)+3) % len(KW_SECUNDARIAS)]} o {KW_SECUNDARIAS[(h(slug)+7) % len(KW_SECUNDARIAS)]}: cualquier escenario lo cubrimos con el mismo proceso técnico.</p>"}
      {contextual}
    </article>
    {sidebar_html}
  </div>
</section>

{delegacion_html}

{testimonio_html}

<section class="section faqs"><div class="wrap">
  <h2>La gente también pregunta — {ciudad}</h2>
  {faq_html}
  <p class="faq-more"><a href="/faq/">Ver todas las preguntas frecuentes →</a> · <a href="/galeria/">Ver trabajos reales →</a> · <a href="/blog/">Ir al blog completo →</a></p>
</div></section>

{tambien_html}
{municipios_consolidados_html}{barrios_section}

{guias_html}

<section class="section cta-band"><div class="wrap" style="text-align:center">
  <h2>¿Has tenido un incendio en {ciudad}?</h2>
  <p>Llámanos y te valoramos hoy mismo, sin compromiso.</p>
  <div class="cta-row" style="justify-content:center">
    <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a>
    <a class="btn alt" href="https://wa.me/{PHONE_INTL}">WhatsApp</a>
  </div>
</div></section>

</main>
{footer_html()}"""
    return head + body


def render_home() -> str:
    url = "/"
    title = f"Limpieza tras incendio: empresa urgente | {BRAND_SHORT}"
    desc = (f"Limpieza tras incendio con respuesta en 24h: hollín, humo, olor a quemado y "
            f"documentación para el seguro. Llámanos al {PHONE} y te valoramos hoy.")
    jsonld = [organization_ld(), website_ld(), local_business_ld("España", "/"),
              breadcrumb_ld([("Inicio", "/")])]
    head = head_block(title, desc, url, extra_jsonld=jsonld)

    # FAQ de la home (genérica, sin {city})
    home_faq = [
        ("¿Cuánto tarda una limpieza después de incendio?",
         "Depende del tamaño y del tipo de fuego. Una cocina pequeña suele estar lista en dos o tres días. Un piso completo, entre cinco y diez. Un local o nave, según la superficie y lo que se haya quemado dentro. Tras la primera visita le damos plazo cerrado, no “depende”."),
        ("¿Trabajáis con todas las compañías de seguros?",
         "Sí. Preparamos la documentación en el formato que pide cada perito: memoria con fotos antes y después, desglose por estancias e inventario de lo perdido. Si la aseguradora pone trabas, hablamos directamente con ellos. Las grandes ―Mapfre, Mutua, AXA, Aegon― la han aceptado sin pegas."),
        ("¿Hace falta sacar las cosas antes de que vengáis?",
         "No, mejor no toque nada. Cuanto menos se mueva antes de la valoración, mejor para el seguro. Llegamos, fotografiamos, protegemos lo que no va a tocarse y empezamos. Lo que haya que retirar lo inventariamos pieza a pieza."),
        ("¿Eliminar el olor a humo está incluido?",
         "Sí, siempre. Tras la limpieza física hacemos ozonización o tratamiento con hidroxilo en cada estancia. Si pasadas 48 horas detecta cualquier olor residual, volvemos sin cobrar. Forma parte del trato, no es una cláusula."),
        ("¿Trabajáis solo en grandes incendios?",
         "No. La mitad de los avisos que nos llegan son cocinas pequeñas: una freidora, una vela olvidada, un cargador que se quemó por la noche. El proceso técnico es el mismo, solo cambia el tiempo."),
        ("¿Cuánto cuesta?",
         "La visita técnica es gratuita y sin compromiso. Subimos, miramos, le explicamos lo que vamos a hacer y le damos presupuesto cerrado antes de empezar. Si lo cubre su seguro, gestionamos el cobro con la compañía y a usted le ahorramos el papeleo."),
    ]
    home_faq_html = "".join(
        f'<details class="card"><summary><h3>{q}</h3></summary><p>{a}</p></details>'
        for q, a in home_faq
    )
    jsonld.append(faqpage_ld(home_faq))

    # Re-render head con FAQ incluido + preload de la imagen LCP del hero
    head = head_block(title, desc, url, extra_jsonld=jsonld,
                      preload_image=f"/{HERO_POOL[0]}")

    # Selección destacada de provincias (las 8 capitales / provincias top)
    destacadas = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Málaga",
                  "Zaragoza", "Murcia", "Toledo"]
    dest_html = ""
    for d in destacadas:
        pg = next((x for x in PAGES
                   if x["kind"] == "provincia" and x["name"] == d), None)
        if pg:
            dest_html += f'<a class="chip chip-on" href="{pg["url"]}">→ {d}</a>'

    # Quiénes somos: delegaciones reales de data.py, enlazadas a su landing
    deleg_parts = []
    for ciudad_d, info in DELEGACIONES.items():
        pg = next((x for x in PAGES if x["kind"] == "provincia" and x["name"] == ciudad_d), None)
        label = f"{ciudad_d} ({info['distrito']})" if info.get("distrito") else ciudad_d
        deleg_parts.append(f'<a href="{pg["url"]}">{label}</a>' if pg else label)
    deleg_html = ", ".join(deleg_parts[:-1]) + " y " + deleg_parts[-1] if len(deleg_parts) > 1 else "".join(deleg_parts)

    # Casos reales: el post de Móstoles (con fecha) + dos pares antes/después de la galería
    casos = []
    post_mostoles = next((p for p in POSTS if p["slug"] == "limpieza-despues-incendio-suelo-porcelanico-mostoles"), None)
    if post_mostoles:
        casos.append((
            f"/blog/{post_mostoles['slug']}/",
            "assets/limpieza-despues-incendio-suelo-porcelanico-mostoles.webp",
            f"Móstoles · {fecha_es(post_mostoles['published'])}",
            post_mostoles["title"],
        ))
    for ciudad_c in ["Madrid", "Barcelona"]:
        if ciudad_c in INTERVENCIONES:
            casos.append((
                "/galeria/",
                INTERVENCIONES[ciudad_c][1],
                f"{ciudad_c} · antes/después",
                f"Intervención en {ciudad_c}: cocina y salón tras incendio doméstico. Limpieza de hollín, ozonización y entrega para el seguro.",
            ))
    casos_html = "".join(
        f'    <a class="card guia-card" href="{href}"><img src="/{urlsafe(img)}" alt="Limpieza tras incendio: {eyebrow}" width="800" height="450" loading="lazy" style="width:100%;height:auto;border-radius:8px;margin-bottom:10px"><span class="eyebrow">{eyebrow}</span><h3>{titulo}</h3><span class="ver-mas">Ver →</span></a>\n'
        for href, img, eyebrow, titulo in casos
    )

    # Lista completa de provincias por comunidad autónoma
    prov_html = ""
    for ccaa_name, _ccaa_slug, _provs in CCAA:
        provs = [x for x in PAGES if x["kind"] == "provincia" and x["ccaa"] == ccaa_name]
        if not provs:
            continue
        chips = "".join(f'<a class="chip" href="{x["url"]}">{x["name"]}</a>' for x in provs)
        prov_html += f'  <p class="small" style="margin:12px 0 0"><strong>{ccaa_name}</strong></p>\n  <div class="chips">{chips}</div>\n'

    body = f"""{header_html()}
<main id="contenido" tabindex="-1">
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Horario: {HORARIO_TEXTO}</p>
      <h1>Limpieza tras incendio: hollín, humo y olor fuera</h1>
      <p class="lead">Tras un incendio, lo último que necesita es lidiar con bayetas, ambientadores y peritos. Subimos a su casa o local, miramos en serio lo que ha pasado y empezamos a trabajar. La memoria para el seguro la entregamos nosotros. Usted descansa.</p>
      <img class="hero-img" src="/{urlsafe(HERO_POOL[0])}" alt="Operario de Limpiezas de Incendios Alpha retirando hollín de una pared tras un incendio doméstico" width="800" height="450" loading="eager" fetchpriority="high">
      <div class="cta-row">
        <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a>
        <a class="btn alt" href="https://wa.me/{PHONE_INTL}">WhatsApp</a>
      </div>
    </div>
    {form_block("/")}
  </div>
</section>

<section class="trust-strip"><div class="wrap">
  <p class="eyebrow">Trabajamos con tu aseguradora</p>
  <div class="trust-logos">
{"".join(f'    <img src="/{urlsafe(src)}" alt="Logo de {name}, aseguradora con la que trabajamos" width="120" height="48" loading="lazy">' + chr(10) for name, src in ASEGURADORAS)}  </div>
</div></section>

<section class="stats-strip"><div class="wrap">
  <div class="stat"><strong>24h</strong><span>Primera valoración</span></div>
  <div class="stat"><strong>72h</strong><span>Fase crítica</span></div>
  <div class="stat"><strong>0€</strong><span>Visita técnica</span></div>
  <div class="stat"><strong>30+</strong><span>Provincias atendidas</span></div>
</div></section>

<section class="section"><div class="wrap">
  <h2>Qué hacemos en una limpieza tras incendio</h2>
  <div class="grid service-list">
    <article class="card"><p class="eyebrow">01</p><h3>Hollín y humo</h3><p>Lo retiramos por capas, primero en seco. Si pasamos un trapo húmedo el primer día, la mancha se queda en el yeso. Por eso vamos despacio y con método.</p></article>
    <article class="card"><p class="eyebrow">02</p><h3>Olor a quemado</h3><p>Ozonización o hidroxilo en cada estancia, hasta que la nariz no encuentra nada. Si a las 48 horas vuelve a oler, regresamos sin cobrar.</p></article>
    <article class="card"><p class="eyebrow">03</p><h3>Cocina incendiada</h3><p>Desengrasamos campana, muebles altos, techos y azulejos. Lo que se recupera, vuelve a estar útil. Lo que no, le decimos qué reformista lo arregla.</p></article>
    <article class="card"><p class="eyebrow">04</p><h3>Vivienda quemada</h3><p>Trabajamos por estancias. Primero cocina y baño, después dormitorios, al final el resto. Para que vuelva a dormir en casa antes de lo que cree.</p></article>
  </div>
</div></section>

<section class="section critical"><div class="wrap critical-stack">
  <article class="critical-text">
    <p class="eyebrow">Primeras 72 horas</p>
    <h2>El hollín es ácido. Y tiene prisa.</h2>
    <p>En las primeras horas tras un incendio, los restos de combustión empiezan a meterse dentro del yeso, del papel, de la ropa que estaba en el armario cerrado. Pase tres días sin tratar la vivienda y el olor ya no se va con productos normales: hay que arrancarlo. Por eso lo razonable es llamar pronto, aunque sea solo para que pasemos a echar un vistazo y valorar.</p>
    <p><a class="btn" href="/servicios/limpieza-tras-incendio/">Ver el servicio detallado</a></p>
  </article>
  <figure class="stone-wall-figure">
    <img src="/assets/limpieza-pared-piedra-hollin-chimenea.webp"
      alt="Limpieza despues de incendio: pared de piedra natural cubierta de hollín durante el proceso de descontaminación profesional. A la derecha la zona ya tratada, a la izquierda todavía con la capa de carbón ácido por retirar."
      width="800" height="1000" loading="lazy">
    <figcaption>Antes y durante, en la misma pared: la limpieza del hollín avanza por zonas.</figcaption>
  </figure>
</div></section>

<section class="section quienes-somos"><div class="wrap">
  <p class="eyebrow">Quiénes somos</p>
  <h2>Una empresa de limpieza de incendios con sede en Madrid y equipos en {len(DELEGACIONES)} ciudades</h2>
  <p>{BRAND} limpia y descontamina viviendas, comunidades de vecinos, locales y naves después de un incendio. No reformamos ni pintamos: retiramos el hollín, tratamos el olor a humo y entregamos la memoria fotográfica que pide el perito del seguro. La sede está en {DIRECCION} y atendemos {HORARIO_FRASE}.</p>
  <ul class="quienes-list">
    <li><strong>Responsable técnica:</strong> <a href="{AUTHOR_SLUG}">{AUTHOR}</a>, {AUTHOR_ROLE.lower()}. Coordina las intervenciones y revisa los contenidos técnicos de esta web. <a href="/equipo/">Ver el equipo →</a></li>
    <li><strong>Delegaciones:</strong> {deleg_html}.</li>
    <li><strong>Seguro de responsabilidad civil profesional</strong> y documentación en el formato que pide cada aseguradora.</li>
    <li><strong>Visita técnica gratuita</strong> y presupuesto cerrado antes de empezar. Si en las 48 horas siguientes a la entrega queda olor, volvemos sin cobrar.</li>
  </ul>
</div></section>
<section class="section casos-reales"><div class="wrap">
  <p class="eyebrow">Trabajos reales</p>
  <h2>Tres intervenciones recientes</h2>
  <div class="grid guias-grid">
{casos_html}  </div>
  <p><a class="btn alt" href="/galeria/">Ver la galería completa antes/después</a></p>
</div></section>
<section class="section"><div class="wrap">
  <h2>Provincias destacadas donde operamos</h2>
  <div class="chips">{dest_html}</div>
  <h3 style="margin-top:22px">Todas las provincias, por comunidad autónoma</h3>
{prov_html}  <p><a class="btn alt" href="/ubicaciones/">Ver todas las ubicaciones, municipios y distritos</a></p>
</div></section>

<section class="section faqs"><div class="wrap">
  <h2>Preguntas frecuentes</h2>
  {home_faq_html}
  <p class="faq-more"><a href="/faq/">Ver todas las preguntas frecuentes →</a></p>
</div></section>

<section class="section guias-blog"><div class="wrap">
  <h2>Guías del blog</h2>
  <p>Lo que más se busca: cómo eliminar el olor a humo, qué hacer en las primeras 72h, cuánto cuesta una limpieza tras incendio, qué pide el perito del seguro.</p>
  <div class="grid guias-grid">
    <a class="card guia-card" href="/blog/que-hacer-despues-de-un-incendio/"><span class="eyebrow">Guía</span><h3>Qué hacer después de un incendio en casa</h3><span class="ver-mas">Leer →</span></a>
    <a class="card guia-card" href="/blog/como-eliminar-olor-humo/"><span class="eyebrow">Guía</span><h3>Cómo eliminar el olor a humo</h3><span class="ver-mas">Leer →</span></a>
    <a class="card guia-card" href="/blog/cuanto-cuesta-limpieza-tras-incendio/"><span class="eyebrow">Guía</span><h3>Cuánto cuesta una limpieza tras incendio</h3><span class="ver-mas">Leer →</span></a>
    <a class="card guia-card" href="/blog/seguro-cubre-limpieza-incendio/"><span class="eyebrow">Seguros</span><h3>¿La limpieza tras incendio la cubre el seguro?</h3><span class="ver-mas">Leer →</span></a>
  </div>
  <p style="margin-top:18px"><a class="btn alt" href="/blog/">Ver las {len(POSTS)} guías del blog →</a></p>
</div></section>

<section class="section video-teaser"><div class="wrap">
  <p class="eyebrow">En movimiento</p>
  <h2>Mira a nuestro equipo trabajando</h2>
  <p>50 segundos de intervención real en una vivienda particular: hollín y olor a humo fuera, sin trucos de cámara.</p>
  <a class="video-teaser-thumb" href="/galeria/#video" aria-label="Ver vídeo de intervención real">
    <img src="/assets/intervencion-limpieza-poster.webp"
      alt="Fotograma del vídeo de intervención: equipo de Limpiezas de Incendios Alpha retirando hollín en una vivienda particular"
      width="720" height="1280" loading="lazy">
    <span class="play-icon" aria-hidden="true">▶</span>
    <span class="video-duration">0:50</span>
  </a>
</div></section>

</main>
{footer_html()}"""
    return head + body


def render_servicio_madre() -> str:
    url = "/servicios/limpieza-tras-incendio/"
    title = "Limpieza tras incendio: qué incluye el servicio | Alpha"
    desc = (f"Servicio profesional de {KEYWORD.lower()}: hollín, humo, olor, "
            f"cocina, vivienda y documentación para el seguro. Atención al {PHONE}.")
    crumbs = [("Inicio", "/"), ("Servicio", url)]
    jsonld = [organization_ld(), service_ld("España"),
              local_business_ld("España", url),
              breadcrumb_ld(crumbs)]
    head = head_block(title, desc, url, extra_jsonld=jsonld)

    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <span>Servicio</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Servicio</p>
      <h1>{KEYWORD}: el servicio explicado</h1>
      <p class="lead">Esto es lo único que hacemos: limpiar y descontaminar viviendas, locales y naves tras un incendio. No reformamos paredes, no reparamos electrodomésticos, no echamos pintura nueva. Cada cosa con su especialista. Lo nuestro es el hollín, el olor a humo y la memoria para el seguro.</p>
      <div class="cta-row">
        <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a>
        <a class="btn alt" href="https://wa.me/{PHONE_INTL}">WhatsApp</a>
      </div>
    </div>
    {form_block(url)}
  </div>
</section>

<section class="section"><div class="wrap article">
  <h2>Qué hay dentro del precio</h2>
  <ul>
    <li><strong>Subimos a verlo, gratis.</strong> Sin compromiso. Si no contrata, no pasa nada.</li>
    <li><strong>Hacemos la documentación previa</strong>: fotos por estancias, descripción del daño y plan de actuación por escrito.</li>
    <li><strong>Limpieza de hollín por capas</strong>: techos, paredes y suelos. Cambia el método según se quemara aceite, plástico o cuadro eléctrico. Nuestro técnico lo ve al pasar la mano.</li>
    <li><strong>Olor a humo</strong>: ozonización o hidroxilo en cada estancia hasta que la nariz no encuentra nada.</li>
    <li><strong>Cocinas incendiadas</strong>: desengrasamos campana, muebles altos, baldas, exteriores de electrodomésticos y azulejos.</li>
    <li><strong>Textiles aparte</strong>: ropa, cortinas, sofás, alfombras. Inventario pieza a pieza y proceso especializado, nunca en tintorería normal.</li>
    <li><strong>Memoria final para el seguro</strong>: fotos antes y después, desglose por estancia y resumen ejecutivo que el perito lee en diez minutos.</li>
  </ul>

  <h2>Lo que no hacemos (y le decimos quién sí)</h2>
  <p>Hay tres cosas que no son lo nuestro, y preferimos decirlas claras antes de empezar.</p>
  <ul>
    <li>No reformamos ni pintamos. Si una pared está calcinada hay que tirarla y reponerla; le indicamos qué reformista o pintor lo hace. Cuando termine, volvemos a entregar todo limpio.</li>
    <li>No reparamos electrodomésticos. Limpiamos el exterior y dejamos los aparatos para que los revise el SAT correspondiente. Tocarlos antes invalida la garantía.</li>
    <li>No hacemos peritaciones de seguro. Eso es trabajo del perito de la compañía. Lo que sí hacemos es entregarle la documentación tan bien preparada que su trabajo se reduce a la mitad.</li>
  </ul>

  <h2>Las primeras 72 horas</h2>
  <p>El hollín tras un incendio es ácido. En las primeras horas empieza a meterse en el yeso, en la madera, en el textil del armario cerrado. En 48 ó 72 horas más empieza a corroer metales, daña la electrónica que estaba dentro y fija un olor que ya no se va con limpieza normal. Cuanto antes intervenimos, menos pierde el seguro y menos se desgasta usted.</p>

  <h2>Cómo trabajamos, paso a paso</h2>
  <ol>
    <li><strong>Llamada</strong>. Marca el {PHONE} o nos escribe por WhatsApp. Le contestamos en menos de una hora durante el día.</li>
    <li><strong>Visita técnica</strong>. Subimos, miramos y fotografiamos. Sin compromiso. Sin coste.</li>
    <li><strong>Presupuesto cerrado</strong>. Nada de “depende”: cifra firme, plazo firme.</li>
    <li><strong>Limpieza por estancias</strong>. Primero lo crítico para que pueda volver a vivir antes. El resto, en orden.</li>
    <li><strong>Entrega</strong>. Comprobamos olor con medidor en cada habitación, fotos finales y memoria en PDF.</li>
    <li><strong>Garantía</strong>. Si en las 48 horas siguientes detecta cualquier olor residual, volvemos sin cobrar.</li>
  </ol>

  <p><a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a></p>
</div></section>

<section class="section"><div class="wrap">
  <h2>¿Dónde damos servicio?</h2>
  <p>Atendemos en 8 comunidades autónomas, con landing propia por capital y municipios principales. Algunas ubicaciones destacadas:</p>
  <div class="chips">
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-madrid/">Limpieza tras incendio en Madrid</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-barcelona/">Empresa de limpieza en Barcelona</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-valencia/">Limpieza profesional en Valencia</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-sevilla/">Hollín, humo y olor en Sevilla</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-malaga/">Servicio en Málaga</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-zaragoza/">Limpieza post incendio en Zaragoza</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-murcia/">Atendemos en Murcia</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-toledo/">Limpieza de hollín en Toledo</a>
  </div>
  <p><a class="btn alt" href="/ubicaciones/">Ver las 113 ubicaciones</a></p>
</div></section>

<section class="section guias-blog"><div class="wrap">
  <h2>Antes de llamarnos, quizá te sirva leer</h2>
  <div class="grid guias-grid">
    <a class="card guia-card" href="/blog/que-hacer-despues-de-un-incendio/"><span class="eyebrow">Guía</span><h3>Qué hacer después de un incendio</h3><span class="ver-mas">Leer →</span></a>
    <a class="card guia-card" href="/blog/como-eliminar-olor-humo/"><span class="eyebrow">Guía</span><h3>Cómo eliminar el olor a humo</h3><span class="ver-mas">Leer →</span></a>
    <a class="card guia-card" href="/blog/cuanto-cuesta-limpieza-tras-incendio/"><span class="eyebrow">Guía</span><h3>Cuánto cuesta</h3><span class="ver-mas">Leer →</span></a>
    <a class="card guia-card" href="/blog/documentacion-perito-seguros/"><span class="eyebrow">Seguros</span><h3>Qué pide el perito tras un incendio</h3><span class="ver-mas">Leer →</span></a>
  </div>
  <p><a href="/faq/">Ver FAQ completa →</a> · <a href="/galeria/">Galería de intervenciones →</a></p>
</div></section>

</main>
{footer_html()}"""
    return head + body


def render_ubicaciones() -> str:
    url = "/ubicaciones/"
    title = f"Ubicaciones | {KEYWORD} | Alpha"
    desc = f"Listado completo de provincias, municipios y barrios donde damos servicio de {KEYWORD.lower()}."
    crumbs = [("Inicio", "/"), ("Ubicaciones", url)]
    jsonld = [organization_ld(), breadcrumb_ld(crumbs)]
    head = head_block(title, desc, url, extra_jsonld=jsonld)

    n_provs = sum(1 for p in PAGES if p["kind"] == "provincia")
    n_muns = sum(1 for p in PAGES if p["kind"] == "municipio")
    n_barr = sum(1 for p in PAGES if p["kind"] == "barrio")

    # Cards de delegaciones físicas, enlazando a su landing + Google Maps.
    n_deleg = len(DELEGACIONES)
    deleg_items = []
    for ciudad_d, deleg in DELEGACIONES.items():
        pg = next((x for x in PAGES
                   if x["kind"] == "provincia" and x["name"] == ciudad_d), None)
        dir_linea = deleg["calle"]
        if deleg.get("distrito"):
            dir_linea += f", {deleg['distrito']}"
        dir_linea += f", {deleg['cp']} {ciudad_d}"
        h3 = (f'<a href="{pg["url"]}">{ciudad_d}</a>' if pg else ciudad_d)
        deleg_items.append(
            f'<div class="deleg-item">'
            f'<h3>{h3}</h3>'
            f'<address>{dir_linea}<br><a href="tel:{PHONE}">{PHONE}</a></address>'
            f'</div>'
        )
    delegaciones_cards = "".join(deleg_items)

    # Bloques por CCAA: cabecera grande con número + nombre + métricas;
    # provincias en grid de cards con sus municipios como chips.
    bloques = []
    for idx, (ccaa_name, ccaa_slug, provs) in enumerate(CCAA, 1):
        prov_cards = []
        ccaa_muns = 0
        ccaa_barr = 0
        for prov in provs:
            ppage = next((x for x in PAGES
                          if x["kind"] == "provincia" and x["name"] == prov), None)
            children = [c for c in PAGE_BY_PROV.get(prov, []) if c["kind"] != "provincia"]
            muns = [c for c in children if c["kind"] == "municipio"]
            barrs = [c for c in children if c["kind"] == "barrio"]
            ccaa_muns += len(muns)
            ccaa_barr += len(barrs)

            chips = []
            for c in muns + barrs:
                label = ("Barrio " + c["name"]) if c["kind"] == "barrio" else c["name"]
                chips.append(f'<a class="chip chip-on" href="{c["url"]}">{label}</a>')
            chips_html = (
                f'<div class="chips">{"".join(chips)}</div>'
                if chips else '<p class="small">Atendemos toda la provincia desde la capital.</p>'
            )
            stats = f'<span class="loc-stat">{len(muns)} municipios</span>'
            if barrs:
                stats += f' · <span class="loc-stat">{len(barrs)} barrios</span>'
            prov_cards.append(
                f'<article class="card loc-prov">'
                f'<header class="loc-prov-head">'
                f'<h3><a href="{ppage["url"]}">{prov}</a></h3>'
                f'<p class="small">{stats}</p>'
                f'</header>'
                f'{chips_html}'
                f'<p><a class="ver-landing" href="{ppage["url"]}">Ver landing de {prov} →</a></p>'
                f'</article>'
            )
        bloques.append(f"""<section class="section loc-ccaa">
  <div class="wrap">
    <div class="loc-ccaa-head">
      <span class="loc-num">{idx:02d}</span>
      <div>
        <p class="eyebrow">Comunidad autónoma</p>
        <h2>{ccaa_name}</h2>
        <p class="small loc-meta">{len(provs)} provincia{'s' if len(provs)>1 else ''} · {ccaa_muns} municipios · {ccaa_barr} barrios</p>
      </div>
    </div>
    <div class="grid loc-prov-grid">{"".join(prov_cards)}</div>
  </div>
</section>""")

    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <span>Ubicaciones</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">Cobertura</p>
  <h1>Ubicaciones donde hacemos {KEYWORD.lower()}</h1>
  <p class="lead">Atendemos en {len(CCAA)} comunidades autónomas, con landing propia por provincia, principales municipios y barrios. Antes de elegir tu ciudad puedes mirar <a href="/servicios/limpieza-tras-incendio/">qué incluye nuestro servicio</a> y <a href="/galeria/">ver trabajos reales antes/después</a>.</p>
  <div class="loc-totals">
    <div class="loc-total"><strong>{len(CCAA)}</strong><span>Comunidades</span></div>
    <div class="loc-total"><strong>{n_provs}</strong><span>Provincias</span></div>
    <div class="loc-total"><strong>{n_muns}</strong><span>Municipios</span></div>
    <div class="loc-total"><strong>{n_barr}</strong><span>Barrios Madrid</span></div>
  </div>
  <div class="loc-search">
    <input type="search" id="loc-search-input" placeholder="Busca tu ciudad, municipio o barrio…" autocomplete="off" aria-label="Buscar ubicación">
    <p class="small loc-search-count" id="loc-search-count" aria-live="polite"></p>
  </div>
</div></section>

<section class="section delegacion"><div class="wrap">
  <p class="eyebrow">Delegaciones</p>
  <h2>Dónde tenemos base física</h2>
  <p>Estas son nuestras {n_deleg} delegaciones. Desde ellas salen los equipos: por eso llegamos antes y conocemos de primera mano cómo son las viviendas y los edificios de cada zona.</p>
  <div class="grid delegaciones-grid">{delegaciones_cards}</div>
</div></section>

{"".join(bloques)}
</main>
<script>
(function(){{
  var input = document.getElementById("loc-search-input");
  var counter = document.getElementById("loc-search-count");
  if (!input) return;
  var ccaas = Array.from(document.querySelectorAll(".loc-ccaa"));
  function norm(s){{ return (s||"").toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,""); }}
  function filter(){{
    var q = norm(input.value.trim());
    var totalVisible = 0;
    ccaas.forEach(function(sec){{
      var anyVisible = false;
      sec.querySelectorAll(".loc-prov").forEach(function(card){{
        var hay = norm(card.textContent);
        var match = !q || hay.indexOf(q) !== -1;
        card.style.display = match ? "" : "none";
        if (match) anyVisible = true, totalVisible++;
      }});
      sec.style.display = anyVisible ? "" : "none";
    }});
    if (counter) counter.textContent = q
      ? (totalVisible + " ubicaci" + (totalVisible === 1 ? "ón" : "ones") + " coinciden")
      : "";
  }}
  input.addEventListener("input", filter);
}})();
</script>
{footer_html()}"""
    return head + body


def render_404() -> str:
    url = "/404.html"
    title = "Página no encontrada | " + BRAND
    desc = "La página que buscas no existe. Vuelve al inicio o consulta las ubicaciones donde damos servicio."
    head = head_block(title, desc, "/404.html",
                      extra_jsonld=[organization_ld()])
    body = f"""{header_html()}
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap" style="text-align:center">
  <p class="eyebrow">Error 404</p>
  <h1>Esta página no existe</h1>
  <p class="lead">No hemos encontrado lo que buscas. Si has tenido un incendio y necesitas ayuda urgente:</p>
  <div class="cta-row" style="justify-content:center">
    <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a>
    <a class="btn alt" href="/">Volver al inicio</a>
    <a class="btn alt" href="/ubicaciones/">Ver ubicaciones</a>
  </div>
</div></section>
</main>
{footer_html()}"""
    return head + body


# ----------------------------------------------------------- sitemap --

def _lastmod_url(u: str) -> str:
    post = next((p for p in POSTS if u == f"/blog/{p['slug']}/"), None)
    if post:
        return post["updated"]
    rel = "index.html" if u == "/" else u.strip("/") + "/index.html"
    return lastmod_for(rel)

def render_sitemap() -> str:
    urls = ["/", "/servicios/limpieza-tras-incendio/", "/ubicaciones/",
            "/blog/", "/galeria/", "/faq/",
            "/equipo/", "/equipo/marta-magali/",
            "/aviso-legal/", "/privacidad/", "/cookies/"]
    for post in POSTS:
        urls.append(f"/blog/{post['slug']}/")
    for p in PAGES:
        if p.get("consolidado"):
            continue
        urls.append(p["url"])

    parts = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        if u == "/":
            prio = "1.0"
        elif "/limpieza-despues-de-incendio-" in u:
            # Ciudades principales: 0.9, resto: 0.8
            prio = "0.9" if any(c in u for c in ["-madrid/", "-barcelona/", "-valencia/"]) else "0.8"
        elif "/blog/" in u:
            # Posts: 0.7
            prio = "0.7"
        else:
            # Secciones: 0.6
            prio = "0.6"
        parts.append(
            f"<url><loc>{DOMAIN}{u}</loc><lastmod>{_lastmod_url(u)}</lastmod>"
            f"<changefreq>weekly</changefreq><priority>{prio}</priority></url>"
        )
    parts.append("</urlset>")
    return "\n".join(parts)


def render_robots() -> str:
    return f"""# robots.txt — {BRAND}
User-agent: *
Allow: /

# Bots de IA — permisos explícitos
User-agent: GPTBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: anthropic-ai
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: CCBot
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: cohere-ai
Allow: /
User-agent: Bytespider
Allow: /

Sitemap: {DOMAIN}/sitemap.xml
"""


def render_llms() -> str:
    lines = [
        f"# {BRAND}",
        "",
        f"> Empresa especializada en {KEYWORD.lower()}: hollín, humo, olor y descontaminación tras incendio. Operamos en 8 comunidades autónomas de España.",
        "",
        f"- Web: {DOMAIN}/",
        f"- Teléfono: {PHONE}",
        f"- WhatsApp: https://wa.me/{PHONE_INTL}",
        f"- Email: {EMAIL}",
        f"- Horario: {HORARIO_TEXTO}",
        "",
        "## Servicio",
        f"- [{KEYWORD}]({DOMAIN}/servicios/limpieza-tras-incendio/): qué incluye, qué no incluye, cómo trabajamos.",
        "",
        "## Ubicaciones principales",
    ]
    for p in PAGES:
        if p["kind"] == "provincia":
            lines.append(f"- [{p['name']}]({DOMAIN}{p['url']})")
    lines += ["", "## Blog"]
    for post in POSTS:
        lines.append(f"- [{post['title']}]({DOMAIN}/blog/{post['slug']}/): {post['meta'][:120]}")
    lines += [
        "",
        "## Información de la empresa",
        "- Servicio: solo limpieza y descontaminación tras incendio. No reformamos, no reparamos.",
        "- Respuesta 24h en las primeras 72 horas tras el incendio.",
        "- Documentación lista para el seguro: fotos antes/después y memoria por estancias.",
    ]
    return "\n".join(lines) + "\n"


def render_htaccess() -> str:
    return f"""# .htaccess — {BRAND}

DirectoryIndex index.html

# Forzar HTTPS
RewriteEngine On
RewriteCond %{{HTTPS}} !=on
RewriteRule ^ https://%{{HTTP_HOST}}%{{REQUEST_URI}} [L,R=301]

# Redirect www → sin www
RewriteCond %{{HTTP_HOST}} ^www\\.(.+)$ [NC]
RewriteRule ^ https://%1%{{REQUEST_URI}} [L,R=301]

# 301 de URLs antiguas → nueva arquitectura
RewriteRule ^provincias/([a-z0-9-]+)/?$ /{KEYWORD_SLUG}-$1/ [L,R=301]
RewriteRule ^localidades/([a-z0-9-]+)/?$ /{KEYWORD_SLUG}-$1/ [L,R=301]
RewriteRule ^zonas/([a-z0-9-]+)/?$ /ubicaciones/ [L,R=301]
RewriteRule ^barrios/madrid/([a-z0-9-]+)/?$ /{KEYWORD_SLUG}-madrid-$1/ [L,R=301]
RewriteRule ^barrios/valencia/([a-z0-9-]+)/?$ /{KEYWORD_SLUG}-valencia-$1/ [L,R=301]
RewriteRule ^servicios/eliminacion-humo-hollin/?$ /servicios/limpieza-tras-incendio/ [L,R=301]
RewriteRule ^servicios/limpieza-cocina-incendiada/?$ /servicios/limpieza-tras-incendio/ [L,R=301]
RewriteRule ^servicios/recuperacion-vivienda-quemada/?$ /servicios/limpieza-tras-incendio/ [L,R=301]
RewriteRule ^servicios/informe-seguro-incendio/?$ /servicios/limpieza-tras-incendio/ [L,R=301]

# Página 404 personalizada
ErrorDocument 404 /404.html

# Caché de estáticos
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/html                "access plus 0 seconds"
  ExpiresByType text/css                 "access plus 90 days"
  ExpiresByType application/javascript   "access plus 90 days"
  ExpiresByType image/jpeg               "access plus 1 year"
  ExpiresByType image/png                "access plus 1 year"
  ExpiresByType image/svg+xml            "access plus 1 year"
  ExpiresByType image/webp               "access plus 1 year"
  ExpiresByType font/woff2               "access plus 1 year"
</IfModule>

# Cabeceras de control de caché para HTML (sin-cache pero con revalidación)
<IfModule mod_headers.c>
  <FilesMatch "\.html$">
    Header set Cache-Control "no-cache, must-revalidate"
  </FilesMatch>
</IfModule>

# Compresión gzip
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css text/javascript application/javascript application/json image/svg+xml
</IfModule>

# Cabeceras de seguridad
<IfModule mod_headers.c>
  Header set X-Content-Type-Options "nosniff"
  Header set X-Frame-Options "SAMEORIGIN"
  Header set Referrer-Policy "strict-origin-when-cross-origin"
  Header set Permissions-Policy "interest-cohort=()"
</IfModule>
"""


# --------------------------------------------------------- BLOG --

def article_ld(post: dict, url: str) -> dict:
    return {
        "@context": "https://schema.org", "@type": "Article",
        "headline": post["title"],
        "description": post["meta"],
        "author": {"@type": "Person", "name": AUTHOR,
                   "url": DOMAIN + AUTHOR_SLUG, "jobTitle": AUTHOR_ROLE},
        "publisher": {
            "@type": "Organization", "name": BRAND,
            "logo": {"@type": "ImageObject", "url": DOMAIN + "/assets/logo.webp"},
        },
        "datePublished": post["published"], "dateModified": post["updated"],
        "mainEntityOfPage": DOMAIN + url,
        "inLanguage": "es-ES",
    }

def howto_ld(post: dict) -> dict:
    return {
        "@context": "https://schema.org", "@type": "HowTo",
        "name": post["title"],
        "description": post["quick_answer"],
        "step": [
            {"@type": "HowToStep", "position": i + 1,
             "name": s["name"], "text": s["text"]}
            for i, s in enumerate(post["howto_steps"])
        ],
    }


def render_post(post: dict) -> str:
    slug = post["slug"]
    url = f"/blog/{slug}/"
    title = fit_title(post["title"], slug)
    desc = post["meta"]
    crumbs = [("Inicio", "/"), ("Blog", "/blog/"), (post["title"], url)]

    # cuerpo
    secs_html = []
    for sec in post.get("sections", []):
        parts = [f"<h2>{sec['h2']}</h2>"]
        for p in sec.get("paragraphs", []):
            parts.append(f"<p>{p}</p>")
        if "list_items" in sec:
            parts.append("<ul>" + "".join(f"<li>{li}</li>" for li in sec["list_items"]) + "</ul>")
        if "table" in sec:
            rows = sec["table"]
            head_row = "<tr>" + "".join(f"<th>{c}</th>" for c in rows[0]) + "</tr>"
            body_rows = "".join(
                "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows[1:]
            )
            parts.append(f'<div class="table-wrap"><table class="data-table"><thead>{head_row}</thead><tbody>{body_rows}</tbody></table></div>')
        secs_html.append("\n".join(parts))

    howto_html = ""
    if post.get("howto_steps"):
        items = "".join(
            f'<li><strong>{s["name"]}.</strong> {s["text"]}</li>'
            for s in post["howto_steps"]
        )
        howto_html = f'<h2>Paso a paso</h2><ol class="howto">{items}</ol>'

    faq_pairs = post.get("faq", [])
    faq_html = ""
    if faq_pairs:
        items = "".join(
            f'<details class="card"><summary><h3>{q}</h3></summary><p>{a}</p></details>'
            for q, a in faq_pairs
        )
        faq_html = f'<section class="section faqs"><div class="wrap"><h2>Preguntas frecuentes</h2>{items}</div></section>'

    # related
    related = post.get("related", [])
    related_html = ""
    if related:
        items = []
        for rs in related:
            rp = next((x for x in POSTS if x["slug"] == rs), None)
            if rp:
                items.append(f'<li><a href="/blog/{rp["slug"]}/">{rp["title"]}</a></li>')
        if items:
            related_html = f'<section class="section"><div class="wrap"><h2>También te puede interesar</h2><ul class="related-list">{"".join(items)}</ul></div></section>'

    # JSON-LD
    jsonld = [
        organization_ld(),
        article_ld(post, url),
        breadcrumb_ld(crumbs),
    ]
    if post.get("howto_steps"):
        jsonld.append(howto_ld(post))
    if faq_pairs:
        jsonld.append(faqpage_ld(faq_pairs))

    # Foto representativa del post (rotada por hash del slug) con alt
    # descriptivo de escena — bueno para IA y SEO de imágenes.
    photo = HERO_POOL[h("post-img-" + slug) % len(HERO_POOL)]

    # OG image específica del post (generada por tools/generate_og.py)
    og_path = f"/assets/og/{slug}.webp"
    head = head_block(title, desc, url, og_image=og_path, extra_jsonld=jsonld,
                      preload_image=f"/{photo}")
    cat = CATEGORY_LABEL.get(post.get("category", "general"), "")

    photo_alt = (
        f"{ALT_SCENES[h('post-alt-' + slug) % len(ALT_SCENES)]} "
        f"— ilustración del artículo: {post['title']}"
    )

    # Link juice → landing:
    # • Si el post tiene `city`, CTA destacado a su landing geo
    # • En posts generales/seguros, bloque "¿Necesitas ayuda en tu zona?"
    #   con chips a las 8 capitales destacadas
    city_cta = ""
    if post.get("city"):
        city_slug = slugify(post["city"])
        city_cta = (
            '<aside class="city-cta">'
            f'<p class="eyebrow">¿Necesitas ayuda en {post["city"]}?</p>'
            f'<p>Tenemos equipo local con desplazamiento en menos de 4 horas. '
            f'Mira <a href="/{KEYWORD_SLUG}-{city_slug}/">'
            f'la landing de {post["city"]} con FAQ específica</a> '
            f'o consulta <a href="/servicios/limpieza-tras-incendio/">'
            f'qué incluye nuestro servicio</a>.</p>'
            f'<p><a class="btn" href="/{KEYWORD_SLUG}-{city_slug}/">'
            f'Ver servicio en {post["city"]} →</a></p>'
            '</aside>'
        )

    zonas_html = ""
    if not post.get("city"):
        destacadas = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Málaga",
                      "Zaragoza", "Murcia", "Toledo"]
        chips = []
        for d in destacadas:
            pg = next((x for x in PAGES
                       if x["kind"] == "provincia" and x["name"] == d), None)
            if pg:
                anchor = anchor_for("post-" + slug, pg["slug"], d)
                chips.append(f'<a class="chip chip-on" href="{pg["url"]}">{anchor}</a>')
        zonas_html = (
            '<section class="section zones-cta"><div class="wrap">'
            '<h2>¿Necesitas ayuda en tu zona?</h2>'
            '<p>Cubrimos 8 comunidades autónomas con landing propia por ciudad. '
            'Si quieres entender antes <a href="/servicios/limpieza-tras-incendio/">qué incluye y qué no nuestro servicio de limpieza tras incendio</a>, mira la página del servicio. Para una valoración real, elige tu zona:</p>'
            f'<div class="chips">{"".join(chips)}</div>'
            f'<p><a class="btn alt" href="/ubicaciones/">Ver las {len(PAGES)} ubicaciones</a></p>'
            '</div></section>'
        )

    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <a href="/blog/">Blog</a> › <span>{post['title']}</span></div></nav>
<main id="contenido" tabindex="-1">
<article class="post">
  <header class="post-head"><div class="wrap">
    <p class="eyebrow">{cat}</p>
    <h1>{post['title']}</h1>
    <p class="post-byline" style="display:flex;align-items:center;gap:10px;margin-top:14px;font-size:.9rem;color:#555;">
      <span aria-hidden="true" style="display:inline-flex;width:34px;height:34px;border-radius:50%;background:#1a1a1a;color:#fff;align-items:center;justify-content:center;font-weight:700;font-size:.8rem;">{AUTHOR_INITIALS}</span>
      <span>Por <a href="{AUTHOR_SLUG}" style="font-weight:700;color:inherit;">{AUTHOR}</a> · {AUTHOR_ROLE} · Publicado el {fecha_es(post["published"])} · Actualizado el {fecha_es(post["updated"])}</span>
    </p>
  </div></header>

  <figure class="post-photo">
    <img src="/{urlsafe(photo)}" alt="{photo_alt}"
      width="1200" height="675" loading="eager">
  </figure>

  <section class="section"><div class="wrap article">
    <div class="quick-answer">
      <strong>Respuesta rápida:</strong>
      <p>{post['quick_answer']}</p>
    </div>

    {city_cta}

    {"".join(secs_html)}

    {howto_html}

    <p class="cta-inline">¿Necesitas ayuda hoy? <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a></p>
  </div></section>

  {faq_html}
  {zonas_html}
  {related_html}
</article>
</main>
{footer_html()}"""
    return head + body


def render_blog_index() -> str:
    url = "/blog/"
    title = f"Blog | Guías de {KEYWORD.lower()} | Alpha"
    desc = f"Blog con guías sobre {KEYWORD.lower()}, cómo eliminar el olor a humo, cómo gestionar el seguro y casos por ciudad."

    # agrupar por categoría
    by_cat = {}
    for p in POSTS:
        by_cat.setdefault(p["category"], []).append(p)

    bloques = []
    for cat_key in ["general", "seguros", "ciudad"]:
        if cat_key not in by_cat:
            continue
        items = "".join(
            f'<article class="card post-card">'
            f'<p class="eyebrow">{CATEGORY_LABEL[cat_key]}</p>'
            f'<h3><a href="/blog/{p["slug"]}/">{p["title"]}</a></h3>'
            f'<p>{p["meta"][:140]}…</p>'
            f'<p><a href="/blog/{p["slug"]}/">Leer más →</a></p>'
            f'</article>'
            for p in by_cat[cat_key]
        )
        bloques.append(
            f'<section class="section"><div class="wrap">'
            f'<h2>{CATEGORY_LABEL[cat_key]}</h2>'
            f'<div class="grid post-grid">{items}</div>'
            f'</div></section>'
        )

    jsonld = [
        organization_ld(),
        breadcrumb_ld([("Inicio", "/"), ("Blog", url)]),
        {
            "@context": "https://schema.org", "@type": "Blog",
            "name": f"Blog de {BRAND}", "url": DOMAIN + url,
            "blogPost": [
                {"@type": "BlogPosting", "headline": p["title"],
                 "url": DOMAIN + f"/blog/{p['slug']}/", "datePublished": p["published"],
                 "dateModified": p["updated"]}
                for p in POSTS
            ],
        },
    ]
    head = head_block(title, desc, url, extra_jsonld=jsonld)

    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <span>Blog</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">Blog</p>
  <h1>Guías sobre {KEYWORD.lower()}</h1>
  <p class="lead">Qué hacer en las primeras 72 horas, cómo eliminar el olor a humo, cómo gestionar el seguro y casos prácticos por ciudad.</p>
</div></section>
{"".join(bloques)}
</main>
{footer_html()}"""
    return head + body


def render_faq_global() -> str:
    url = "/faq/"
    title = f"Preguntas frecuentes | {KEYWORD} | Alpha"
    desc = f"FAQ completa sobre {KEYWORD.lower()}: plazos, coste, gestión del seguro, eliminación del olor a humo y tratamiento de textiles."
    crumbs = [("Inicio", "/"), ("FAQ", url)]
    jsonld = [organization_ld(), breadcrumb_ld(crumbs), faqpage_ld(FAQ_GLOBAL)]
    head = head_block(title, desc, url, extra_jsonld=jsonld)
    items = "".join(
        f'<details class="card"><summary><h3>{q}</h3></summary><p>{a}</p></details>'
        for q, a in FAQ_GLOBAL
    )
    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <span>FAQ</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">FAQ</p>
  <h1>Preguntas frecuentes sobre {KEYWORD.lower()}</h1>
  <p class="lead">Plazos, coste, seguro, olor a humo, ropa, ozonización. Si tu duda no está aquí, llámanos al {PHONE}.</p>
</div></section>
<section class="section faqs"><div class="wrap">{items}</div></section>

<section class="section cta-band"><div class="wrap" style="text-align:center">
  <h2>¿Tu duda sigue sin resolverse?</h2>
  <p>Llámanos y te respondemos al momento, sin compromiso.</p>
  <div class="cta-row" style="justify-content:center">
    <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a>
    <a class="btn alt" href="https://wa.me/{PHONE_INTL}">WhatsApp</a>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <h2>Cobertura por ciudad</h2>
  <div class="chips">
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-madrid/">Madrid</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-barcelona/">Barcelona</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-valencia/">Valencia</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-sevilla/">Sevilla</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-malaga/">Málaga</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-zaragoza/">Zaragoza</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-murcia/">Murcia</a>
    <a class="chip chip-on" href="/limpieza-despues-de-incendio-toledo/">Toledo</a>
  </div>
  <p><a href="/ubicaciones/">Ver las 113 ubicaciones →</a> · <a href="/servicios/limpieza-tras-incendio/">El servicio explicado →</a> · <a href="/blog/">Blog completo →</a></p>
</div></section>
</main>
{footer_html()}"""
    return head + body


def render_testimonios() -> str:
    """Página de opiniones. Mientras no haya reseñas reales con consentimiento,
    se publica SIN testimonios de ejemplo, sin nota media y con noindex: una
    página que se declara "de ejemplo" daña la confianza y Google la muestra
    literalmente en los resultados. Para reactivarla: rellenar TESTIMONIOS con
    reseñas reales, poner TESTIMONIOS_PUBLICOS = True y quitar el noindex."""
    url = "/testimonios/"
    title = f"Opiniones de clientes | {BRAND}"
    desc = (f"Opiniones de clientes tras nuestra intervención de {KEYWORD.lower()}. "
            f"Pide referencias verificadas de trabajos en tu zona al {PHONE}.")
    crumbs = [("Inicio", "/"), ("Opiniones", url)]
    jsonld = [organization_ld(), breadcrumb_ld(crumbs)]
    cards = []
    if TESTIMONIOS_PUBLICOS:
        for t in TESTIMONIOS:
            stars = "★" * t["rating"] + "☆" * (5 - t["rating"])
            cards.append(
                f'<blockquote class="card review-card">'
                f'<p class="stars" aria-label="{t["rating"]} de 5">{stars}</p>'
                f'<p>«{t["texto"]}»</p>'
                f'<footer>— {t["nombre"]}, {t["barrio"]} ({t["ciudad"]})</footer>'
                f'</blockquote>'
            )
    head = head_block(title, desc, url, extra_jsonld=jsonld,
                      noindex=not TESTIMONIOS_PUBLICOS)
    reviews_html = (f'<div class="grid review-grid">{"".join(cards)}</div>' if cards else
                    f"""<p>Estamos recopilando opiniones de clientes que han autorizado su publicación.
  Mientras tanto, si quiere hablar con alguien a quien ya hayamos limpiado la vivienda o el local
  tras un incendio, llámenos al <a href="tel:{PHONE}">{PHONE}</a> y le ponemos en contacto con una
  referencia de su zona. También puede ver <a href="/galeria/">fotos reales de trabajos antes y después</a>.</p>""")
    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <span>Opiniones</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">Opiniones</p>
  <h1>Lo que dicen nuestros clientes</h1>
  <p class="lead">Referencias verificables de intervenciones reales en vivienda, local y comunidad.</p>
</div></section>
<section class="section"><div class="wrap">
  {reviews_html}
</div></section>

<section class="section guias-blog"><div class="wrap">
  <h2>Lo más leído del blog</h2>
  <div class="grid guias-grid">
    <a class="card guia-card" href="/blog/que-hacer-despues-de-un-incendio/"><span class="eyebrow">Guía</span><h3>Qué hacer después de un incendio</h3><span class="ver-mas">Leer →</span></a>
    <a class="card guia-card" href="/blog/como-eliminar-olor-humo/"><span class="eyebrow">Guía</span><h3>Cómo eliminar el olor a humo</h3><span class="ver-mas">Leer →</span></a>
    <a class="card guia-card" href="/blog/seguro-cubre-limpieza-incendio/"><span class="eyebrow">Seguros</span><h3>¿La limpieza la cubre el seguro?</h3><span class="ver-mas">Leer →</span></a>
    <a class="card guia-card" href="/galeria/"><span class="eyebrow">Galería</span><h3>Trabajos reales antes/después</h3><span class="ver-mas">Ver →</span></a>
  </div>
  <p><a href="/blog/">Ver las {len(POSTS)} guías del blog →</a> · <a href="/faq/">FAQ completa →</a> · <a href="/ubicaciones/">Cobertura por ciudad →</a></p>
</div></section>

<section class="section cta-band"><div class="wrap" style="text-align:center">
  <h2>¿Has tenido un incendio?</h2>
  <p>Te valoramos hoy mismo, sin compromiso.</p>
  <div class="cta-row" style="justify-content:center">
    <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a>
    <a class="btn alt" href="https://wa.me/{PHONE_INTL}">WhatsApp</a>
  </div>
</div></section>
</main>
{footer_html()}"""
    return head + body


def render_galeria() -> str:
    url = "/galeria/"
    title = f"Galería | {KEYWORD} | Alpha"
    desc = f"Galería con cards antes/después de intervenciones reales de {KEYWORD.lower()} por estancias y ciudades."
    crumbs = [("Inicio", "/"), ("Galería", url)]
    jsonld = [organization_ld(), breadcrumb_ld(crumbs),
              {"@context": "https://schema.org", "@type": "ImageGallery",
               "name": f"Galería {BRAND}", "url": DOMAIN + url},
              {"@context": "https://schema.org", "@type": "VideoObject",
               "name": f"Intervención real de {KEYWORD.lower()}",
               "description": (f"Vídeo de una intervención real de "
                               f"{KEYWORD.lower()} en una vivienda particular: "
                               f"limpieza profesional de hollín, humo y olor."),
               "thumbnailUrl": DOMAIN + "/assets/intervencion-limpieza-poster.webp",
               "contentUrl": DOMAIN + "/assets/intervencion-limpieza-tras-incendio-720.mp4",
               "uploadDate": "2026-05-23",
               "duration": "PT50S"}]
    head = head_block(title, desc, url, extra_jsonld=jsonld)

    cards = []
    for ciudad_g, (before, after) in INTERVENCIONES.items():
        pg = next((x for x in PAGES if x["kind"] == "provincia" and x["name"] == ciudad_g), None)
        landing_link = (
            f'<p><a href="{pg["url"]}">Ver landing de {ciudad_g} →</a></p>'
            if pg else ""
        )
        cards.append(f"""<article class="card gallery-card">
  <div class="before-after-mini">
    <div class="panel-img"><img src="/{urlsafe(before)}" alt="{KEYWORD} en {ciudad_g} (antes)" width="800" height="450" loading="lazy"><span class="label-ba">ANTES</span></div>
    <div class="panel-img"><img src="/{urlsafe(after)}" alt="{KEYWORD} en {ciudad_g} (después)" width="800" height="450" loading="lazy"><span class="label-ba active">DESPUÉS</span></div>
  </div>
  <h3>Intervención en {ciudad_g}</h3>
  <p>Cocina y salón tras incendio doméstico. Limpieza de hollín, ozonización y entrega para el seguro.</p>
  {landing_link}
</article>""")

    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <span>Galería</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">Galería</p>
  <h1>Trabajos reales de {KEYWORD.lower()}</h1>
  <p class="lead">Cards antes/después por ciudad de intervenciones reales de nuestro equipo. Si quieres entender <a href="/servicios/limpieza-tras-incendio/">qué incluye nuestro servicio paso a paso</a> o <a href="/ubicaciones/">en qué ciudades operamos</a>, los tienes a un clic.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="grid gallery-grid">{"".join(cards)}</div>
  <p class="small">* Imágenes reales de intervenciones propias.</p>
</div></section>

<section class="section video-section" id="video"><div class="wrap">
  <p class="eyebrow">En movimiento</p>
  <h2>Mira cómo trabajamos</h2>
  <p>Fragmento real de una intervención de limpieza tras incendio: hollín y restos de combustión retirados de paredes, suelos y mobiliario con el equipo en marcha. Sin escenografía. Sin truco de montaje.</p>
  <figure class="intervention-video">
    <video controls preload="none" playsinline
      poster="/assets/intervencion-limpieza-poster.webp"
      width="720" height="1280"
      aria-label="Vídeo de intervención real de limpieza tras incendio">
      <source src="/assets/intervencion-limpieza-tras-incendio.webm" type="video/webm">
      <source src="/assets/intervencion-limpieza-tras-incendio-720.mp4" type="video/mp4">
      Tu navegador no soporta vídeo HTML5. <a href="/assets/intervencion-limpieza-tras-incendio-720.mp4">Descarga el archivo</a>.
    </video>
    <figcaption>Intervención real de {KEYWORD.lower()} grabada en una vivienda particular.</figcaption>
  </figure>
</div></section>
</main>
{footer_html()}"""
    return head + body


# Placeholder pages (legales) — versión mínima
def person_ld() -> dict:
    return {
        "@context": "https://schema.org", "@type": "Person",
        "name": AUTHOR, "jobTitle": AUTHOR_ROLE,
        "url": DOMAIN + AUTHOR_SLUG,
        "worksFor": {"@type": "Organization", "name": BRAND, "url": DOMAIN + "/"},
        "knowsAbout": [
            "Eliminación de hollín tras incendio",
            "Desodorización profesional por ozono e hidroxilos",
            "Limpieza de conductos de ventilación tras incendio",
            "Descontaminación de viviendas y locales",
            "Documentación técnica para el seguro",
        ],
        "description": (f"{AUTHOR}, {AUTHOR_ROLE.lower()} de {BRAND}. Coordina las "
                        "intervenciones de limpieza tras incendio y revisa los "
                        "contenidos técnicos del sitio."),
    }


def render_autor() -> str:
    path = AUTHOR_SLUG
    title = f"{AUTHOR} · {AUTHOR_ROLE} | Alpha"
    desc = (f"{AUTHOR}, {AUTHOR_ROLE.lower()} de {BRAND}: especialista en limpieza "
            "tras incendio, desodorización y documentación para el seguro.")
    head = head_block(title, desc, path, extra_jsonld=[
        person_ld(),
        breadcrumb_ld([("Inicio", "/"), ("Equipo", "/equipo/"), (AUTHOR, path)]),
    ])
    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <a href="/equipo/">Equipo</a> › <span>{AUTHOR}</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">{AUTHOR_ROLE}</p>
  <h1>{AUTHOR}</h1>
  <p class="lead">{AUTHOR} es {AUTHOR_ROLE.lower()} de {BRAND}. Coordina al equipo en las intervenciones de limpieza tras incendio y revisa los contenidos técnicos del sitio.</p>
</div></section>
<section class="section"><div class="wrap article">
  <h2>Áreas de especialización</h2>
  <ul>
    <li>Eliminación de hollín y residuos de combustión.</li>
    <li>Desodorización profesional (ozono e hidroxilos).</li>
    <li>Limpieza de conductos de ventilación tras incendio.</li>
    <li>Descontaminación de viviendas, locales y naves.</li>
    <li>Apoyo en la documentación técnica para el seguro.</li>
  </ul>
  <p class="cta-inline">¿Necesitas ayuda hoy? <a class="btn" href="tel:{PHONE}">Llamar {PHONE}</a></p>
</div></section>
</main>
{footer_html()}"""
    return head + body


def render_equipo() -> str:
    path = "/equipo/"
    title = f"Equipo técnico | {BRAND}"
    desc = (f"Equipo técnico de {BRAND}: especialistas en limpieza y "
            "descontaminación profesional tras incendio en España.")
    head = head_block(title, desc, path, extra_jsonld=[
        organization_ld(),
        breadcrumb_ld([("Inicio", "/"), ("Equipo", path)]),
    ])
    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <span>Equipo</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">Equipo</p>
  <h1>Equipo técnico</h1>
  <p class="lead">Detrás de {BRAND} hay un equipo técnico especializado en limpieza y descontaminación tras incendio. Estas son las personas que coordinan y firman nuestras intervenciones.</p>
</div></section>
<section class="section"><div class="wrap">
  <a class="card" href="{AUTHOR_SLUG}" style="display:flex;align-items:center;gap:16px;text-decoration:none;color:inherit;">
    <span aria-hidden="true" style="display:inline-flex;width:60px;height:60px;border-radius:50%;background:#1a1a1a;color:#fff;align-items:center;justify-content:center;font-weight:700;font-size:1.3rem;flex-shrink:0;">{AUTHOR_INITIALS}</span>
    <span><strong style="font-size:1.1rem;">{AUTHOR}</strong><br><span style="color:#555;">{AUTHOR_ROLE} — coordina las intervenciones y revisa los contenidos técnicos.</span></span>
  </a>
</div></section>
</main>
{footer_html()}"""
    return head + body


def render_placeholder(title_short: str, h1: str, body_text: str, path: str) -> str:
    title = f"{title_short} | {BRAND}"
    desc = body_text[:155]
    head = head_block(title, desc, path,
                      extra_jsonld=[organization_ld(),
                                    breadcrumb_ld([("Inicio", "/"), (title_short, path)])])
    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <span>{title_short}</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">{title_short}</p>
  <h1>{h1}</h1>
  <p class="lead">{body_text}</p>
</div></section>
</main>
{footer_html()}"""
    return head + body


def render_legal(title_short: str, h1: str, body_html: str, path: str) -> str:
    """Página legal con contenido estructurado (aviso legal, privacidad, cookies)."""
    # Descripción SEO a partir del primer párrafo de texto plano.
    plain = re.sub(r"<[^>]+>", " ", body_html)
    desc = re.sub(r"\s+", " ", plain).strip()[:155]
    title = f"{title_short} | {BRAND}"
    head = head_block(title, desc, path,
                      extra_jsonld=[organization_ld(),
                                    breadcrumb_ld([("Inicio", "/"), (title_short, path)])])
    body = f"""{header_html()}
<nav class="crumbs"><div class="wrap"><a href="/">Inicio</a> › <span>{title_short}</span></div></nav>
<main id="contenido" tabindex="-1">
<section class="hero hero-local"><div class="wrap">
  <p class="eyebrow">{title_short}</p>
  <h1>{h1}</h1>
</div></section>
<section class="section"><div class="wrap article" style="max-width:820px">
{body_html}
</div></section>
</main>
{footer_html()}"""
    return head + body


def _titular_ficha() -> str:
    """Ficha del titular reutilizable en aviso legal y privacidad."""
    nif = f"<li><strong>NIF/DNI:</strong> {NIF}</li>" if NIF else ""
    return (f"<ul>"
            f"<li><strong>Titular:</strong> {TITULAR}</li>"
            f"{nif}"
            f"<li><strong>Domicilio:</strong> {DIRECCION}</li>"
            f"<li><strong>Teléfono:</strong> {PHONE}</li>"
            f'<li><strong>Correo electrónico:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></li>'
            f'<li><strong>Sitio web:</strong> {DOMAIN}</li>'
            f"</ul>")


LEGAL_UPDATED = "1 de julio de 2026"


def aviso_legal_html() -> str:
    return f"""<p>En cumplimiento del artículo 10 de la Ley 34/2002, de Servicios de la
Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se facilitan los
datos identificativos del titular de este sitio web:</p>
{_titular_ficha()}
<h2>Objeto</h2>
<p>{TITULAR} presta servicios de limpieza y descontaminación tras incendio
(retirada de hollín, humo y olores) y apoyo en la documentación para el seguro.
Este sitio web tiene carácter informativo y de contacto comercial.</p>
<h2>Condiciones de uso</h2>
<p>El acceso y uso de este sitio atribuye la condición de usuario e implica la
aceptación de las presentes condiciones. El usuario se compromete a hacer un uso
lícito del sitio y a no emplearlo para actividades contrarias a la ley, la buena
fe o el orden público.</p>
<h2>Propiedad intelectual e industrial</h2>
<p>Los contenidos de este sitio (textos, fotografías, logotipos y diseño) son
titularidad de {TITULAR} o se utilizan con autorización, y están protegidos por
la normativa de propiedad intelectual e industrial. Queda prohibida su
reproducción, distribución o transformación sin autorización expresa.</p>
<h2>Responsabilidad</h2>
<p>{TITULAR} no se responsabiliza de los daños derivados del uso indebido del
sitio ni de las interrupciones ajenas a su control. La información publicada
puede actualizarse o modificarse sin previo aviso.</p>
<h2>Legislación aplicable</h2>
<p>Las presentes condiciones se rigen por la legislación española. Para cualquier
controversia, las partes se someten a los juzgados y tribunales del domicilio del
titular, salvo que la normativa de consumo disponga otro fuero.</p>
<p class="small">Última actualización: {LEGAL_UPDATED}.</p>"""


def privacidad_html() -> str:
    return f"""<p>Esta Política de Privacidad regula el tratamiento de los datos
personales que nos facilitas a través de este sitio web, conforme al Reglamento
(UE) 2016/679 (RGPD) y a la Ley Orgánica 3/2018 (LOPDGDD).</p>
<h2>Responsable del tratamiento</h2>
{_titular_ficha()}
<h2>¿Qué datos tratamos y con qué finalidad?</h2>
<p>A través del formulario de contacto recogemos tu <strong>nombre, teléfono y
población</strong>, con la única finalidad de <strong>devolverte la llamada,
atender tu solicitud y elaborar un presupuesto</strong> del servicio de limpieza
tras incendio. No tomamos decisiones automatizadas ni elaboramos perfiles.</p>
<h2>Base jurídica</h2>
<p>La base legal es tu <strong>consentimiento</strong> (art. 6.1.a RGPD), que
otorgas marcando la casilla de aceptación del formulario, y la aplicación de
medidas precontractuales a petición tuya (art. 6.1.b RGPD).</p>
<h2>Plazo de conservación</h2>
<p>Conservaremos tus datos durante el tiempo necesario para gestionar tu solicitud
y, posteriormente, durante los plazos legalmente exigibles. Cuando dejen de ser
necesarios, se suprimirán.</p>
<h2>Destinatarios y encargados del tratamiento</h2>
<p>No cedemos tus datos a terceros con fines comerciales. Para el funcionamiento
del formulario y del correo intervienen los siguientes proveedores, que actúan
como encargados del tratamiento:</p>
<ul>
<li><strong>{PROVEEDOR_FORMULARIO}</strong>: procesa el envío del formulario de
contacto. Puede implicar una transferencia internacional de datos a EE. UU.,
amparada en las garantías adecuadas previstas por el RGPD (cláusulas
contractuales tipo).</li>
<li><strong>{PROVEEDOR_CORREO}</strong>: proveedor del correo electrónico donde
recibimos tu solicitud.</li>
</ul>
<h2>Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición,
limitación del tratamiento y portabilidad escribiendo a
<a href="mailto:{EMAIL}">{EMAIL}</a>, indicando el derecho que deseas ejercer.
Si consideras que el tratamiento no se ajusta a la normativa, puedes reclamar ante
la Agencia Española de Protección de Datos (<a href="https://www.aepd.es"
rel="noopener" target="_blank">www.aepd.es</a>).</p>
<p class="small">Última actualización: {LEGAL_UPDATED}.</p>"""


def cookies_html() -> str:
    return f"""<p>Este sitio web utiliza únicamente cookies y almacenamiento
técnicos, necesarios para su funcionamiento. No usamos cookies de publicidad,
analítica ni de perfilado, por lo que no se requiere consentimiento para su uso
(art. 22.2 LSSI).</p>
<h2>¿Qué utilizamos?</h2>
<ul>
<li><strong>Almacenamiento técnico propio</strong> (<code>localStorage</code>,
clave <code>lda_cookies_v1</code>): recuerda que ya has visto el aviso de cookies
para no volver a mostrártelo. No contiene datos personales.</li>
<li><strong>Fuentes tipográficas de Google Fonts</strong>: para mostrar las
tipografías, tu navegador se conecta a servidores de Google, que pueden registrar
tu dirección IP. No se instalan cookies por este motivo.</li>
</ul>
<h2>Gestión de cookies</h2>
<p>Puedes bloquear o eliminar el almacenamiento local desde la configuración de tu
navegador. Al tratarse de almacenamiento técnico, deshabilitarlo puede afectar a
pequeñas preferencias de visualización, pero no impide el uso del sitio.</p>
<p class="small">Última actualización: {LEGAL_UPDATED}.</p>"""


# ----------------------------------------------------------- main --

def clean_old() -> None:
    """Elimina el contenido antiguo (provincias/, localidades/, zonas/, barrios/, spintax/) y servicios obsoletos."""
    for d in ["provincias", "localidades", "zonas", "barrios", "spintax"]:
        p = ROOT / d
        if p.exists():
            shutil.rmtree(p)
    # Servicios obsoletos
    for s in ["eliminacion-humo-hollin", "limpieza-cocina-incendiada",
              "recuperacion-vivienda-quemada", "informe-seguro-incendio"]:
        p = ROOT / "servicios" / s
        if p.exists():
            shutil.rmtree(p)


def main() -> None:
    clean_old()

    # Home
    write(ROOT / "index.html", render_home())
    # Servicio madre
    write(ROOT / "servicios" / "limpieza-tras-incendio" / "index.html",
          render_servicio_madre())
    # Geo landings
    for p in PAGES:
        slug = p["slug"]
        dirname = f"{KEYWORD_SLUG}-{slug}"
        write(ROOT / dirname / "index.html", render_geo_page(p))
    # Ubicaciones
    write(ROOT / "ubicaciones" / "index.html", render_ubicaciones())
    # 404
    write(ROOT / "404.html", render_404())

    # Blog (índice + posts)
    write(ROOT / "blog" / "index.html", render_blog_index())
    for post in POSTS:
        write(ROOT / "blog" / post["slug"] / "index.html", render_post(post))
    write(ROOT / "galeria" / "index.html", render_galeria())
    write(ROOT / "testimonios" / "index.html", render_testimonios())
    write(ROOT / "faq" / "index.html", render_faq_global())
    write(ROOT / "equipo" / "index.html", render_equipo())
    write(ROOT / "equipo" / "marta-magali" / "index.html", render_autor())
    write(ROOT / "aviso-legal" / "index.html", render_legal(
        "Aviso Legal", "Aviso legal", aviso_legal_html(), "/aviso-legal/"))
    write(ROOT / "privacidad" / "index.html", render_legal(
        "Política de Privacidad", "Política de privacidad", privacidad_html(), "/privacidad/"))
    write(ROOT / "cookies" / "index.html", render_legal(
        "Política de Cookies", "Política de cookies", cookies_html(), "/cookies/"))

    # Técnicos
    write(ROOT / "sitemap.xml", render_sitemap())
    write(ROOT / "robots.txt", render_robots())
    write(ROOT / "llms.txt", render_llms())
    write(ROOT / ".htaccess", render_htaccess())
    write(ROOT / ".nojekyll", "")

    total = len(PAGES) + 1 + 1 + 1 + 1 + 7  # geo + home + servicio + ubicaciones + 404 + placeholders
    print(f"Generadas {total} páginas HTML + sitemap + robots + llms + .htaccess + .nojekyll")
    print(f"  Geo pages: {len(PAGES)} (provincias={sum(1 for p in PAGES if p['kind']=='provincia')}, "
          f"municipios={sum(1 for p in PAGES if p['kind']=='municipio')}, "
          f"barrios={sum(1 for p in PAGES if p['kind']=='barrio')})")


if __name__ == "__main__":
    main()
