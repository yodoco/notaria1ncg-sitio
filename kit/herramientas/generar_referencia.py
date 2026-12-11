"""Genera la referencia funcional del sitio (index.html y aviso-de-privacidad.html) desde contenido/sitio.json.
Uso: python3 herramientas/generar_referencia.py   (desde la carpeta del kit)"""
import html, json, subprocess
from urllib.parse import quote

D = json.load(open("contenido/sitio.json", encoding="utf-8"))
N, SEC, SEO = D["negocio"], D["secciones"], D["seo"]
e = html.escape
WA = N["telefonos"]["whatsapp_e164"].replace("+", "")
TEL = N["telefonos"]["fijo_e164"]
DIR = N["direccion"]
CHAT = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>'
PHONE = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'


def wa_url(msg):
    return f"https://wa.me/{WA}?text={quote(msg)}"


def wa(cls, label, msg, ubic, serv="", icon=True):
    ds = f' data-servicio="{e(serv)}"' if serv else ""
    return (f'<a class="{cls}" href="{wa_url(msg)}" target="_blank" rel="noopener" data-evento="whatsapp_click" '
            f'data-ubicacion="{ubic}"{ds}>{CHAT if icon else ""}{label}</a>')


def menu():
    return "".join(f'<a href="{h}">{e(t)}</a>' for t, h in SEC["menu"])


def header(prefix=""):
    menu_links = menu() if not prefix else "".join(f'<a href="{prefix}{h}">{e(t)}</a>' for t, h in SEC["menu"])
    return f'''<header class="hd"><div class="in hd-in">
<a class="marca" href="{prefix or '#inicio'}"><span class="sello-chico"><img src="../assets/logo-notaria1-reducido.svg" alt="" width="36" height="29"></span><span class="marca-t">{e(N["nombre"])}</span></a>
<nav class="nav" aria-label="Principal">{menu_links}</nav>
<details class="menu-movil"><summary>Menú</summary><nav aria-label="Principal (celular)">{menu_links}</nav></details>
</div></header>'''


def footer(prefix=""):
    return f'''<footer class="ft"><div class="in ft-in"><span>{e(SEC["pie"]["texto"])}</span>
<span>{e(DIR["calle"])}, {e(DIR["colonia"])}, {e(DIR["ciudad"])} · Tel. {e(N["telefonos"]["fijo"])}</span>
<a href="{'aviso-de-privacidad.html' if not prefix else 'aviso-de-privacidad.html'}">{e(SEC["pie"]["aviso"])}</a></div></footer>'''


FAB = (f'<a class="fab" href="{wa_url(D["whatsapp"]["general"])}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp" '
       f'data-evento="whatsapp_click" data-ubicacion="flotante">{CHAT}</a>')

# ---- JSON-LD ----
hrs = []
for h in N["horario"]:
    for k in ("schema", "schema2"):
        if k in h:
            dias, ab, ci = h[k]
            hrs.append({"@type": "OpeningHoursSpecification", "dayOfWeek": dias, "opens": ab, "closes": ci})
LD = {
    "@context": "https://schema.org", "@type": "Notary", "name": N["nombre_largo"], "alternateName": [N["nombre"], N["nombre_google"]], "url": D["sitio"]["url"],
    "logo": D["sitio"]["url"] + "/logo-notaria1.png", "image": [D["sitio"]["url"] + SEO["og_image"]] + ([D["sitio"]["url"] + "/" + SEC["notario"]["foto"]["archivo"]] if SEC["notario"].get("foto") else []) + ([D["sitio"]["url"] + "/" + SEC["ubicacion"]["foto_fachada"]["archivo"]] if SEC["ubicacion"].get("foto_fachada") else []),
    "telephone": N["telefonos"]["whatsapp_e164"], "email": N["correo"],
    "address": {"@type": "PostalAddress", "streetAddress": DIR["calle"] + ", " + DIR["colonia"], "postalCode": DIR["cp"],
                "addressLocality": DIR["ciudad"], "addressRegion": DIR["estado"], "addressCountry": DIR["pais"]},
    "openingHoursSpecification": hrs,
    "areaServed": [{"@type": "City", "name": c} for c in N["areas_atendidas"]],
    "employee": {"@type": "Person", "name": N["notario"], "jobTitle": N["cargo"]},
    "hasMap": SEC["ubicacion"]["url_como_llegar"],
}


