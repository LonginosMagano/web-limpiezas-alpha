# Progreso del plan SEO (ver AUDITORIA-SEO-2026-10.md y AUDITORIA-SEO-2026-11.md)

> **14-11-2026:** la rama de la semana 1 sigue sin fusionar en `main` y las 4 tareas
> programadas (23-10, 10-11, 12-11, 13-11) hicieron el trabajo pero no pudieron hacer
> push (sesiones nuevas sin el repo autorizado). Ese trabajo se perdió. Las tareas se
> han vuelto a crear dentro de la sesión con acceso al repo y empujan a esta rama.
> **Nada llega a producción hasta fusionar `ccr-2de84e1f-7jiujz` en `main`.**

Las tareas programadas leen y actualizan este fichero. Marcar con [x] lo hecho.

## Semana 1 (hecho el 16-10-2026, rama ccr-2de84e1f-7jiujz)
- [x] Bug de párrafos repetidos (`generate.py`, muestreo sin repetición) y pool ampliado 12 → 24
- [x] Email del propio dominio en `data.py` (**crear el buzón info@limpiezadeincendiosalpha.es si no existe**)
- [x] README sin datos falsos
- [x] /testimonios/ sin reseñas de ejemplo, con noindex, fuera de nav/sitemap; bloque "4.9/5" fuera de la home

## Pendiente manual (lo tiene que hacer una persona)
- [ ] **Fusionar `ccr-2de84e1f-7jiujz` en `main`** (sin esto no se despliega nada)
- [ ] **Decidir un dominio por marca** (ver auditoría v2 §2): 301 de limpiezadeincendiomadrid.com a esta web o diferenciación real
- [ ] NIF en `tools/data.py` (`NIF = ""`)
- [ ] Crear/verificar Google Business Profile (Madrid, C/ Juan de Mena 7) y pedir reseñas reales
- [ ] GitHub → Settings → Pages → "Enforce HTTPS" activado
- [ ] Search Console verificada + GA4 (o Plausible); pegar el ID en el generador
- [ ] Decidir qué hacer con limpiezadeincendiomadrid.com (301 a esta web o diferenciar)
- [ ] Reseñas reales con consentimiento → `TESTIMONIOS_PUBLICOS = True`

## Semana 2 (hecho el 16-11-2026, rama ccr-2de84e1f-7jiujz)
- [x] Fechas reales por post (`POST_DATES` en posts.py: 21 iniciales 2026-05-23, Móstoles 2026-10-01); `lastmod` del sitemap = fecha del último commit del fichero, o la de hoy si cambió al regenerar (CI con `fetch-depth: 0`). Al ampliar un post, poner su `updated` en `POST_DATES`.
- [x] Títulos/H1/meta/intro con la keyword natural rotada por slug (`KW_NATURAL`: "limpieza tras incendio", "limpieza de incendios", "limpieza después de incendio"); títulos de 47-60 caracteres; `qa.py` acepta las variantes.
- [x] Home: bloque "Quiénes somos" (sede, 10 delegaciones enlazadas, responsable técnica, RC), 3 casos reales (Móstoles con fecha + Madrid + Barcelona) y las 34 provincias enlazadas por comunidad.

## Landings principales (tarea semanal, 2 por semana)
Mecanismo: `tools/contenido_local/<slug>.py` con `CONTENIDO` (title, h1, meta, intro, cuerpo, zonas, zonas_lista, faq). Ver el `__init__.py` de la carpeta.
- [x] Madrid (17-11-2026)
- [x] Barcelona (17-11-2026)
- [x] Valencia (24-11-2026)
- [x] Sevilla (24-11-2026)
- [x] Málaga (01-12-2026)
- [x] Zaragoza (01-12-2026)
- [x] Murcia (08-12-2026)
- [x] Alicante (08-12-2026)
- [x] Valladolid (15-12-2026)
- [x] Toledo (15-12-2026)

Las 10 landings principales tienen contenido propio. La tarea semanal de landings queda desactivada el 15-12-2026.

## Blog: ampliar a 1.200+ palabras (tarea semanal, 1 por semana)
- [x] cuanto-cuesta-limpieza-tras-incendio (19-11-2026, ~1.600 palabras, 2 tablas, 5 pasos, 6 FAQ)
- [x] seguro-cubre-limpieza-incendio (26-11-2026, ~1.500 palabras, 2 tablas, 6 pasos, 6 FAQ)
- [x] seguro-no-cubre-limpieza-incendio (03-12-2026, ~1.500 palabras, 2 tablas, 6 pasos, 6 FAQ)
- [x] que-hacer-despues-de-un-incendio (10-12-2026, ~1.600 palabras, 2 tablas, 8 pasos, 6 FAQ)
- [x] como-reclamar-seguro-incendio (17-12-2026, ~1.500 palabras, 1 tabla, 7 pasos, 6 FAQ)
- [ ] plazos-seguro-incendio

## Consolidación de municipios pequeños (propuesta lista el 11-12-2026, DESACTIVADA)
- [x] Implementada detrás de `CONSOLIDAR_MUNICIPIOS_PEQUENOS` en `tools/data.py` (por defecto `False`: producción no cambia).

**Medición (11-12-2026):** las 58 landings de municipio comparten de media el 29 % de sus
frases de 8 palabras con cualquier otra landing generada (máximos del 44-54 %). La
similitud es uniforme porque todas salen de la misma plantilla; el criterio de
consolidación es por tanto tamaño del municipio y demanda, no un ranking de similitud.

**Qué se consolida (12 municipios, menores de ~32.000 habitantes):**
Toledo: Illescas, Ocaña · Sevilla: Lebrija, Coria del Río · Córdoba: Puente Genil, Montilla ·
Granada: Almuñécar, Baza · Zaragoza: Calatayud, Ejea de los Caballeros, Utebo · Valencia: Xirivella.
Los otros 46 municipios (Móstoles, Hospitalet, Elche, Cartagena, Marbella, Dos Hermanas,
Gandía, Sagunto, Alzira, Mislata, Burjassot, Écija, Mairena, Los Palacios, Molina…) siguen
con landing propia; los 8 de Madrid, Barcelona, Valencia, Sevilla, Málaga, Zaragoza, Murcia y
Alicante ya tienen contenido manual.

**Qué pasa al activarlo:**
- La landing de provincia gana una sección "Municipios de {provincia} donde también
  trabajamos", con un texto propio de 120-140 palabras por municipio
  (`tools/contenido_local/municipios_consolidados.py`) y ancla `#mun-{slug}`.
- La URL antigua `/limpieza-despues-de-incendio-{slug}/` pasa a una página mínima con
  `canonical` a la provincia, `noindex,follow` y `meta refresh` al ancla (GitHub Pages no
  permite 301). Sale del sitemap (146 → 134 URLs) y todos los enlaces internos (chips
  "También cubrimos", sidebar, /ubicaciones/) apuntan al ancla de la provincia.
- `qa.py` ignora las páginas `noindex` en los checks de landing y de sitemap.

**Cómo activarlo:** `CONSOLIDAR_MUNICIPIOS_PEQUENOS = True` en `tools/data.py`, regenerar y
fusionar. **Cómo revertirlo:** volver a `False` y regenerar; las landings completas vuelven
tal cual. Antes de activar conviene mirar en Search Console si alguna de las 12 URLs tiene
impresiones o clics; si las tiene, quitarla de `MUNICIPIOS_CONSOLIDADOS`.
