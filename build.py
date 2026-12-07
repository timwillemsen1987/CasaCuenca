"""Bouwt de Casa Cuenca website in drie talen (nl, en, es).

Gebruik:  python3 build.py
Alle teksten staan hieronder in TEKST. Pas ze aan en draai het script opnieuw.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
LANGS = ["nl", "en", "es"]
LANG_NAMES = {"nl": "Nederlands", "en": "English", "es": "Español"}
PAGES = ["index", "house", "trips", "contact"]

# Contactgegevens: vul hier je e-mailadres in (leeg = er staat "volgt binnenkort").
EMAIL = "timwillemsen1987@hotmail.com"

GALLERY = [
    ("huis-voorkant", {"nl": "De voorkant van het huis", "en": "The front of the house", "es": "La fachada de la casa"}),
    ("woonkamer", {"nl": "Woon- en eetkamer", "en": "Living and dining room", "es": "Sala y comedor"}),
    ("terras", {"nl": "Overdekt terras met uitzicht", "en": "Covered terrace with a view", "es": "Terraza cubierta con vista"}),
    ("woonkamer-2", {"nl": "Zithoek bij de grote ramen", "en": "Seating by the large windows", "es": "Sala junto a los ventanales"}),
    ("raam-uitzicht", {"nl": "Uitzicht vanuit het raam", "en": "The view from the window", "es": "La vista desde la ventana"}),
    ("slaapkamer", {"nl": "Slaapkamer", "en": "Bedroom", "es": "Dormitorio"}),
    ("badkamer", {"nl": "Badkamer", "en": "Bathroom", "es": "Baño"}),
    ("huis-zijkant", {"nl": "Het huis tussen de bergen", "en": "The house among the mountains", "es": "La casa entre montañas"}),
    ("huis-tuin", {"nl": "Tuin en oprit", "en": "Garden and driveway", "es": "Jardín y entrada"}),
    ("uitzicht-dak", {"nl": "Uitzicht over de vallei", "en": "View over the valley", "es": "Vista sobre el valle"}),
    ("uitzicht", {"nl": "Wolken boven de Andes", "en": "Clouds over the Andes", "es": "Nubes sobre los Andes"}),
]

TRIPS = [
    {"icon": "⛪", "time": {"nl": "In de stad", "en": "In the city", "es": "En la ciudad"},
     "title": {"nl": "Historisch centrum van Cuenca", "en": "Historic centre of Cuenca", "es": "Centro histórico de Cuenca"},
     "text": {
        "nl": "Het koloniale centrum staat sinds 1999 op de UNESCO-werelderfgoedlijst. Bekijk de blauwe koepels van de Nieuwe Kathedraal, loop over de bloemenmarkt en wandel langs de rivier de Tomebamba.",
        "en": "The colonial centre has been a UNESCO World Heritage Site since 1999. See the blue domes of the New Cathedral, browse the flower market and stroll along the Tomebamba river.",
        "es": "El centro colonial es Patrimonio Cultural de la Humanidad de la UNESCO desde 1999. Visite las cúpulas azules de la Catedral Nueva, el mercado de flores y pasee junto al río Tomebamba."}},
    {"icon": "🎩", "time": {"nl": "In de stad", "en": "In the city", "es": "En la ciudad"},
     "title": {"nl": "Panamahoeden", "en": "Panama hats", "es": "Sombreros de paja toquilla"},
     "text": {
        "nl": "De beroemde 'panamahoed' komt eigenlijk uit Ecuador, en Cuenca is het centrum van het vlechten. In de werkplaatsen en musea in de stad zie je hoe de hoeden van toquilla-stro worden gemaakt.",
        "en": "The famous 'Panama hat' actually comes from Ecuador, and Cuenca is the centre of its weaving. Workshops and museums in town show how the toquilla straw hats are made.",
        "es": "El famoso 'Panama hat' es en realidad ecuatoriano, y Cuenca es el centro de su tejido. En talleres y museos de la ciudad se puede ver cómo se elaboran los sombreros de paja toquilla."}},
    {"icon": "🌄", "time": {"nl": "± 15 min", "en": "± 15 min", "es": "± 15 min"},
     "title": {"nl": "Mirador de Turi", "en": "Mirador de Turi", "es": "Mirador de Turi"},
     "text": {
        "nl": "Uitkijkpunt bij een kerkje op een heuvel, met een weids uitzicht over de hele stad. Vooral mooi bij zonsondergang en 's avonds als de lichtjes aangaan.",
        "en": "A lookout by a small hilltop church with a sweeping view over the whole city. Especially beautiful at sunset and in the evening when the lights come on.",
        "es": "Un mirador junto a una iglesia en la colina con una amplia vista de toda la ciudad. Especialmente bonito al atardecer y de noche, cuando se encienden las luces."}},
    {"icon": "♨️", "time": {"nl": "± 20 min", "en": "± 20 min", "es": "± 20 min"},
     "title": {"nl": "Warmwaterbronnen van Baños", "en": "Hot springs of Baños", "es": "Aguas termales de Baños"},
     "text": {
        "nl": "In het dorpje Baños, net buiten Cuenca, kun je ontspannen in thermale baden met warm bronwater. Een ideale middag na een dag wandelen.",
        "en": "In the village of Baños, just outside Cuenca, you can relax in thermal pools fed by warm spring water. Perfect after a day of hiking.",
        "es": "En el pueblo de Baños, a las afueras de Cuenca, puede relajarse en piscinas termales de agua natural. Ideal después de un día de caminata."}},
    {"icon": "🏞️", "time": {"nl": "± 45 min", "en": "± 45 min", "es": "± 45 min"},
     "title": {"nl": "Nationaal Park Cajas", "en": "Cajas National Park", "es": "Parque Nacional Cajas"},
     "text": {
        "nl": "Ruig hooggebergte met honderden meren, mos, lage bossen en páramo, op zo'n 3.100 tot 4.450 meter hoogte. Prachtige wandelroutes voor elk niveau. Neem warme kleren en regenkleding mee: het weer verandert er snel.",
        "en": "Rugged highlands with hundreds of lakes, moss, dwarf forests and páramo, at about 3,100 to 4,450 metres. Beautiful trails for every level. Bring warm clothes and rain gear: the weather changes quickly.",
        "es": "Páramo andino con cientos de lagunas, musgos y bosques de altura, entre unos 3.100 y 4.450 metros. Senderos preciosos para todos los niveles. Lleve ropa abrigada e impermeable: el clima cambia rápido."}},
    {"icon": "💍", "time": {"nl": "± 1 uur", "en": "± 1 hour", "es": "± 1 hora"},
     "title": {"nl": "Gualaceo en Chordeleg", "en": "Gualaceo and Chordeleg", "es": "Gualaceo y Chordeleg"},
     "text": {
        "nl": "Twee gezellige dorpen in een groene vallei. Gualaceo heeft een kleurrijke markt en ambachtelijke weefsels; Chordeleg staat bekend om zijn fijne zilveren en gouden filigraan-sieraden.",
        "en": "Two charming villages in a green valley. Gualaceo has a colourful market and handwoven textiles; Chordeleg is known for its fine silver and gold filigree jewellery.",
        "es": "Dos pueblos encantadores en un valle verde. Gualaceo tiene un mercado colorido y tejidos artesanales; Chordeleg es famoso por su joyería de filigrana en plata y oro."}},
    {"icon": "💧", "time": {"nl": "± 1 uur", "en": "± 1 hour", "es": "± 1 hora"},
     "title": {"nl": "Waterval van Girón", "en": "Girón waterfall", "es": "Cascada de Girón"},
     "text": {
        "nl": "Een korte, mooie wandeling naar de waterval El Chorro de Girón, ten zuiden van Cuenca. Leuk voor een halve dag met het hele gezin.",
        "en": "A short, scenic walk to the El Chorro de Girón waterfall, south of Cuenca. A great half-day outing for the whole family.",
        "es": "Una caminata corta y bonita hasta la cascada El Chorro de Girón, al sur de Cuenca. Un buen paseo de medio día para toda la familia."}},
    {"icon": "🏛️", "time": {"nl": "± 2 uur", "en": "± 2 hours", "es": "± 2 horas"},
     "title": {"nl": "Ingapirca", "en": "Ingapirca", "es": "Ingapirca"},
     "text": {
        "nl": "De grootste Inca-ruïnes van Ecuador, met de bekende Zonnetempel. Een mooie dagtocht door het Andeslandschap ten noorden van Cuenca.",
        "en": "The largest Inca ruins in Ecuador, with the famous Temple of the Sun. A lovely day trip through the Andean landscape north of Cuenca.",
        "es": "Las ruinas incas más grandes del Ecuador, con el famoso Templo del Sol. Una excursión de un día por el paisaje andino al norte de Cuenca."}},
]

T = {
    "site": {l: "Casa Cuenca" for l in LANGS},
    "nav": {
        "nl": {"index": "Home", "house": "Het huis", "trips": "Uitstapjes", "contact": "Contact"},
        "en": {"index": "Home", "house": "The house", "trips": "Trips", "contact": "Contact"},
        "es": {"index": "Inicio", "house": "La casa", "trips": "Excursiones", "contact": "Contacto"},
    },
    "tagline": {
        "nl": "Een huis met uitzicht over de Andes, vlak bij Cuenca, Ecuador",
        "en": "A home with a view over the Andes, close to Cuenca, Ecuador",
        "es": "Una casa con vista a los Andes, cerca de Cuenca, Ecuador",
    },
    "hero_cta": {"nl": "Bekijk het huis", "en": "See the house", "es": "Ver la casa"},
    "home_intro_title": {"nl": "Welkom", "en": "Welcome", "es": "Bienvenidos"},
    "home_intro": {
        "nl": "Op een groene heuvel boven de vallei staat ons huis: licht, ruim en met een uitzicht over de bergen dat elke dag anders is. Van hieruit ontdek je de koloniale stad Cuenca, de meren van Nationaal Park Cajas en de dorpjes en markten in de omgeving.",
        "en": "Our house sits on a green hillside above the valley: bright, spacious and with a mountain view that is different every day. From here you can explore the colonial city of Cuenca, the lakes of Cajas National Park and the villages and markets of the region.",
        "es": "Nuestra casa está en una colina verde sobre el valle: luminosa, amplia y con una vista a las montañas que cambia cada día. Desde aquí puede descubrir la ciudad colonial de Cuenca, las lagunas del Parque Nacional Cajas y los pueblos y mercados de la región.",
    },
    "home_cards": {
        "nl": [("Het uitzicht", "Grote ramen en een overdekt terras kijken uit over de vallei en de bergtoppen."),
               ("Ruimte", "Een ruime tuin met gras om te spelen, en volop plek om buiten te zitten."),
               ("De omgeving", "Natuurparken, warmwaterbronnen, Inca-ruïnes en ambachtelijke dorpjes in de buurt.")],
        "en": [("The view", "Large windows and a covered terrace look out over the valley and the peaks."),
               ("Space", "A large lawn to play on and plenty of room to sit outside."),
               ("The area", "National parks, hot springs, Inca ruins and craft villages nearby.")],
        "es": [("La vista", "Grandes ventanales y una terraza cubierta con vista al valle y a las montañas."),
               ("Espacio", "Un amplio jardín de césped para jugar y mucho lugar para estar afuera."),
               ("Los alrededores", "Parques naturales, aguas termales, ruinas incas y pueblos artesanales cerca.")],
    },
    "home_trips_title": {"nl": "Ontdek de omgeving", "en": "Explore the area", "es": "Descubra los alrededores"},
    "home_trips_cta": {"nl": "Alle uitstapjes", "en": "All trips", "es": "Todas las excursiones"},
    "house_title": {"nl": "Het huis", "en": "The house", "es": "La casa"},
    "house_intro": {
        "nl": "Het huis is gebouwd met warme baksteen, houten balken en een dak van rode dakpannen, in de stijl van de streek. Alles ligt op één verdieping, met 3 slaapkamers en 2 badkamers, en er is plaats voor maximaal 6 gasten. De woon- en eetkamer loopt via grote glazen deuren over in een overdekt terras, met daarvoor een grote grasvlakte en het uitzicht over de vallei.",
        "en": "The house is built with warm brick, wooden beams and a red tiled roof, in the style of the region. Everything is on one floor, with 3 bedrooms and 2 bathrooms, and it sleeps up to 6 guests. The living and dining room opens through large glass doors onto a covered terrace, with a big lawn in front and the view over the valley beyond.",
        "es": "La casa está construida con ladrillo, vigas de madera y techo de teja roja, al estilo de la región. Todo está en una sola planta, con 3 dormitorios y 2 baños, y tiene capacidad para hasta 6 huéspedes. La sala y el comedor se abren con grandes puertas de vidrio a una terraza cubierta, con un amplio jardín de césped delante y la vista del valle al fondo.",
    },
    "house_features_title": {"nl": "Wat je er vindt", "en": "What you'll find", "es": "Qué encontrará"},
    "house_features": {
        "nl": ["3 slaapkamers en 2 badkamers", "Plaats voor maximaal 6 gasten", "Uitzicht over de bergen en de vallei", "Lichte woon- en eetkamer met houten balkenplafond", "Overdekt terras", "Grote grastuin", "Slaapkamers met uitzicht", "Moderne badkamers", "Parkeerplaats op eigen terrein"],
        "en": ["3 bedrooms and 2 bathrooms", "Sleeps up to 6 guests", "Views over the mountains and the valley", "Bright living and dining room with wooden beamed ceiling", "Covered terrace", "Large lawn", "Bedrooms with a view", "Modern bathrooms", "Private parking"],
        "es": ["3 dormitorios y 2 baños", "Capacidad para 6 huéspedes como máximo", "Vista a las montañas y al valle", "Sala y comedor luminosos con techo de vigas de madera", "Terraza cubierta", "Amplio jardín de césped", "Dormitorios con vista", "Baños modernos", "Estacionamiento privado"],
    },
    "gallery_title": {"nl": "Foto's", "en": "Photos", "es": "Fotos"},
    "trips_title": {"nl": "Uitstapjes rond Cuenca", "en": "Trips around Cuenca", "es": "Excursiones cerca de Cuenca"},
    "trips_intro": {
        "nl": "Cuenca ligt op ongeveer 2.500 meter hoogte in de Andes. Binnen een paar uur rijden vind je hooggebergte, warme bronnen, Inca-geschiedenis en traditionele ambachten. De reistijden zijn bij benadering, met de auto vanaf Cuenca.",
        "en": "Cuenca lies at about 2,500 metres in the Andes. Within a few hours' drive you'll find high mountains, hot springs, Inca history and traditional crafts. Travel times are approximate, by car from Cuenca.",
        "es": "Cuenca está a unos 2.500 metros de altura en los Andes. A pocas horas en auto hay páramo, aguas termales, historia inca y artesanía tradicional. Los tiempos son aproximados, en auto desde Cuenca.",
    },
    "contact_title": {"nl": "Contact", "en": "Contact", "es": "Contacto"},
    "contact_intro": {
        "nl": "Vragen over het huis of de omgeving? Neem gerust contact met ons op.",
        "en": "Questions about the house or the area? Feel free to get in touch.",
        "es": "¿Preguntas sobre la casa o la zona? No dude en escribirnos.",
    },
    "email_label": {"nl": "E-mail", "en": "Email", "es": "Correo"},
    "email_soon": {"nl": "Volgt binnenkort", "en": "Coming soon", "es": "Próximamente"},
    "location_label": {"nl": "Locatie", "en": "Location", "es": "Ubicación"},
    "location": {"nl": "Omgeving Cuenca, provincie Azuay, Ecuador", "en": "Cuenca area, Azuay province, Ecuador", "es": "Alrededores de Cuenca, provincia del Azuay, Ecuador"},
    "lang_label": {"nl": "Taal", "en": "Language", "es": "Idioma"},
    "close": {"nl": "Sluiten", "en": "Close", "es": "Cerrar"},
}


def nav(lang, page):
    items = "".join(
        f'<a href="{p}.html"{" aria-current=\"page\"" if p == page else ""}>{T["nav"][lang][p]}</a>'
        for p in PAGES)
    langs = "".join(
        f'<a href="../{l}/{page}.html" lang="{l}" hreflang="{l}"'
        f'{" aria-current=\"true\"" if l == lang else ""} title="{LANG_NAMES[l]}">{l.upper()}</a>'
        for l in LANGS)
    return f'''<header class="top">
  <a class="brand" href="index.html">Casa <span>Cuenca</span></a>
  <button class="menu-btn" aria-label="Menu" aria-expanded="false">☰</button>
  <nav class="main-nav">{items}</nav>
  <nav class="langs" aria-label="{T["lang_label"][lang]}">{langs}</nav>
</header>'''


def page_shell(lang, page, title, body, desc):
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="../{l}/{page}.html">' for l in LANGS)
    full_title = "Casa Cuenca" if page == "index" else f"{title} · Casa Cuenca"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(desc)}">
{alts}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/style.css">
</head>
<body class="page-{page}">
{nav(lang, page)}
<main>
{body}
</main>
<footer class="foot">
  <p>Casa Cuenca · {T["location"][lang]}</p>
</footer>
<div class="lightbox" hidden><button class="lb-close" aria-label="{T["close"][lang]}">×</button><img alt=""><p class="lb-cap"></p></div>
<script src="../assets/site.js"></script>
</body>
</html>
'''


def trip_cards(lang, trips):
    return "".join(f'''<article class="trip">
  <div class="trip-icon" aria-hidden="true">{t["icon"]}</div>
  <div><p class="trip-time">{t["time"][lang]}</p><h3>{t["title"][lang]}</h3><p>{t["text"][lang]}</p></div>
</article>''' for t in trips)


def build_index(lang):
    cards = "".join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in T["home_cards"][lang])
    body = f'''<section class="hero" style="background-image:url('../images/hero.jpg')">
  <div class="hero-inner">
    <h1>Casa Cuenca</h1>
    <p>{T["tagline"][lang]}</p>
    <a class="btn" href="house.html">{T["hero_cta"][lang]}</a>
  </div>
</section>
<section class="wrap intro">
  <h2>{T["home_intro_title"][lang]}</h2>
  <p class="lead">{T["home_intro"][lang]}</p>
  <div class="cards">{cards}</div>
</section>
<section class="split">
  <img src="../images/terras.jpg" alt="{GALLERY[2][1][lang]}" loading="lazy">
  <img src="../images/raam-uitzicht.jpg" alt="{GALLERY[4][1][lang]}" loading="lazy">
</section>
<section class="wrap">
  <h2>{T["home_trips_title"][lang]}</h2>
  <div class="trips">{trip_cards(lang, [TRIPS[0], TRIPS[4], TRIPS[7]])}</div>
  <p class="center"><a class="btn btn-outline" href="trips.html">{T["home_trips_cta"][lang]}</a></p>
</section>'''
    return page_shell(lang, "index", "Casa Cuenca", body, T["tagline"][lang])


def build_house(lang):
    feats = "".join(f"<li>{f}</li>" for f in T["house_features"][lang])
    gal = "".join(f'''<figure><a href="../images/{n}.jpg" data-caption="{escape(c[lang])}"><img src="../images/{n}-klein.jpg" alt="{escape(c[lang])}" loading="lazy"></a><figcaption>{c[lang]}</figcaption></figure>'''
                  for n, c in GALLERY)
    body = f'''<section class="page-head" style="background-image:url('../images/huis-voorkant.jpg')"><h1>{T["house_title"][lang]}</h1></section>
<section class="wrap house-intro">
  <p class="lead">{T["house_intro"][lang]}</p>
  <div class="features"><h2>{T["house_features_title"][lang]}</h2><ul>{feats}</ul></div>
</section>
<section class="wrap">
  <h2>{T["gallery_title"][lang]}</h2>
  <div class="gallery">{gal}</div>
</section>'''
    return page_shell(lang, "house", T["house_title"][lang], body, T["house_intro"][lang][:155])


def build_trips(lang):
    body = f'''<section class="page-head" style="background-image:url('../images/uitzicht.jpg')"><h1>{T["trips_title"][lang]}</h1></section>
<section class="wrap">
  <p class="lead">{T["trips_intro"][lang]}</p>
  <div class="trips">{trip_cards(lang, TRIPS)}</div>
</section>'''
    return page_shell(lang, "trips", T["trips_title"][lang], body, T["trips_intro"][lang][:155])


def build_contact(lang):
    email = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else T["email_soon"][lang]
    body = f'''<section class="page-head" style="background-image:url('../images/uitzicht-dak.jpg')"><h1>{T["contact_title"][lang]}</h1></section>
<section class="wrap contact">
  <p class="lead">{T["contact_intro"][lang]}</p>
  <dl>
    <dt>{T["email_label"][lang]}</dt><dd>{email}</dd>
    <dt>{T["location_label"][lang]}</dt><dd>{T["location"][lang]}</dd>
  </dl>
</section>'''
    return page_shell(lang, "contact", T["contact_title"][lang], body, T["contact_intro"][lang])


ROOT_INDEX = '''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Casa Cuenca</title>
<link rel="alternate" hreflang="nl" href="nl/index.html"><link rel="alternate" hreflang="en" href="en/index.html"><link rel="alternate" hreflang="es" href="es/index.html">
<script>
(function(){var l=(navigator.languages&&navigator.languages[0]||navigator.language||"en").slice(0,2).toLowerCase();
if(["nl","en","es"].indexOf(l)<0)l="en";location.replace(l+"/index.html");})();
</script>
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="chooser">
<h1>Casa Cuenca</h1>
<p><a class="btn" href="nl/index.html">Nederlands</a> <a class="btn" href="en/index.html">English</a> <a class="btn" href="es/index.html">Español</a></p>
</body>
</html>
'''

if __name__ == "__main__":
    builders = {"index": build_index, "house": build_house, "trips": build_trips, "contact": build_contact}
    for lang in LANGS:
        d = ROOT / lang
        d.mkdir(exist_ok=True)
        for p, fn in builders.items():
            (d / f"{p}.html").write_text(fn(lang), encoding="utf-8")
    (ROOT / "index.html").write_text(ROOT_INDEX, encoding="utf-8")
    (ROOT / ".nojekyll").write_text("")
    print("Klaar: site gebouwd in", ", ".join(LANGS))