def head(title, desc, canonical):
    return f'''<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_MX">
<meta property="og:title" content="{e(SEO["og_title"])}"><meta property="og:description" content="{e(SEO["og_description"])}">
<meta property="og:image" content="{D["sitio"]["url"]}{SEO["og_image"]}"><meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#031A32">
<link rel="icon" href="../assets/favicon.ico" sizes="48x48"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gelasio:wght@400;700&display=swap">
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="sitio.css">
</head>'''


# ---- index ----
H = SEC["hero"]
serv_items = ""
opts = ""
for i, s in enumerate(SEC["servicios"]["lista"]):
    docs = f'<p class="docs"><b>Documentos básicos:</b> {e(s["documentos"])}</p>' if s["documentos"] else ""
    msg = D["whatsapp"]["por_servicio"].replace("{servicio}", s["nombre"].lower())
    serv_items += f'''<article class="srv rv" id="srv-{s["id"]}"><span class="num" aria-hidden="true">{i + 1:02d}</span><div>
<h3>{e(s["nombre"])}</h3><p>{e(s["desc"])}</p>{docs}
{wa("lnk-flecha", "Preguntar por WhatsApp →", msg, "servicio", s["nombre"], icon=False)}</div></article>'''
    opts += f"<option>{e(s['nombre'])}</option>"
opts += "<option>Otro trámite</option>"
hor = "".join(f'<div class="hr"><span>{e(h["dias"])}</span><span>{e(h["texto"])}</span></div>' for h in N["horario"])
NT, UB, CT = SEC["notario"], SEC["ubicacion"], SEC["contacto"]
razones = "".join(f'<li><b>{e(a)}</b> {e(b)}</li>' for a, b in NT["razones"])
def foto(f, cls):
    return (f'<img class="{cls}" src="../assets/{f["archivo"]}" alt="{e(f["alt"])}" width="{f["ancho"]}" height="{f["alto"]}" loading="lazy" decoding="async">')
if NT.get("foto"):
    bloque_notario = f'<figure class="foto-bloque rv">{foto(NT["foto"],"foto")}<blockquote>{e(NT["cita"])}</blockquote></figure>'
else:
    bloque_notario = (f'<figure class="sello-bloque rv"><span class="sello"><img src="../assets/logo-notaria1.svg" alt="Logotipo de la {e(N["nombre"])}" width="112" height="118"></span>'
                      f'<blockquote>{e(NT["cita"])}</blockquote></figure>')
if UB.get("mapa_iframe","").startswith("https://www.google.com/maps/embed"):
    bloque_mapa = (f'<div class="mapa"><iframe src="{e(UB["mapa_iframe"])}" title="{e(UB["mapa_titulo"])}" loading="lazy" '
                   f'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>')
else:
    bloque_mapa = '<div class="mapa" role="note">Aquí va el mapa de Google</div>'
if UB.get("foto_fachada"):
    bloque_mapa = foto(UB["foto_fachada"],"foto fachada") + bloque_mapa
bloque_mapa = f'<div class="col-mapa">{bloque_mapa}</div>'   # foto y mapa en la misma columna
F = CT["formulario"]

INDEX = head(SEO["title"], SEO["description"], D["sitio"]["url"] + "/") + f'''
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
{header()}
<main id="contenido">
<section class="hero" id="inicio"><div class="in">
<h1 class="eye">{e(H["h1"])}</h1>
<p class="lema">{e(H["lema"])}</p>
<div class="filete" aria-hidden="true"></div>
<p class="lead">{e(H["texto"])}</p>
<div class="acc">{wa("btn", e(H["boton_principal"]), D["whatsapp"]["general"], "hero")}<a class="btn2" href="#servicios">{e(H["boton_secundario"])}</a></div>
</div></section>

<section class="sec sup" id="servicios" aria-labelledby="t-serv"><div class="in">
<h2 id="t-serv" class="rv">{e(SEC["servicios"]["titulo"])}</h2>
<p class="intro">{e(SEC["servicios"]["intro"])}</p>
<div class="lista">{serv_items}</div>
<p class="nota">{e(SEC["servicios"]["nota_documentos"])}</p>
</div></section>

<section class="sec" id="notario" aria-labelledby="t-not"><div class="in g2 centro">
{bloque_notario}
<div class="col rv"><p class="eye">{e(NT["eyebrow"])}</p><h2 id="t-not">{e(NT["titulo"])}</h2>
<p class="lead">{e(NT["texto"])}</p>
<h3 class="razones-t">{e(NT["razones_titulo"])}</h3>
<ul class="razones">{razones}</ul>
<p class="al-frente">{e(NT["al_frente"])}</p></div>
</div></section>

<section class="sec sup" id="ubicacion" aria-labelledby="t-ubi"><div class="in g2">
<div class="col rv"><h2 id="t-ubi">{e(UB["titulo"])}</h2>
<address class="lead">{e(DIR["calle"])}, {e(DIR["colonia"])}<br>C.P. {e(DIR["cp"])}, {e(DIR["ciudad"])}, {e(DIR["estado_abrev"])}</address>
<p class="txt2">{e(UB["zona"])}</p>
<div class="horario">{hor}</div>
<a class="lnk-flecha" href="{UB["url_como_llegar"]}" target="_blank" rel="noopener" data-evento="maps_click">{e(UB["boton_mapa"])} →</a></div>
{bloque_mapa}
</div></section>

<section class="sec" id="contacto" aria-labelledby="t-con"><div class="in g2">
<div class="col rv"><h2 id="t-con">{e(CT["titulo"])}</h2><p class="lead">{e(CT["texto"])}</p>
<div class="acc">{wa("btn wa", "WhatsApp " + e(N["telefonos"]["whatsapp"]), D["whatsapp"]["general"], "contacto")}
<a class="btn2" href="tel:{TEL}" data-evento="tel_click">{PHONE}Llamar {e(N["telefonos"]["fijo"])}</a></div>
<p class="txt2"><a href="mailto:{N["correo"]}" data-evento="email_click">{e(N["correo"])}</a></p></div>
<form class="form" id="form-contacto" novalidate>
<label>Nombre<input type="text" name="nombre" autocomplete="name" required></label>
<p class="err" id="e-nombre" hidden>Escriba su nombre.</p>
<label>Teléfono<input type="tel" name="telefono" autocomplete="tel" inputmode="tel" required></label>
<p class="err" id="e-telefono" hidden>Escriba un teléfono de 10 dígitos.</p>
<label>Tipo de trámite<select name="tramite">{opts}</select></label>
<label>Mensaje<textarea name="mensaje" rows="4"></textarea></label>
<input type="text" name="empresa" class="trampa" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="chk"><input type="checkbox" name="consentimiento" required><span>Acepto el <a href="aviso-de-privacidad.html">aviso de privacidad</a>.</span></label>
<p class="err" id="e-consentimiento" hidden>Para enviar, acepte el aviso de privacidad.</p>
<button type="submit" class="btn">{e(F["boton"])}</button>
<p class="ok" role="status" hidden>{e(F["exito"])}</p>
</form>
</div></section>
</main>
{footer()}
{FAB}
<script type="application/ld+json">{json.dumps(LD, ensure_ascii=False)}</script>
<script src="sitio.js" defer></script>
</body></html>'''
open("referencia/index.html", "w", encoding="utf-8").write(INDEX)

# ---- aviso ----
aviso_md = open("contenido/aviso-de-privacidad.md", encoding="utf-8").read()
aviso_html = subprocess.run(["pandoc", "-f", "markdown", "-t", "html"], input=aviso_md, capture_output=True, text=True, check=True).stdout
AVISO = head("Aviso de privacidad · " + N["nombre_largo"], "Aviso de privacidad del sitio web de la " + N["nombre_largo"] + ".",
             D["sitio"]["url"] + "/aviso-de-privacidad") + f'''
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
{header("index.html")}
<main id="contenido" class="sec"><div class="in legal">{aviso_html}<p><a class="lnk-flecha" href="index.html">← Volver al inicio</a></p></div></main>
{footer("index.html")}
{FAB}
<script src="sitio.js" defer></script>
</body></html>'''
open("referencia/aviso-de-privacidad.html", "w", encoding="utf-8").write(AVISO)
print("ok")
