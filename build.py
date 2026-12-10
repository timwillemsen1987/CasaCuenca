"""Bouwt de Mirador Cuenca website in drie talen (nl, en, es).

Gebruik:  python3 build.py
Alle teksten staan hieronder in TEKST. Pas ze aan en draai het script opnieuw.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
LANGS = ["en", "es", "nl"]
LANG_NAMES = {"nl": "Nederlands", "en": "English", "es": "Español"}
PAGES = ["index", "house", "location", "trips", "food", "book", "about", "contact"]
SITE_URL = "https://miradorcuenca.com"

# Contactgegevens: vul hier je e-mailadres in (leeg = er staat "volgt binnenkort").
EMAIL = "timwillemsen1987@hotmail.com"
# WhatsApp-nummer met landcode, alleen cijfers, bijv. "31612345678". Leeg = geen knop.
WHATSAPP = "31644144811"
PRICE_PER_NIGHT = 80  # in US-dollars
CLEANING_FEE = 20     # eenmalig per verblijf, in US-dollars
MIN_NIGHTS = 2
MAX_GUESTS = 6

# Reviews van echte gasten. Voorbeeld:
# {"name": "Anna en Peter", "from": "Utrecht", "date": "2026-11", "stars": 5,
#  "text": "Prachtig huis ...", "lang": "nl"}
REVIEWS = []

# Bezette data staan in assets/bezet.json (van = aankomst, tot = vertrekdag).

GALLERY = [
    ("huis-voorkant", {"nl": "De voorkant van het huis", "en": "The front of the house", "es": "La fachada de la casa"}),
    ("huis-avond", {"nl": "Het huis bij avondlicht", "en": "The house in the evening light", "es": "La casa al atardecer"}),
    ("woonkamer-raam", {"nl": "De woonkamer met het grote raam", "en": "The living room and its big picture window", "es": "La sala con su gran ventanal"}),
    ("woonkamer", {"nl": "Woon- en eetkamer", "en": "Living and dining room", "es": "Sala y comedor"}),
    ("keuken", {"nl": "De keuken met kookeiland", "en": "The kitchen with its island", "es": "La cocina con isla"}),
    ("badkamer", {"nl": "Badkamer met inloopdouche", "en": "Bathroom with walk-in shower", "es": "Baño con ducha"}),
    ("huis-terras", {"nl": "Het huis met het overdekte terras", "en": "The house and its covered terrace", "es": "La casa con su terraza cubierta"}),
    ("terras-balken", {"nl": "Het overdekte terras onder de houten balken", "en": "The covered terrace beneath the wooden beams", "es": "La terraza cubierta bajo las vigas de madera"}),
    ("terras", {"nl": "Uitzicht vanaf het overdekte terras", "en": "The view from the covered terrace", "es": "La vista desde la terraza cubierta"}),
    ("tuin-voetbal", {"nl": "De tuin, met plek om te voetballen", "en": "The garden, with room for football", "es": "El jardín, con espacio para jugar fútbol"}),
    ("huis-vallei", {"nl": "Het huis boven de vallei", "en": "The house above the valley", "es": "La casa sobre el valle"}),
    ("huis-zijkant", {"nl": "Het huis tussen de bergen", "en": "The house among the mountains", "es": "La casa entre montañas"}),
    ("zonsondergang", {"nl": "Zonsondergang vanuit de tuin", "en": "Sunset from the garden", "es": "Atardecer desde el jardín"}),
]

# Foto's van de slaapkamers en bedden (pagina Het huis)
BEDROOMS = [
    ("slaapkamer", {"nl": "Slaapkamer met uitzicht over de bergen", "en": "Bedroom with a view of the mountains", "es": "Dormitorio con vista a las montañas"}),
    ("slaapkamer-bedden", {"nl": "Slaapkamer met een tweepersoonsbed en een eenpersoonsbed", "en": "Bedroom with a double bed and a single bed", "es": "Dormitorio con una cama doble y una individual"}),
    ("slaapkamer-twee", {"nl": "Het eenpersoonsbed bij het raam", "en": "The single bed by the window", "es": "La cama individual junto a la ventana"}),
    ("slaapkamer-dubbel", {"nl": "Tweepersoonsbed met gestoffeerd hoofdbord", "en": "Double bed with upholstered headboard", "es": "Cama doble con cabecera tapizada"}),
]
BEDROOMS_TITLE = {"nl": "De slaapkamers en bedden", "en": "The bedrooms and beds", "es": "Los dormitorios y las camas"}
BEDROOMS_INTRO = {
    "nl": f"Drie slaapkamers met plek voor maximaal {MAX_GUESTS} gasten. Beddengoed en handdoeken liggen voor je klaar.",
    "en": f"Three bedrooms with room for up to {MAX_GUESTS} guests. Bed linen and towels are ready for you.",
    "es": f"Tres dormitorios con espacio para hasta {MAX_GUESTS} huéspedes. La ropa de cama y las toallas están listas para usted.",
}

TRIPS = [
    {"icon": "⛪", "time": {"nl": "In de stad", "en": "In the city", "es": "En la ciudad"},
     "title": {"nl": "Historisch centrum van Cuenca", "en": "Historic centre of Cuenca", "es": "Centro histórico de Cuenca"},
     "text": {
        "nl": "Het koloniale centrum staat sinds 1999 op de UNESCO-werelderfgoedlijst. Bekijk de blauwe koepels van de Nieuwe Kathedraal, loop over de bloemenmarkt en wandel langs de rivier de Tomebamba.",
        "en": "The colonial centre has been a UNESCO World Heritage Site since 1999. See the blue domes of the New Cathedral, browse the flower market and stroll along the Tomebamba river.",
        "es": "El centro colonial es Patrimonio Cultural de la Humanidad de la UNESCO desde 1999. Visite las cúpulas azules de la Catedral Nueva, el mercado de flores y pasee junto al río Tomebamba."}},
    {"icon": "🎩", "time": {"nl": "In de stad", "en": "In the city", "es": "En la ciudad"},
     "title": {"nl": "Werkplaats van panamahoeden", "en": "Panama hat workshop", "es": "Taller de sombreros de paja toquilla"},
     "text": {
        "nl": "De beroemde 'panamahoed' komt eigenlijk uit Ecuador, en Cuenca is het centrum van het vlechten. In de werkplaatsen en musea in de stad zie je hoe de hoeden van toquilla-stro worden gemaakt.",
        "en": "The famous 'Panama hat' actually comes from Ecuador, and Cuenca is the centre of its weaving. Workshops and museums in town show how the toquilla straw hats are made.",
        "es": "El famoso 'Panama hat' es en realidad ecuatoriano, y Cuenca es el centro de su tejido. En talleres y museos de la ciudad se puede ver cómo se elaboran los sombreros de paja toquilla."}},
    {"icon": "🌄", "time": {"nl": "± 15 min", "en": "± 15 min", "es": "± 15 min"},
     "title": {"nl": "Zonsondergang bij de Mirador de Turi", "en": "Sunset at the Mirador de Turi", "es": "Atardecer en el Mirador de Turi"},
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
    {"icon": "🌸", "time": {"nl": "± 45 min", "en": "± 45 min", "es": "± 45 min"},
     "title": {"nl": "Paute", "en": "Paute", "es": "Paute"},
     "text": {
        "nl": "Een groen riviervalletje ten oosten van Cuenca, bekend om zijn bloemenkwekerijen en fruitboomgaarden. Wandel langs de rivier, bezoek de markt en proef het lokale fruit. Vanaf het huis ben je er snel.",
        "en": "A green river valley east of Cuenca, known for its flower farms and orchards. Walk along the river, visit the market and taste the local fruit. It's close to the house.",
        "es": "Un valle verde junto al río, al este de Cuenca, conocido por sus florícolas y huertos frutales. Pasee junto al río, visite el mercado y pruebe la fruta local. Queda cerca de la casa."}},
    {"icon": "🏛️", "time": {"nl": "± 2 uur", "en": "± 2 hours", "es": "± 2 horas"},
     "title": {"nl": "Ingapirca", "en": "Ingapirca", "es": "Ingapirca"},
     "text": {
        "nl": "De grootste Inca-ruïnes van Ecuador, met de bekende Zonnetempel. Een mooie dagtocht door het Andeslandschap ten noorden van Cuenca.",
        "en": "The largest Inca ruins in Ecuador, with the famous Temple of the Sun. A lovely day trip through the Andean landscape north of Cuenca.",
        "es": "Las ruinas incas más grandes del Ecuador, con el famoso Templo del Sol. Una excursión de un día por el paisaje andino al norte de Cuenca."}},
]

T = {
    "site": {l: "Mirador Cuenca" for l in LANGS},
    "nav": {
        "nl": {"index": "Home", "house": "Het huis", "trips": "Ervaringen", "contact": "Contact"},
        "en": {"index": "Home", "house": "The house", "trips": "Experiences", "contact": "Contact"},
        "es": {"index": "Inicio", "house": "La casa", "trips": "Experiencias", "contact": "Contacto"},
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
        "nl": ["3 slaapkamers en 2 badkamers", "Plaats voor maximaal 6 gasten", "Uitzicht over de bergen en de vallei", "Lichte woon- en eetkamer met houten balkenplafond", "Snelle wifi via glasvezel", "Warm water", "Handdoeken en beddengoed aanwezig", "Overdekt terras", "Grote grastuin", "Slaapkamers met uitzicht", "Moderne badkamers", "Parkeerplaats op eigen terrein", "Ophaalservice vanaf het vliegveld"],
        "en": ["3 bedrooms and 2 bathrooms", "Sleeps up to 6 guests", "Views over the mountains and the valley", "Bright living and dining room with wooden beamed ceiling", "Fast fibre-optic Wi-Fi", "Hot water", "Towels and bed linen provided", "Covered terrace", "Large lawn", "Bedrooms with a view", "Modern bathrooms", "Private parking", "Airport pick-up service"],
        "es": ["3 dormitorios y 2 baños", "Capacidad para 6 huéspedes como máximo", "Vista a las montañas y al valle", "Sala y comedor luminosos con techo de vigas de madera", "Wi-Fi rápido por fibra óptica", "Agua caliente", "Toallas y ropa de cama incluidas", "Terraza cubierta", "Amplio jardín de césped", "Dormitorios con vista", "Baños modernos", "Estacionamiento privado", "Servicio de recogida en el aeropuerto"],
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
    "book_title": {"nl": "Prijzen & beschikbaarheid", "en": "Rates & availability", "es": "Precios y disponibilidad"},
    "per_night": {"nl": "per nacht", "en": "per night", "es": "por noche"},
    "price_notes": {
        "nl": [f"Voor het hele huis, tot {MAX_GUESTS} gasten", "3 slaapkamers en 2 badkamers", f"Eenmalige schoonmaakkosten: ${CLEANING_FEE}", f"Minimaal {MIN_NIGHTS} nachten", "Prijs in Amerikaanse dollars (de munteenheid van Ecuador)", "Ophalen van het vliegveld mogelijk: vraag ernaar in je aanvraag"],
        "en": [f"For the whole house, up to {MAX_GUESTS} guests", "3 bedrooms and 2 bathrooms", f"One-time cleaning fee: ${CLEANING_FEE}", f"Minimum stay: {MIN_NIGHTS} nights", "Price in US dollars (Ecuador's currency)", "Airport pick-up available: just ask in your request"],
        "es": [f"Por toda la casa, hasta {MAX_GUESTS} huéspedes", "3 dormitorios y 2 baños", f"Tarifa única de limpieza: ${CLEANING_FEE}", f"Estadía mínima: {MIN_NIGHTS} noches", "Precio en dólares estadounidenses", "Recogida en el aeropuerto disponible: pídala en su solicitud"],
    },
    "rules_title": {"nl": "Goed om te weten voor je boekt", "en": "Good to know before you book", "es": "Antes de reservar"},
    "rules": {
        "nl": [
            ("💳", "Betalen", "Je betaalt vooraf per bankoverschrijving (Wise). Zodra we je aanvraag bevestigen, sturen we je de betaalgegevens per e-mail."),
            ("🔑", "Inchecken en uitchecken", "Inchecken vanaf 14.00 uur, uitchecken tot 11.00 uur. Andere tijden? Vraag het gerust, vaak kan er meer."),
            ("📆", "Minimaal verblijf", f"Je verblijft minimaal {MIN_NIGHTS} nachten."),
            ("↩️", "Annuleren", "Gratis annuleren kan tot 48 uur voor aankomst."),
            ("🧹", "Schoonmaak", f"We rekenen eenmalig ${CLEANING_FEE} schoonmaakkosten per verblijf. Handdoeken en beddengoed zijn inbegrepen."),
            ("🚭", "Huisregels", "Roken is niet toegestaan in het huis, en huisdieren kunnen helaas niet mee."),
        ],
        "en": [
            ("💳", "Payment", "You pay in advance by bank transfer (Wise). As soon as we confirm your request, we'll email you the payment details."),
            ("🔑", "Check-in and check-out", "Check-in from 2 pm, check-out by 11 am. Need different times? Just ask, we can often help."),
            ("📆", "Minimum stay", f"The minimum stay is {MIN_NIGHTS} nights."),
            ("↩️", "Cancellation", "Free cancellation up to 48 hours before arrival."),
            ("🧹", "Cleaning", f"We charge a one-time cleaning fee of ${CLEANING_FEE} per stay. Towels and bed linen are included."),
            ("🚭", "House rules", "No smoking in the house, and sorry, no pets."),
        ],
        "es": [
            ("💳", "Pago", "El pago se realiza por adelantado mediante transferencia bancaria (Wise). En cuanto confirmemos su solicitud, le enviaremos los datos de pago por correo."),
            ("🔑", "Entrada y salida", "Entrada a partir de las 14:00, salida hasta las 11:00. ¿Necesita otro horario? Pregúntenos, a menudo es posible."),
            ("📆", "Estadía mínima", f"La estadía mínima es de {MIN_NIGHTS} noches."),
            ("↩️", "Cancelación", "Cancelación gratuita hasta 48 horas antes de la llegada."),
            ("🧹", "Limpieza", f"Cobramos una tarifa única de limpieza de ${CLEANING_FEE} por estadía. Toallas y ropa de cama incluidas."),
            ("🚭", "Normas de la casa", "No se permite fumar dentro de la casa ni traer mascotas."),
        ],
    },
    "f_err_min": {"nl": f"Het minimale verblijf is {MIN_NIGHTS} nachten.", "en": f"The minimum stay is {MIN_NIGHTS} nights.", "es": f"La estadía mínima es de {MIN_NIGHTS} noches."},
    "f_incl_clean": {"nl": "incl. schoonmaak", "en": "incl. cleaning", "es": "incl. limpieza"},
    "cal_title": {"nl": "Beschikbaarheid", "en": "Availability", "es": "Disponibilidad"},
    "cal_help": {
        "nl": "Klik op je aankomstdag en daarna op je vertrekdag; de data worden dan in het formulier hieronder ingevuld.",
        "en": "Click your arrival day and then your departure day; the dates will be filled in on the form below.",
        "es": "Haga clic en el día de llegada y luego en el de salida; las fechas se completarán en el formulario de abajo.",
    },
    "cal_free": {"nl": "Beschikbaar", "en": "Available", "es": "Disponible"},
    "cal_busy": {"nl": "Bezet", "en": "Booked", "es": "Ocupado"},
    "cal_sel": {"nl": "Jouw selectie", "en": "Your selection", "es": "Su selección"},
    "prev": {"nl": "Vorige", "en": "Previous", "es": "Anterior"},
    "next": {"nl": "Volgende", "en": "Next", "es": "Siguiente"},
    "form_title": {"nl": "Stel een vraag", "en": "Ask a question", "es": "Haga una pregunta"},
    "q_note": {
        "nl": "Wil je boeken? Dat doe je op de pagina <a href=\"book.html\">Prijzen</a>.",
        "en": "Want to book? You can do that on the <a href=\"book.html\">Rates</a> page.",
        "es": "¿Quiere reservar? Puede hacerlo en la página de <a href=\"book.html\">Precios</a>.",
    },
    "f_name": {"nl": "Naam", "en": "Name", "es": "Nombre"},
    "f_email": {"nl": "E-mailadres", "en": "Email address", "es": "Correo electrónico"},
    "f_arrive": {"nl": "Aankomst", "en": "Arrival", "es": "Llegada"},
    "f_depart": {"nl": "Vertrek", "en": "Departure", "es": "Salida"},
    "f_guests": {"nl": "Aantal gasten", "en": "Number of guests", "es": "Número de huéspedes"},
    "f_msg": {"nl": "Bericht", "en": "Message", "es": "Mensaje"},
    "f_send": {"nl": "Versturen", "en": "Send", "es": "Enviar"},
    "f_optional": {"nl": "optioneel", "en": "optional", "es": "opcional"},
    "f_total": {"nl": "nachten · totaal", "en": "nights · total", "es": "noches · total"},
    "f_note": {
        "nl": "Een aanvraag is nog geen boeking: we bevestigen je verblijf per e-mail.",
        "en": "A request is not yet a booking: we'll confirm your stay by email.",
        "es": "Una solicitud aún no es una reserva: confirmaremos su estadía por correo.",
    },
    "f_err_dates": {"nl": "De vertrekdatum moet na de aankomstdatum liggen.", "en": "The departure date must be after the arrival date.", "es": "La fecha de salida debe ser posterior a la de llegada."},
    "f_err_busy": {"nl": "In deze periode is het huis (deels) bezet.", "en": "The house is (partly) booked during this period.", "es": "La casa está (parcialmente) ocupada en estas fechas."},
    "thanks_title": {"nl": "Bedankt!", "en": "Thank you!", "es": "¡Gracias!"},
    "thanks_text": {
        "nl": "Je bericht is verstuurd. We nemen zo snel mogelijk contact met je op.",
        "en": "Your message has been sent. We'll get back to you as soon as possible.",
        "es": "Su mensaje ha sido enviado. Le responderemos lo antes posible.",
    },
    "cal_pick_arrive": {"nl": "Klik op je aankomstdag.", "en": "Click your arrival day.", "es": "Haga clic en su día de llegada."},
    "cal_pick_depart": {"nl": "Kies nu je vertrekdag.", "en": "Now pick your departure day.", "es": "Ahora elija su día de salida."},
    "cal_clear": {"nl": "Wissen", "en": "Clear", "es": "Borrar"},
    "nights": {"nl": "nachten", "en": "nights", "es": "noches"},
    "f_sending": {"nl": "Bezig met versturen…", "en": "Sending…", "es": "Enviando…"},
    "f_err_send": {
        "nl": f"Het versturen is niet gelukt. Probeer het nog eens, of mail ons op {EMAIL}.",
        "en": f"Sending didn't work. Please try again, or email us at {EMAIL}.",
        "es": f"No se pudo enviar. Inténtelo de nuevo o escríbanos a {EMAIL}.",
    },
    "thanks_sum": {"nl": "Je aanvraag", "en": "Your request", "es": "Su solicitud"},
    "thanks_est": {"nl": "Geschatte prijs", "en": "Estimated price", "es": "Precio estimado"},
    "thanks_exp": {
        "nl": "We checken of de gidsen beschikbaar zijn en sturen je per e-mail de definitieve prijs en de bevestiging.",
        "en": "We'll check the guides' availability and email you the final price and confirmation.",
        "es": "Comprobaremos la disponibilidad de los guías y le enviaremos por correo el precio final y la confirmación.",
    },
    "thanks_back": {"nl": "Terug naar de homepage", "en": "Back to the homepage", "es": "Volver al inicio"},
    "reviews_title": {"nl": "Ervaringen van gasten", "en": "Guest reviews", "es": "Opiniones de huéspedes"},
    "reviews_empty": {
        "nl": "Hier verschijnen binnenkort de ervaringen van onze eerste gasten. Ben je bij ons geweest? We horen graag hoe je het vond.",
        "en": "Reviews from our first guests will appear here soon. Have you stayed with us? We'd love to hear what you thought.",
        "es": "Pronto aparecerán aquí las opiniones de nuestros primeros huéspedes. ¿Se ha alojado con nosotros? Nos encantaría saber su opinión.",
    },
    "review_cta": {"nl": "Deel je ervaring", "en": "Share your experience", "es": "Comparta su experiencia"},
    "wa_label": {"nl": "Stuur ons een WhatsApp-bericht", "en": "Send us a WhatsApp message", "es": "Envíenos un WhatsApp"},
    "wa_text": {"nl": "Hallo! Ik heb een vraag over Mirador Cuenca.", "en": "Hello! I have a question about Mirador Cuenca.", "es": "¡Hola! Tengo una pregunta sobre Mirador Cuenca."},
    "book_cta": {"nl": "Prijzen & beschikbaarheid", "en": "Rates & availability", "es": "Precios y disponibilidad"},
}
T["nav_cta"] = {"nl": "Beschikbaarheid", "en": "Availability", "es": "Disponibilidad"}
T["nav"]["nl"]["book"] = "Prijzen"
T["nav"]["nl"]["food"] = "Eten"
T["nav"]["nl"]["location"] = "Ligging"
T["nav"]["en"]["location"] = "Location"
T["nav"]["es"]["location"] = "Ubicación"
T["nav"]["en"]["food"] = "Food"
T["nav"]["es"]["food"] = "Comida"
T["nav"]["en"]["book"] = "Rates"
T["nav"]["es"]["book"] = "Precios"
T["nav"]["nl"]["about"] = "Over ons"
T["nav"]["en"]["about"] = "About us"
T["nav"]["es"]["about"] = "Nosotros"
T["nav"]["nl"]["weekend"] = "Weekendje weg"
T["nav"]["en"]["weekend"] = "Weekend getaway"
T["nav"]["es"]["weekend"] = "Fin de semana"


def nav(lang, page):
    items = "".join(
        f'<a href="{p}.html"{" aria-current=\"page\"" if p == page else ""}>{T["nav"][lang][p]}</a>'
        for p in PAGES)
    langs = "".join(
        f'<a href="../{l}/{page}.html" lang="{l}" hreflang="{l}"'
        f'{" aria-current=\"true\"" if l == lang else ""} title="{LANG_NAMES[l]}">{l.upper()}</a>'
        for l in LANGS)
    return f'''<header class="top">
  <a class="brand" href="index.html">Mirador <span>Cuenca</span></a>
  <button class="menu-btn" aria-label="Menu" aria-expanded="false">☰</button>
  <nav class="main-nav">{items}</nav>
  <a class="btn nav-exp" href="weekend.html"{" aria-current=\"page\"" if page == "weekend" else ""}><span aria-hidden="true">✨</span><span class="cta-txt"> {EXP["nav"][lang]}</span></a>
  <a class="btn nav-cta" href="book.html"{" aria-current=\"page\"" if page == "book" else ""}><span class="cta-ico" aria-hidden="true">📅</span><span class="cta-txt">{T["nav_cta"][lang]}</span></a>
  <nav class="langs" aria-label="{T["lang_label"][lang]}">{langs}</nav>
</header>'''


def page_shell(lang, page, title, body, desc):
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="../{l}/{page}.html">' for l in LANGS)
    full_title = "Mirador Cuenca" if page == "index" else f"{title} · Mirador Cuenca"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(desc)}">
{alts}
<link rel="stylesheet" href="../assets/style.css?v=4">
</head>
<body class="page-{page}">
{nav(lang, page)}
<main>
{body}
</main>
<footer class="foot">
  <p>Mirador Cuenca · {T["location"][lang]} · <a href="privacy.html">{PRIVACY["footer_link"][lang]}</a></p>
</footer>
{whatsapp_button(lang)}
<div class="lightbox" hidden><button class="lb-close" aria-label="{T["close"][lang]}">×</button><img alt=""><p class="lb-cap"></p></div>
<script src="../assets/site.js?v=4"></script>
</body>
</html>
'''


WA_ICON = '<svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true"><path fill="currentColor" d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.4.7 4.7 1.9 6.7L3 29l6.9-2.2c1.9 1 4 1.6 6.1 1.6 7 0 12.7-5.7 12.7-12.7S23 3 16 3zm0 23.2c-2 0-3.9-.6-5.5-1.6l-.4-.2-4.1 1.3 1.3-4-.3-.4c-1.1-1.7-1.7-3.6-1.7-5.6C5.3 9.8 10.1 5.1 16 5.1s10.6 4.7 10.6 10.5S21.9 26.2 16 26.2zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1c-.3-.2-1.3-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2s0-.5.1-.6l.5-.6c.2-.2.2-.4.3-.6s0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.2 1.1-1.2 2.8 1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.7 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'


def whatsapp_button(lang):
    if not WHATSAPP:
        return ""
    from urllib.parse import quote
    return (f'<a class="wa-btn" href="https://wa.me/{WHATSAPP}?text={quote(T["wa_text"][lang])}" '
            f'target="_blank" rel="noopener" aria-label="{T["wa_label"][lang]}" title="{T["wa_label"][lang]}">{WA_ICON}</a>')


def form_data_attrs(lang):
    return (f'data-sending="{escape(T["f_sending"][lang])}" data-err-send="{escape(T["f_err_send"][lang])}" '
            f'data-price="{PRICE_PER_NIGHT}" data-cleaning="{CLEANING_FEE}" data-min="{MIN_NIGHTS}" '
            f'data-incl="{escape(T["f_incl_clean"][lang])}" data-err-min="{escape(T["f_err_min"][lang])}" '
            f'data-err-dates="{escape(T["f_err_dates"][lang])}" data-err-busy="{escape(T["f_err_busy"][lang])}"')


def calendar_block(lang, help_text):
    return f'''<p class="cal-help">{help_text}</p>
    <div class="calendar" data-lang="{lang}" data-prev="{T["prev"][lang]}" data-next="{T["next"][lang]}"
      data-pick-arrive="{escape(T["cal_pick_arrive"][lang])}" data-pick-depart="{escape(T["cal_pick_depart"][lang])}"
      data-nights="{T["nights"][lang]}" data-clear="{T["cal_clear"][lang]}"></div>
    <p class="cal-sum" aria-live="polite"></p>
    <p class="legend"><span class="lg free"></span>{T["cal_free"][lang]} <span class="lg busy"></span>{T["cal_busy"][lang]} <span class="lg sel"></span>{T["cal_sel"][lang]}</p>'''


def contact_form(lang):
    if not EMAIL:
        return ""
    return f'''<form class="booking-form question-form" name="vraag-{lang}" action="/{lang}/thanks.html" method="POST" data-netlify="true" netlify-honeypot="bot-field"
      {form_data_attrs(lang)}>
  <input type="hidden" name="form-name" value="vraag-{lang}">
  <h2>{T["form_title"][lang]}</h2>
  <input type="hidden" name="subject" value="Mirador Cuenca – nieuwe vraag via de website ({lang.upper()})">
  <input type="text" name="bot-field" class="hp" tabindex="-1" autocomplete="off">
  <div class="row">
    <label>{T["f_name"][lang]}<input type="text" name="naam" required autocomplete="name"></label>
    <label>{T["f_email"][lang]}<input type="email" name="email" required autocomplete="email"></label>
  </div>
  <label>{T["f_msg"][lang]}<textarea name="bericht" rows="6" required></textarea></label>
  <p class="form-error" role="alert" hidden></p>
  <button class="btn" type="submit">{T["f_send"][lang]}</button>
  <p class="form-note">{T["q_note"][lang]} {PRIVACY["form_consent"][lang]}</p>
</form>'''


def reviews_section(lang):
    if REVIEWS:
        items = "".join(f'''<blockquote class="review">
  <p class="stars" aria-label="{r.get("stars", 5)}/5">{"★" * r.get("stars", 5)}{"☆" * (5 - r.get("stars", 5))}</p>
  <p lang="{r.get("lang", lang)}">“{escape(r["text"])}”</p>
  <footer>{escape(r["name"])}{", " + escape(r["from"]) if r.get("from") else ""}{" · " + escape(r["date"]) if r.get("date") else ""}</footer>
</blockquote>''' for r in REVIEWS)
        inner = f'<div class="reviews">{items}</div>'
    else:
        inner = f'<p class="lead">{T["reviews_empty"][lang]}</p>'
    return f'''<section class="wrap reviews-wrap" id="reviews">
  <h2>{T["reviews_title"][lang]}</h2>
  {inner}
  <p><a class="btn btn-outline" href="contact.html">{T["review_cta"][lang]}</a></p>
</section>'''


def trip_cards(lang, trips):
    def card(t):
        img = t.get("img")
        if img and (ROOT / "images" / f"{img}.jpg").exists():
            klein = f"{img}-klein" if (ROOT / "images" / f"{img}-klein.jpg").exists() else img
            return f'''<article class="trip has-img">
  <a class="trip-img" href="../images/{img}.jpg" data-caption="{escape(t["title"][lang])}"><img src="../images/{klein}.jpg" alt="{escape(t["title"][lang])}" loading="lazy"></a>
  <div><p class="trip-time">{t["time"][lang]}</p><h3>{t["title"][lang]}</h3><p>{t["text"][lang]}</p></div>
</article>'''
        return f'''<article class="trip">
  <div class="trip-icon" aria-hidden="true">{t["icon"]}</div>
  <div><p class="trip-time">{t["time"][lang]}</p><h3>{t["title"][lang]}</h3><p>{t["text"][lang]}</p></div>
</article>'''
    return "".join(card(t) for t in trips)


STATS = {
    "nl": [("3", "slaapkamers"), ("2", "badkamers"), (str(MAX_GUESTS), "gasten"), (f"${PRICE_PER_NIGHT}", "per nacht")],
    "en": [("3", "bedrooms"), ("2", "bathrooms"), (str(MAX_GUESTS), "guests"), (f"${PRICE_PER_NIGHT}", "per night")],
    "es": [("3", "dormitorios"), ("2", "baños"), (str(MAX_GUESTS), "huéspedes"), (f"${PRICE_PER_NIGHT}", "por noche")],
}

HOME = {
    "hero_eyebrow": {"nl": "Cuenca · Ecuador", "en": "Cuenca · Ecuador", "es": "Cuenca · Ecuador"},
    "hero_text": {
        "nl": "Een licht huis op een groene heuvel, met de Andes als uitzicht en de mooiste plekken van Zuid-Ecuador om de hoek.",
        "en": "A bright home on a green hillside, with the Andes as your view and the best of southern Ecuador right around the corner.",
        "es": "Una casa luminosa en una colina verde, con los Andes como vista y lo mejor del sur del Ecuador a la vuelta de la esquina.",
    },
    "stories": [
        {"img": "uitzicht-dak",
         "eyebrow": {"nl": "Het uitzicht", "en": "The view", "es": "La vista"},
         "title": {"nl": "Wakker worden boven de vallei", "en": "Wake up above the valley", "es": "Despertar sobre el valle"},
         "text": {
            "nl": "Vanuit de woonkamer, het terras en de slaapkamers kijk je uit over de groene vallei en de bergtoppen rond Cuenca. Elke ochtend hangen de wolken weer anders tussen de bergen, en 's avonds kleurt de lucht boven de Andes.",
            "en": "From the living room, the terrace and the bedrooms you look out over the green valley and the peaks around Cuenca. Every morning the clouds drift differently between the mountains, and in the evening the sky over the Andes lights up.",
            "es": "Desde la sala, la terraza y los dormitorios se contempla el valle verde y las cumbres que rodean Cuenca. Cada mañana las nubes se mueven distinto entre las montañas, y al atardecer el cielo de los Andes se llena de color."},
         "link": None},
        {"img": "woonkamer",
         "eyebrow": {"nl": "Het huis", "en": "The house", "es": "La casa"},
         "title": {"nl": "Ruimte om thuis te komen", "en": "Room to feel at home", "es": "Espacio para sentirse en casa"},
         "text": {
            "nl": "Een gelijkvloers huis van baksteen en hout, met een ruime woon- en eetkamer die via grote glazen deuren uitkomt op het overdekte terras. Ervoor ligt een grote grastuin: ruimte voor de kinderen om te rennen, en voor jou om met een kop koffie van het uitzicht te genieten.",
            "en": "A single-storey house of brick and wood, with a spacious living and dining room opening through large glass doors onto the covered terrace. In front lies a big lawn: room for the kids to run, and for you to enjoy the view with a cup of coffee.",
            "es": "Una casa de una planta, de ladrillo y madera, con una amplia sala y comedor que se abre con grandes puertas de vidrio a la terraza cubierta. Delante, un gran jardín: espacio para que los niños corran y para que usted disfrute de la vista con un café."},
         "link": ("house.html", {"nl": "Bekijk het huis", "en": "See the house", "es": "Ver la casa"})},
        {"img": "uitzicht",
         "eyebrow": {"nl": "De omgeving", "en": "The area", "es": "Los alrededores"},
         "title": {"nl": "Avontuur om de hoek", "en": "Adventure around the corner", "es": "Aventura a la vuelta de la esquina"},
         "text": {
            "nl": "In een half uur loop je door de koloniale straatjes van Cuenca, in een uur sta je tussen de meren van Nationaal Park Cajas. Warmwaterbronnen, Inca-ruïnes, kleurrijke markten en ambachtelijke dorpjes: hier raak je niet snel uitgekeken.",
            "en": "Within half an hour you're strolling the colonial streets of Cuenca; within an hour you're among the lakes of Cajas National Park. Hot springs, Inca ruins, colourful markets and craft villages: you won't run out of things to discover.",
            "es": "En media hora estará paseando por las calles coloniales de Cuenca; en una hora, entre las lagunas del Parque Nacional Cajas. Aguas termales, ruinas incas, mercados llenos de color y pueblos artesanales: siempre habrá algo por descubrir."},
         "link": ("trips.html", {"nl": "Ontdek de ervaringen", "en": "Discover the experiences", "es": "Descubra las experiencias"})},
    ],
    "themes_eyebrow": {"nl": "Ervaringen", "en": "Experiences", "es": "Experiencias"},
    "themes_title": {"nl": "Wat ga jij beleven?", "en": "What will you experience?", "es": "¿Qué va a vivir?"},
}

THEMES = [
    {"id": "natuur", "img": "cajas-meer", "icon": "🏞️",
     "eyebrow": {"nl": "Natuur & wandelen", "en": "Nature & hiking", "es": "Naturaleza y caminatas"},
     "title": {"nl": "Nationaal Park Cajas", "en": "Cajas National Park", "es": "Parque Nacional Cajas"},
     "text": {"nl": "Op zo'n 45 minuten van Cuenca ligt Cajas: ruig hooggebergte met honderden heldere meren, mos en páramo, op 3.100 tot 4.450 meter hoogte. Neem warme kleren en regenkleding mee: het weer verandert er snel.",
              "en": "About 45 minutes from Cuenca lies Cajas: rugged highlands with hundreds of clear lakes, moss and páramo, at 3,100 to 4,450 metres. Bring warm clothes and rain gear: the weather changes quickly.",
              "es": "A unos 45 minutos de Cuenca está el Cajas: páramo andino con cientos de lagunas cristalinas y musgos, entre 3.100 y 4.450 metros. Lleve ropa abrigada e impermeable: el clima cambia rápido."},
     "items": {"nl": ["Wandelen langs de meren, voor elk niveau", "Forelvissen in een van de meren", "Lunchen met uitzicht onderweg"],
               "en": ["Hiking along the lakes, for every level", "Trout fishing in one of the lakes", "Lunch with a view along the way"],
               "es": ["Caminatas junto a las lagunas, para todos los niveles", "Pesca de truchas en una de las lagunas", "Almuerzo con vista en el camino"]},
     "link": ("#cajas", {"nl": "Bekijk de foto's uit Cajas", "en": "See the photos from Cajas", "es": "Ver las fotos del Cajas"})},
    {"id": "cultuur", "img": "kathedraal", "icon": "⛪",
     "eyebrow": {"nl": "Cultuur & geschiedenis", "en": "Culture & history", "es": "Cultura e historia"},
     "title": {"nl": "Koloniale pracht in Cuenca", "en": "Colonial splendour in Cuenca", "es": "Esplendor colonial en Cuenca"},
     "text": {"nl": "Het historische centrum van Cuenca staat sinds 1999 op de UNESCO-werelderfgoedlijst. Blikvanger is de Nieuwe Kathedraal, met haar bakstenen torens en blauwe koepels, omringd door witte koloniale gebouwen.",
              "en": "Cuenca's historic centre has been a UNESCO World Heritage Site since 1999. Its centrepiece is the New Cathedral, with its brick towers and blue domes, surrounded by white colonial buildings.",
              "es": "El centro histórico de Cuenca es Patrimonio Cultural de la Humanidad desde 1999. Su joya es la Catedral Nueva, con sus torres de ladrillo y cúpulas azules, rodeada de edificios coloniales blancos."},
     "items": {"nl": ["De Nieuwe Kathedraal en haar blauwe koepels", "Wandelen door de koloniale straten van het centrum"],
               "en": ["The New Cathedral and its blue domes", "Strolling the colonial streets of the centre"],
               "es": ["La Catedral Nueva y sus cúpulas azules", "Pasear por las calles coloniales del centro"]}},
    {"id": "proeven", "img": "eten-samen", "icon": "🌽",
     "eyebrow": {"nl": "Proeven", "en": "Flavours", "es": "Sabores"},
     "title": {"nl": "Eten zoals de locals", "en": "Eat like a local", "es": "Comer como un local"},
     "text": {"nl": "Een grote schaal om te delen: ceviche, patacones, gebakken vis en zeevruchten. Ecuadoraans eten is gezellig, royaal en betaalbaar.",
              "en": "A big platter to share: ceviche, patacones, fried fish and seafood. Ecuadorian food is sociable, generous and affordable.",
              "es": "Una gran bandeja para compartir: ceviche, patacones, pescado frito y mariscos. La comida ecuatoriana es generosa, para compartir y económica."},
     "items": {"nl": ["Tien gerechten die je moet proeven"], "en": ["Ten dishes you have to try"], "es": ["Diez platos que debe probar"]},
     "link": ("food.html", {"nl": "Naar de eetgids", "en": "To the food guide", "es": "Ver la guía gastronómica"})},
    {"id": "ontspannen", "img": "zonsondergang", "icon": "🌅",
     "eyebrow": {"nl": "Ontspannen", "en": "Relax", "es": "Relajarse"},
     "title": {"nl": "Langzaam aan", "en": "Slow down", "es": "Sin prisa"},
     "text": {"nl": "Soms is niets doen het mooiste uitstapje. Een boek op het terras, en 's avonds kijken hoe de zon achter de bergen zakt.",
              "en": "Sometimes doing nothing is the best outing. A book on the terrace, and in the evening watching the sun go down behind the mountains.",
              "es": "A veces no hacer nada es la mejor excursión. Un libro en la terraza y, al atardecer, ver cómo el sol se esconde tras las montañas."},
     "items": {"nl": ["Lezen op het overdekte terras", "Een warme canelazo bij zonsondergang"],
               "en": ["Reading on the covered terrace", "A warm canelazo at sunset"],
               "es": ["Leer en la terraza cubierta", "Un canelazo caliente al atardecer"]}},
    {"id": "kinderen", "img": "tuin-voetbal", "icon": "⚽",
     "eyebrow": {"nl": "Met kinderen", "en": "With children", "es": "Con niños"},
     "title": {"nl": "Ruimte om te spelen", "en": "Room to play", "es": "Espacio para jugar"},
     "text": {"nl": "Een grote, omheinde grastuin met een voetbaldoeltje, en de bergen als achtergrond.",
              "en": "A big, fenced lawn with a football goal, and the mountains as a backdrop.",
              "es": "Un gran jardín cercado con un arco de fútbol, y las montañas de fondo."},
     "items": {"nl": ["Voetballen en spelen in de tuin"], "en": ["Football and games in the garden"], "es": ["Fútbol y juegos en el jardín"]}},
]

# Andere ervaringen (zonder eigen foto), los vermeld op de pagina Ervaringen
OTHER_TRIPS = ["Ingapirca", "Panama hat workshop", "Girón waterfall", "Sunset at the Mirador de Turi", "Hot springs of Baños", "Gualaceo and Chordeleg", "Paute"]

TRIPS_PAGE = {
    "title": {"nl": "Ervaringen", "en": "Experiences", "es": "Experiencias"},
    "intro": {
        "nl": "Of je nu komt voor de natuur, de cultuur, het eten of gewoon de rust: vanuit Mirador Cuenca ligt het allemaal binnen handbereik. Een paar ideeën om je verblijf mee te vullen.",
        "en": "Whether you come for nature, culture, food or simply the peace and quiet: from Mirador Cuenca it's all within reach. A few ideas to fill your stay.",
        "es": "Ya sea por la naturaleza, la cultura, la comida o simplemente la tranquilidad: desde Mirador Cuenca todo está al alcance. Algunas ideas para su estadía.",
    },
    "all_eyebrow": {"nl": "Nog meer te doen", "en": "Even more to do", "es": "Aún más por hacer"},
    "all_title": {"nl": "Andere ervaringen", "en": "Other experiences", "es": "Otras experiencias"},
}

HOUSE_STORIES = [
    {"img": "woonkamer-raam",
     "eyebrow": {"nl": "Woon- en eetkamer", "en": "Living & dining", "es": "Sala y comedor"},
     "title": {"nl": "Het hart van het huis", "en": "The heart of the house", "es": "El corazón de la casa"},
     "text": {"nl": "Onder een plafond van houten balken eet je aan de lange tafel, en zit je 's avonds samen in de zithoek. Grote glazen deuren zetten de woonkamer open naar het terras en het uitzicht.",
              "en": "Beneath a ceiling of wooden beams you dine at the long table and gather in the lounge in the evening. Large glass doors open the living room onto the terrace and the view.",
              "es": "Bajo un techo de vigas de madera se come en la mesa larga y por la noche se reúne en la sala. Grandes puertas de vidrio abren la sala a la terraza y a la vista."}},
    {"img": "slaapkamer-bedden", "link": ("#slaapkamers", {"nl": "Bekijk alle bedden", "en": "See all the beds", "es": "Ver todas las camas"}),
     "eyebrow": {"nl": "Slapen", "en": "Sleeping", "es": "Dormir"},
     "title": {"nl": "Drie slaapkamers, twee badkamers", "en": "Three bedrooms, two bathrooms", "es": "Tres dormitorios, dos baños"},
     "text": {"nl": f"Er is plek voor maximaal {MAX_GUESTS} gasten, verdeeld over drie slaapkamers. Door de grote ramen kijk je ook vanuit bed over de bergen. De nachten zijn hier koel: ideaal om onder een warm dekbed te slapen.",
              "en": f"There's room for up to {MAX_GUESTS} guests across three bedrooms. Thanks to the large windows you can see the mountains even from bed. Nights here are cool: perfect for sleeping under a warm duvet.",
              "es": f"Hay espacio para hasta {MAX_GUESTS} huéspedes en tres dormitorios. Gracias a los grandes ventanales se ven las montañas incluso desde la cama. Las noches son frescas: ideales para dormir bien abrigado."}},
    {"img": "terras-zon",
     "eyebrow": {"nl": "Buiten", "en": "Outdoors", "es": "Afuera"},
     "title": {"nl": "Terras, tuin en ruimte", "en": "Terrace, garden and space", "es": "Terraza, jardín y espacio"},
     "text": {"nl": "Het overdekte terras is de mooiste plek van het huis, ook als er een bui overtrekt. Daarvoor ligt een grote grastuin, en je parkeert de auto op eigen terrein.",
              "en": "The covered terrace is the best spot in the house, even when a shower passes. In front of it lies a big lawn, and there's private parking for your car.",
              "es": "La terraza cubierta es el mejor rincón de la casa, incluso cuando pasa un chubasco. Delante hay un amplio jardín y estacionamiento privado."}},
]


def stats_row(lang):
    return '<dl class="stats">' + "".join(
        f'<div><dt>{n}</dt><dd>{l}</dd></div>' for n, l in STATS[lang]) + '</dl>'


def story(lang, eyebrow, title, text, img=None, link=None, items=None, icon="", tone="sky", sid=None, reverse=False):
    if img:
        media = f'<div class="story-media"><img src="../images/{img}.jpg" alt="{escape(title)}" loading="lazy"></div>'
    else:
        media = f'<div class="story-media panel panel-{tone}" aria-hidden="true"><span>{icon}</span></div>'
    lst = ('<ul class="story-list">' + "".join(f"<li>{i}</li>" for i in items) + '</ul>') if items else ""
    btn = f'<a class="text-link" href="{link[0]}">{link[1][lang]} →</a>' if link else ""
    idattr = f' id="{sid}"' if sid else ""
    rev = " reverse" if reverse else ""
    return f"""<section class="story{rev}"{idattr}>
  {media}
  <div class="story-text">
    <p class="eyebrow">{eyebrow}</p>
    <h2>{title}</h2>
    <p>{text}</p>
    {lst}{btn}
  </div>
</section>"""


def build_index(lang):
    stories = "".join(
        story(lang, st["eyebrow"][lang], st["title"][lang], st["text"][lang], img=st["img"], link=st["link"], reverse=i % 2 == 1)
        for i, st in enumerate(HOME["stories"]))
    tiles = "".join(f'<a class="theme-tile" href="trips.html#{t["id"]}"><span class="ti">{t["icon"]}</span>'
                    f'<span class="eyebrow">{t["eyebrow"][lang]}</span><strong>{t["title"][lang]}</strong></a>'
                    for t in THEMES)
    body = f"""<section class="hero" style="background-image:url('../images/hero.jpg')">
  <div class="hero-inner">
    <p class="eyebrow light">{HOME["hero_eyebrow"][lang]}</p>
    <h1>Mirador Cuenca</h1>
    <p>{HOME["hero_text"][lang]}</p>
    <a class="btn" href="weekend.html">✨ {EXP["title"][lang]}</a>
    <a class="btn btn-ghost" href="book.html">{T["nav_cta"][lang]}</a>
  </div>
</section>
{exp_band(lang)}
<div class="stats-band">{stats_row(lang)}</div>
<div class="stories">{stories}</div>
<section class="wrap themes-teaser">
  <p class="eyebrow center">{HOME["themes_eyebrow"][lang]}</p>
  <h2 class="center">{HOME["themes_title"][lang]}</h2>
  <div class="theme-tiles">{tiles}</div>
</section>
<section class="price-band">
  <p><strong>${PRICE_PER_NIGHT}</strong> {T["per_night"][lang]} · {T["price_notes"][lang][0]}</p>
  <a class="btn" href="book.html">{T["book_cta"][lang]}</a>
</section>
{story(lang, WEEKEND["eyebrow"][lang], WEEKEND["teaser_title"][lang], WEEKEND["teaser"][lang], img="terras", link=("weekend.html", WEEKEND["teaser_link"]))}
{reviews_section(lang)}"""
    return page_shell(lang, "index", "Mirador Cuenca", body, HOME["hero_text"][lang])


def gallery_html(lang, items):
    return "".join(f'<figure><a href="../images/{n}.jpg" data-caption="{escape(c[lang])}"><img src="../images/{n}-klein.jpg" alt="{escape(c[lang])}" loading="lazy"></a><figcaption>{c[lang]}</figcaption></figure>'
                   for n, c in items)


def build_house(lang):
    feats = "".join(f"<li>{f}</li>" for f in T["house_features"][lang])
    gal = "".join(f'<figure><a href="../images/{n}.jpg" data-caption="{escape(c[lang])}"><img src="../images/{n}-klein.jpg" alt="{escape(c[lang])}" loading="lazy"></a><figcaption>{c[lang]}</figcaption></figure>'
                  for n, c in GALLERY)
    stories = "".join(story(lang, st["eyebrow"][lang], st["title"][lang], st["text"][lang], img=st["img"], link=st.get("link"), reverse=i % 2 == 1)
                      for i, st in enumerate(HOUSE_STORIES))
    beds = gallery_html(lang, BEDROOMS)
    body = f"""<section class="page-head" style="background-image:url('../images/huis-zijkant.jpg')"><div><p class="eyebrow light">Mirador Cuenca</p><h1>{T["house_title"][lang]}</h1></div></section>
<div class="stats-band">{stats_row(lang)}</div>
<section class="wrap narrow"><p class="lead">{T["house_intro"][lang]}</p></section>
<div class="stories">{stories}</div>
<section class="wrap">
  <div class="features wide"><p class="eyebrow">{T["house_features_title"][lang]}</p><ul>{feats}</ul></div>
</section>
<section class="wrap tight">
  <p class="eyebrow">{T["gallery_title"][lang]}</p>
  <div class="gallery">{gal}</div>
</section>
<section class="wrap tight" id="slaapkamers">
  <p class="eyebrow">{T["house_title"][lang]}</p>
  <h2>{BEDROOMS_TITLE[lang]}</h2>
  <p>{BEDROOMS_INTRO[lang]}</p>
  <div class="gallery beds">{beds}</div>
</section>"""
    return page_shell(lang, "house", T["house_title"][lang], body, T["house_intro"][lang][:155])


CAJAS_GALLERY = [
    ("cajas-meer", {"nl": "Een van de honderden meren in Nationaal Park Cajas", "en": "One of the hundreds of lakes in Cajas National Park", "es": "Una de las cientos de lagunas del Parque Nacional Cajas"}),
    ("cajas-forel", {"nl": "Een forel gevangen in een meer in Cajas", "en": "A trout caught in one of the Cajas lakes", "es": "Una trucha pescada en una laguna del Cajas"}),
    ("cajas-vallei", {"nl": "Groene vallei onderweg naar Cajas", "en": "A green valley on the road to Cajas", "es": "Un valle verde camino al Cajas"}),
    ("cajas-restaurant", {"nl": "Lunchen met uitzicht, onderweg naar Cajas", "en": "Lunch with a view on the way to Cajas", "es": "Almuerzo con vista camino al Cajas"}),
    ("cajas-vissen", {"nl": "Forelvissen met het hele gezin", "en": "Trout fishing with the whole family", "es": "Pesca de truchas con toda la familia"}),
]
CAJAS_GALLERY_EYEBROW = {"nl": "Nationaal Park Cajas", "en": "Cajas National Park", "es": "Parque Nacional Cajas"}
CAJAS_GALLERY_TITLE = {"nl": "Foto's uit Cajas", "en": "Photos from Cajas", "es": "Fotos del Cajas"}


def build_trips(lang):
    by_title = {t["title"]["en"]: t for t in TRIPS}
    other = [by_title[x] for x in OTHER_TRIPS]
    cajas_gal = "".join(f'<figure><a href="../images/{n}.jpg" data-caption="{escape(c[lang])}"><img src="../images/{n}-klein.jpg" alt="{escape(c[lang])}" loading="lazy"></a><figcaption>{c[lang]}</figcaption></figure>'
                        for n, c in CAJAS_GALLERY)
    stories = "".join(
        story(lang, t["eyebrow"][lang], t["title"][lang], t["text"][lang], img=t["img"], link=t.get("link"),
              items=t["items"][lang], icon=t["icon"], tone=t.get("tone", "sky"), sid=t["id"], reverse=i % 2 == 1)
        for i, t in enumerate(THEMES))
    body = f"""<section class="page-head" style="background-image:url('../images/uitzicht.jpg')"><div><p class="eyebrow light">Cuenca · Azuay · Ecuador</p><h1>{TRIPS_PAGE["title"][lang]}</h1></div></section>
<section class="wrap narrow"><p class="lead">{TRIPS_PAGE["intro"][lang]}</p></section>
<div class="stories">{stories}</div>
<section class="wrap tight" id="cajas">
  <p class="eyebrow">{CAJAS_GALLERY_EYEBROW[lang]}</p>
  <h2>{CAJAS_GALLERY_TITLE[lang]}</h2>
  <div class="gallery">{cajas_gal}</div>
</section>
<section class="wrap" id="alle">
  <p class="eyebrow">{TRIPS_PAGE["all_eyebrow"][lang]}</p>
  <h2>{TRIPS_PAGE["all_title"][lang]}</h2>
  <p>{T["trips_intro"][lang]}</p>
  <div class="trips">{trip_cards(lang, other)}</div>
</section>"""
    return page_shell(lang, "trips", TRIPS_PAGE["title"][lang], body, TRIPS_PAGE["intro"][lang][:155])


def build_contact(lang):
    email = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else T["email_soon"][lang]
    wa = (f'<dt>WhatsApp</dt><dd><a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">+{WHATSAPP}</a></dd>'
          if WHATSAPP else "")
    body = f'''<section class="page-head" style="background-image:url('../images/uitzicht-dak.jpg')"><h1>{T["contact_title"][lang]}</h1></section>
<section class="wrap contact">
  <p class="lead">{T["contact_intro"][lang]}</p>
  <dl>
    <dt>{T["email_label"][lang]}</dt><dd>{email}</dd>
    {wa}
    <dt>{T["location_label"][lang]}</dt><dd>{T["location"][lang]}</dd>
  </dl>
  {contact_form(lang)}
</section>'''
    return page_shell(lang, "contact", T["contact_title"][lang], body, T["contact_intro"][lang])


def build_book(lang):
    body = f'''<section class="page-head" style="background-image:url('../images/huis-tuin.jpg')"><h1>{T["book_title"][lang]}</h1></section>
<section class="wrap form-wrap exp-wrap">{exp_form(lang, "book")}</section>
<section class="wrap tight">
  <h2>{T["rules_title"][lang]}</h2>
  <div class="trips">{info_cards(T["rules"][lang])}</div>
</section>'''
    return page_shell(lang, "book", T["book_title"][lang], body, f"${PRICE_PER_NIGHT} {T['per_night'][lang]} · {T['price_notes'][lang][0]}")


FOOD_INTRO = {
    "nl": "De keuken van de Andes is stevig, eerlijk en vol mais, aardappels en verse kazen. Op de markten van Cuenca eet je voor een paar dollar als een local. Dit moet je zeker proberen:",
    "en": "Andean cooking is hearty and honest, full of corn, potatoes and fresh cheese. At Cuenca's markets you can eat like a local for a few dollars. Make sure to try these:",
    "es": "La cocina andina es abundante y sencilla, llena de maíz, papas y quesos frescos. En los mercados de Cuenca se come como un local por pocos dólares. No deje de probar:",
}
FOOD = [
    {"icon": "🌽", "time": {"nl": "Typisch Cuenca", "en": "Typical of Cuenca", "es": "Típico de Cuenca"},
     "title": {"nl": "Mote pillo", "en": "Mote pillo", "es": "Mote pillo"},
     "text": {"nl": "Grote witte maiskorrels (mote), gebakken met ei, ui en kruiden. Hét ontbijt van Cuenca, vaak met een kop koffie.",
              "en": "Large white hominy kernels (mote) fried with egg, onion and herbs. Cuenca's signature breakfast, often with a cup of coffee.",
              "es": "Mote salteado con huevo, cebolla y hierbas. El desayuno cuencano por excelencia, acompañado de un café."}},
    {"icon": "🐖", "time": {"nl": "Op de markt", "en": "At the market", "es": "En el mercado"},
     "title": {"nl": "Hornado", "en": "Hornado", "es": "Hornado"},
     "text": {"nl": "Een heel varken, urenlang in de oven geroosterd, met knapperige huid. Geserveerd met mote, aardappelkoekjes en salade. Probeer het op een van de markten in het centrum.",
              "en": "A whole pig slow-roasted for hours until the skin is crispy. Served with mote, potato patties and salad. Try it at one of the markets in the centre.",
              "es": "Cerdo entero asado al horno durante horas, con la piel crujiente. Se sirve con mote, llapingachos y ensalada. Pruébelo en uno de los mercados del centro."}},
    {"icon": "🥔", "time": {"nl": "Bijgerecht", "en": "Side dish", "es": "Acompañante"},
     "title": {"nl": "Llapingachos", "en": "Llapingachos", "es": "Llapingachos"},
     "text": {"nl": "Gebakken aardappelkoekjes met een vulling van gesmolten kaas, vaak met pindasaus, een gebakken ei en worstje.",
              "en": "Fried potato patties filled with melted cheese, often served with peanut sauce, a fried egg and sausage.",
              "es": "Tortillas de papa rellenas de queso, a menudo con salsa de maní, huevo frito y chorizo."}},
    {"icon": "🍲", "time": {"nl": "Soep", "en": "Soup", "es": "Sopa"},
     "title": {"nl": "Locro de papa", "en": "Locro de papa", "es": "Locro de papa"},
     "text": {"nl": "Romige aardappelsoep met kaas, gegarneerd met plakjes avocado. Precies goed op een frisse avond in de bergen.",
              "en": "Creamy potato soup with cheese, topped with slices of avocado. Just right on a cool mountain evening.",
              "es": "Sopa cremosa de papa con queso, servida con aguacate. Ideal para una noche fresca en la sierra."}},
    {"icon": "🫔", "time": {"nl": "Bij de koffie", "en": "With coffee", "es": "Con el café"},
     "title": {"nl": "Humitas en tamales", "en": "Humitas and tamales", "es": "Humitas y tamales"},
     "text": {"nl": "Pakketjes van gemalen mais, gestoomd in maisbladeren. Humitas zijn zacht en een tikje zoet; tamales zijn hartiger, met vlees of kip.",
              "en": "Parcels of ground corn steamed in corn husks. Humitas are soft and slightly sweet; tamales are more savoury, with meat or chicken.",
              "es": "Masa de maíz cocida al vapor en hojas de choclo. Las humitas son suaves y algo dulces; los tamales, más salados, con carne o pollo."}},
    {"icon": "🥟", "time": {"nl": "Snack", "en": "Snack", "es": "Bocadillo"},
     "title": {"nl": "Empanadas de viento", "en": "Empanadas de viento", "es": "Empanadas de viento"},
     "text": {"nl": "Grote, luchtige gefrituurde empanadas met kaas, bestrooid met suiker. Zoet en zout tegelijk, en heerlijk met warme chocolademelk.",
              "en": "Large, puffy fried empanadas filled with cheese and sprinkled with sugar. Sweet and salty at once, and great with hot chocolate.",
              "es": "Empanadas grandes y esponjosas, fritas, rellenas de queso y espolvoreadas con azúcar. Dulces y saladas a la vez."}},
    {"icon": "🦐", "img": "ceviche", "time": {"nl": "Van de kust", "en": "From the coast", "es": "De la costa"},
     "title": {"nl": "Ceviche", "en": "Ceviche", "es": "Ceviche"},
     "text": {"nl": "De Ecuadoraanse versie is anders dan de Peruaanse: garnalen in een frisse saus van limoen en tomaat, gegeten met popcorn of bakbanaanchips.",
              "en": "The Ecuadorian version differs from Peru's: shrimp in a fresh lime and tomato sauce, eaten with popcorn or plantain chips.",
              "es": "El ceviche ecuatoriano: camarones en una salsa fresca de limón y tomate, servido con canguil o chifles."}},
    {"icon": "🐹", "img": "cuy", "time": {"nl": "Voor de durfal", "en": "For the adventurous", "es": "Para los valientes"},
     "title": {"nl": "Cuy", "en": "Cuy", "es": "Cuy asado"},
     "text": {"nl": "Geroosterde cavia: een eeuwenoude feestdelicatesse in de Andes. Niet voor iedereen, maar wel echt Ecuadoraans.",
              "en": "Roasted guinea pig: a centuries-old festive delicacy in the Andes. Not for everyone, but truly Ecuadorian.",
              "es": "Un plato festivo andino con siglos de tradición. No es para todos, pero es auténticamente ecuatoriano."}},
    {"icon": "🍹", "time": {"nl": "Drinken", "en": "Drinks", "es": "Bebidas"},
     "title": {"nl": "Verse sappen en canelazo", "en": "Fresh juices and canelazo", "es": "Jugos naturales y canelazo"},
     "text": {"nl": "Proef sappen van onbekende vruchten als naranjilla, tomate de árbol en maracuyá. 's Avonds warm je op met canelazo: warme kaneeldrank, vaak met een scheutje suikerrietsterkedrank.",
              "en": "Try juices from unfamiliar fruits such as naranjilla, tree tomato and passion fruit. In the evening, warm up with canelazo: a hot cinnamon drink, often with a splash of sugarcane spirit.",
              "es": "Pruebe jugos de naranjilla, tomate de árbol o maracuyá. Por la noche, un canelazo caliente de canela, a menudo con un toque de aguardiente."}},
    {"icon": "🍫", "time": {"nl": "Om mee te nemen", "en": "To take home", "es": "Para llevar"},
     "title": {"nl": "Ecuadoraanse chocolade", "en": "Ecuadorian chocolate", "es": "Chocolate ecuatoriano"},
     "text": {"nl": "Ecuador is beroemd om zijn fijne cacao. Repen van lokale merken zijn een perfect cadeautje voor thuis.",
              "en": "Ecuador is famous for its fine cacao. Bars from local brands make a perfect gift to take home.",
              "es": "Ecuador es famoso por su cacao fino de aroma. Una barra de chocolate local es el regalo perfecto."}},
]

# Ligging: globaal gebied (bewust niet het exacte huis) + punten op de kaart
HOUSE_AREA = (-2.8556, -78.8808)   # iets verschoven t.o.v. het echte huis
MAP_POINTS = [
    # (lat, lng, soort, {taal: naam})
    (-2.8895, -78.9844, "air", {"nl": "Vliegveld Mariscal Lamar", "en": "Mariscal Lamar Airport", "es": "Aeropuerto Mariscal Lamar"}),
    (-2.8975, -79.0045, "trip", {"nl": "Historisch centrum Cuenca", "en": "Historic centre of Cuenca", "es": "Centro histórico de Cuenca"}),
    (-2.9236, -79.0050, "trip", {"nl": "Mirador de Turi", "en": "Mirador de Turi", "es": "Mirador de Turi"}),
    (-2.9200, -79.0640, "trip", {"nl": "Warmwaterbronnen van Baños", "en": "Baños hot springs", "es": "Aguas termales de Baños"}),
    (-2.7790, -79.2240, "trip", {"nl": "Nationaal Park Cajas", "en": "Cajas National Park", "es": "Parque Nacional Cajas"}),
    (-2.8920, -78.7780, "trip", {"nl": "Gualaceo", "en": "Gualaceo", "es": "Gualaceo"}),
    (-2.9200, -78.7740, "trip", {"nl": "Chordeleg", "en": "Chordeleg", "es": "Chordeleg"}),
    (-3.1550, -79.1400, "trip", {"nl": "Waterval van Girón", "en": "Girón waterfall", "es": "Cascada de Girón"}),
    (-2.7780, -78.7590, "trip", {"nl": "Paute", "en": "Paute", "es": "Paute"}),
    (-2.5430, -78.8750, "trip", {"nl": "Ingapirca", "en": "Ingapirca", "es": "Ingapirca"}),
]

LOC = {
    "title": {"nl": "Ligging & praktische info", "en": "Location & practical info", "es": "Ubicación e información práctica"},
    "intro": {
        "nl": "Het huis ligt op een heuvel op ongeveer 15 kilometer ten oosten van het centrum van Cuenca: rustig en met uitzicht, maar met de auto of taxi in ongeveer een half uur in de stad. Het exacte adres sturen we je na je boeking.",
        "en": "The house sits on a hillside about 15 kilometres east of the centre of Cuenca: quiet and with a view, yet about half an hour from town by car or taxi. We'll send you the exact address after you book.",
        "es": "La casa está en una colina a unos 15 kilómetros al este del centro de Cuenca: tranquila y con vista, pero a una media hora de la ciudad en auto o taxi. Le enviaremos la dirección exacta después de su reserva.",
    },
    "map_house": {"nl": "Hier ligt het huis (globaal)", "en": "The house is here (approx.)", "es": "Aquí está la casa (aprox.)"},
    "legend": {"nl": "Oranje gebied: het huis · Blauw: vliegveld · Groen: uitstapjes", "en": "Orange area: the house · Blue: airport · Green: trips", "es": "Zona naranja: la casa · Azul: aeropuerto · Verde: excursiones"},
    "getting_title": {"nl": "Zo kom je er", "en": "Getting here", "es": "Cómo llegar"},
    "getting": {
        "nl": [
            ("🚐", "Wij halen je op", "Het vliegveld van Cuenca ligt aan de oostkant van de stad, aan onze kant, op ongeveer 20 tot 30 minuten rijden van het huis. We halen je graag op van het vliegveld: geef je vluchtgegevens door bij je boeking, dan staan we klaar als je landt."),
            ("🚗", "Een auto huren?", "Voor de uitstapjes in de omgeving is een huurauto handig. Die kun je ophalen op het vliegveld van Cuenca. Voor de stad zelf zijn taxi's goedkoop en makkelijk."),
        ],
        "en": [
            ("🚐", "We'll pick you up", "Cuenca's airport is on the east side of the city, our side, about a 20 to 30 minute drive from the house. We're happy to pick you up at the airport: share your flight details when you book and we'll be there when you land."),
            ("🚗", "Renting a car?", "A rental car is handy for trips in the area; you can pick one up at Cuenca airport. In the city itself, taxis are cheap and easy."),
        ],
        "es": [
            ("🚐", "Lo recogemos", "El aeropuerto de Cuenca está en el lado este de la ciudad, nuestro lado, a unos 20 a 30 minutos en auto de la casa. Con gusto lo recogemos en el aeropuerto: indíquenos los datos de su vuelo al reservar y lo estaremos esperando."),
            ("🚗", "¿Alquilar un auto?", "Para las excursiones conviene un auto de alquiler, que puede recoger en el aeropuerto de Cuenca. En la ciudad, los taxis son baratos y prácticos."),
        ],
    },
    "faq_title": {"nl": "Veelgestelde vragen", "en": "Frequently asked questions", "es": "Preguntas frecuentes"},
    "faq": {
        "nl": [
            ("Is het er veilig?", "Ja. Het huis ligt in een rustige, veilige omgeving."),
            ("Heb ik een auto nodig?", "Niet per se. We kunnen een taxi voor je bellen naar de stad, en je kunt een taxi terug nemen. Voor uitstapjes verder weg is een huurauto of chauffeur handig."),
            ("Waar doe ik boodschappen?", "Onderaan de heuvel zit een supermarkt. Grotere supermarkten vind je in Chaullabamba."),
            ("Is er wifi?", "Ja, snelle wifi via glasvezel. Prima om te werken of films te streamen."),
            ("Zijn handdoeken en beddengoed aanwezig?", "Ja, handdoeken en beddengoed zijn inbegrepen, en er is warm water."),
            ("Mogen huisdieren mee of mag ik roken?", "Nee, huisdieren zijn helaas niet toegestaan en er wordt niet gerookt in het huis."),
        ],
        "en": [
            ("Is it safe?", "Yes. The house is in a quiet, safe area."),
            ("Do I need a car?", "Not necessarily. We can call you a taxi into town, and you can take a taxi back. For trips further afield, a rental car or driver is handy."),
            ("Where can I buy groceries?", "There's a supermarket at the bottom of the hill. Bigger supermarkets are in Chaullabamba."),
            ("Is there Wi-Fi?", "Yes, fast fibre-optic Wi-Fi. Great for working remotely or streaming."),
            ("Are towels and bed linen provided?", "Yes, towels and bed linen are included, and there's hot water."),
            ("Can I bring pets or smoke?", "Sorry, no pets, and no smoking in the house."),
        ],
        "es": [
            ("¿Es seguro?", "Sí. La casa está en una zona tranquila y segura."),
            ("¿Necesito un auto?", "No necesariamente. Podemos llamarle un taxi para ir a la ciudad y puede volver en taxi. Para excursiones más lejanas conviene un auto de alquiler o un chofer."),
            ("¿Dónde hago las compras?", "Hay un supermercado al pie de la colina. Los supermercados más grandes están en Chaullabamba."),
            ("¿Hay Wi-Fi?", "Sí, Wi-Fi rápido por fibra óptica. Ideal para trabajar o ver películas."),
            ("¿Hay toallas y ropa de cama?", "Sí, las toallas y la ropa de cama están incluidas, y hay agua caliente."),
            ("¿Se permiten mascotas o fumar?", "Lo sentimos, no se permiten mascotas ni fumar dentro de la casa."),
        ],
    },
    "practical_title": {"nl": "Goed om te weten", "en": "Good to know", "es": "Bueno saber"},
    "practical": {
        "nl": [
            ("🌤️", "Klimaat", "Cuenca heeft het hele jaar door een lenteklimaat: overdag vaak rond de 20 °C, 's nachts koel, rond de 10 °C. Een buitje kan altijd. Neem laagjes mee en een warme trui voor de avond."),
            ("⛰️", "Hoogte", "Je zit hier op ongeveer 2.500 meter. Doe het de eerste dag rustig aan en drink genoeg water. In Nationaal Park Cajas kom je nog hoger, tot boven de 4.000 meter."),
            ("😎", "Zon", "Dicht bij de evenaar en op deze hoogte is de zon fel, ook als het bewolkt is. Zonnebrand en een hoed of pet zijn echt nodig."),
            ("💵", "Geld", "Ecuador gebruikt de Amerikaanse dollar. Neem kleine biljetten mee: briefjes van 50 en 100 dollar worden vaak geweigerd. Op markten en in taxi's betaal je contant."),
            ("🔌", "Stroom", "110 volt met Amerikaanse stekkers (plat, type A/B). Neem een reisadapter mee en controleer of je apparaten 110 V aankunnen."),
            ("🗣️", "Taal", "Er wordt Spaans gesproken. In toeristische plekken redt men zich met Engels, daarbuiten helpen een paar woorden Spaans enorm."),
            ("🕐", "Tijdverschil", "Ecuador ligt in tijdzone UTC−5, zonder zomertijd. Nederland ligt 6 uur voor, in de Nederlandse zomer 7 uur."),
            ("🚨", "Noodnummer", "Voor politie, ambulance en brandweer bel je 911."),
            ("🛂", "Inreizen", "Controleer voor vertrek de actuele inreisregels voor jouw nationaliteit, bijvoorbeeld bij het ministerie van Buitenlandse Zaken."),
        ],
        "en": [
            ("🌤️", "Climate", "Cuenca has spring-like weather all year round: often around 20 °C during the day and cool nights around 10 °C. A shower is always possible. Bring layers and a warm sweater for the evening."),
            ("⛰️", "Altitude", "You're at about 2,500 metres here. Take it easy on the first day and drink plenty of water. In Cajas National Park you'll go even higher, above 4,000 metres."),
            ("😎", "Sun", "Close to the equator and at this altitude the sun is strong, even when it's cloudy. Sunscreen and a hat are a must."),
            ("💵", "Money", "Ecuador uses the US dollar. Bring small notes: 50 and 100 dollar bills are often refused. At markets and in taxis you pay in cash."),
            ("🔌", "Power", "110 volts with American plugs (flat pins, type A/B). Bring a travel adapter and check that your devices handle 110 V."),
            ("🗣️", "Language", "Spanish is spoken. English works in tourist spots; elsewhere a few words of Spanish go a long way."),
            ("🕐", "Time zone", "Ecuador is on UTC−5, with no daylight saving time."),
            ("🚨", "Emergencies", "For police, ambulance and fire brigade, call 911."),
            ("🛂", "Entry", "Before you travel, check the current entry requirements for your nationality."),
        ],
        "es": [
            ("🌤️", "Clima", "Cuenca tiene un clima primaveral todo el año: de día suele rondar los 20 °C y las noches son frescas, alrededor de 10 °C. Siempre puede llover. Traiga ropa en capas y un abrigo para la noche."),
            ("⛰️", "Altura", "Aquí está a unos 2.500 metros. Tómelo con calma el primer día y beba suficiente agua. En el Parque Nacional Cajas se sube aún más, a más de 4.000 metros."),
            ("😎", "Sol", "Cerca de la línea ecuatorial y a esta altura el sol es fuerte, incluso con nubes. Protector solar y sombrero son imprescindibles."),
            ("💵", "Dinero", "Ecuador usa el dólar estadounidense. Traiga billetes pequeños: los de 50 y 100 dólares a menudo no se aceptan. En mercados y taxis se paga en efectivo."),
            ("🔌", "Electricidad", "110 voltios con enchufes americanos (tipo A/B)."),
            ("🗣️", "Idioma", "Se habla español; en lugares turísticos también algo de inglés."),
            ("🕐", "Hora", "Ecuador está en la zona horaria UTC−5, sin horario de verano."),
            ("🚨", "Emergencias", "Para policía, ambulancia y bomberos, llame al 911."),
            ("🛂", "Ingreso al país", "Antes de viajar, consulte los requisitos de ingreso vigentes para su nacionalidad."),
        ],
    },
}


def info_cards(items):
    return "".join(f'''<article class="trip">
  <div class="trip-icon" aria-hidden="true">{i}</div>
  <div><h3>{h}</h3><p>{p}</p></div>
</article>''' for i, h, p in items)


def build_location(lang):
    import json
    pts = [{"lat": a, "lng": b, "kind": k, "name": n[lang]} for a, b, k, n in MAP_POINTS]
    data = escape(json.dumps({"house": HOUSE_AREA, "houseLabel": LOC["map_house"][lang], "points": pts}, ensure_ascii=False))
    body = f'''<link rel="stylesheet" href="../assets/leaflet/leaflet.css">
<section class="page-head" style="background-image:url('../images/uitzicht-dak.jpg')"><h1>{LOC["title"][lang]}</h1></section>
<section class="wrap">
  <p class="lead">{LOC["intro"][lang]}</p>
  <div id="map" class="map" data-map="{data}"></div>
  <p class="map-legend">{LOC["legend"][lang]}</p>
</section>
<section class="wrap tight">
  <h2>{LOC["getting_title"][lang]}</h2>
  <div class="trips">{info_cards(LOC["getting"][lang])}</div>
</section>
<section class="wrap tight">
  <h2>{LOC["practical_title"][lang]}</h2>
  <div class="trips">{info_cards(LOC["practical"][lang])}</div>
</section>
<section class="wrap tight faq" id="faq">
  <h2>{LOC["faq_title"][lang]}</h2>
  {"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in LOC["faq"][lang])}
</section>
<script src="../assets/leaflet/leaflet.js"></script>'''
    return page_shell(lang, "location", LOC["title"][lang], body, LOC["intro"][lang][:155])


PRIVACY = {
    "title": {"nl": "Privacyverklaring", "en": "Privacy statement", "es": "Política de privacidad"},
    "updated": {"nl": "Laatst bijgewerkt: 9 december 2026", "en": "Last updated: 9 December 2026", "es": "Última actualización: 9 de diciembre de 2026"},
    "sections": {
        "nl": [
            ("Wie zijn wij?", f"Mirador Cuenca is een vakantiehuis in de omgeving van Cuenca, Ecuador, dat wij privé verhuren. Wij zijn verantwoordelijk voor de verwerking van je persoonsgegevens via deze website. Je bereikt ons via <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
            ("Welke gegevens verzamelen we?", "Alleen de gegevens die je zelf invult in het contact- of reserveringsformulier: je naam, e-mailadres, gewenste aankomst- en vertrekdatum, het aantal gasten, je bericht en, bij een weekendaanvraag, de opties die je kiest. Stuur je ons een e-mail of WhatsApp-bericht, dan ontvangen we ook de gegevens die je daarin deelt."),
            ("Waarvoor gebruiken we ze?", "Uitsluitend om je vraag te beantwoorden en, als je wilt boeken, om je reservering af te handelen. De grondslag is je verzoek om contact of de uitvoering van een (toekomstige) overeenkomst. We gebruiken je gegevens niet voor reclame en verkopen ze nooit aan anderen."),
            ("Wie verwerken de gegevens nog meer?", "Het formulier wordt verwerkt door Netlify Forms (van Netlify, Inc.), die het bericht doorstuurt naar ons e-mailadres. De website zelf draait op Netlify van Netlify, Inc.; Netlify kan voor beveiliging en de werking van de site technische gegevens zoals je IP-adres vastleggen. Beide partijen zijn gevestigd in de Verenigde Staten. Gebruik je de WhatsApp-knop, dan geldt daarnaast het privacybeleid van WhatsApp."),
            ("Cookies en statistieken", "Deze website gebruikt geen cookies, geen advertenties en geen bezoekersstatistieken. Ook de lettertypes worden vanaf deze website zelf geladen, niet via Google. Alleen de kaart op de pagina Ligging laadt kaartbeelden van OpenStreetMap; daarbij ziet OpenStreetMap je IP-adres."),
            ("Hoe lang bewaren we je gegevens?", "Niet langer dan nodig: berichten zonder boeking verwijderen we binnen een jaar, gegevens van een boeking bewaren we zolang dat voor de afhandeling of wettelijk nodig is."),
            ("Jouw rechten", "Je hebt het recht om je gegevens in te zien, te laten corrigeren of verwijderen, en om bezwaar te maken tegen het gebruik ervan. Stuur daarvoor een e-mail naar het adres hierboven. Ben je niet tevreden over hoe we met je gegevens omgaan, dan kun je een klacht indienen bij de toezichthouder in je land, in Nederland de Autoriteit Persoonsgegevens."),
            ("Welke wetten gelden?", "Wij houden ons aan de Algemene Verordening Gegevensbescherming (AVG) van de Europese Unie en aan de Ecuadoraanse wet op de bescherming van persoonsgegevens (Ley Orgánica de Protección de Datos Personales)."),
        ],
        "en": [
            ("Who are we?", f"Mirador Cuenca is a holiday home in the Cuenca area, Ecuador, which we rent out privately. We are responsible for the processing of your personal data through this website. You can reach us at <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
            ("What data do we collect?", "Only the data you enter yourself in the contact or booking form: your name, email address, preferred arrival and departure dates, number of guests, your message and, for a weekend request, the options you choose. If you send us an email or WhatsApp message, we also receive the data you share there."),
            ("What do we use it for?", "Only to answer your question and, if you want to book, to handle your reservation. The legal basis is your request for contact or the performance of a (future) agreement. We do not use your data for advertising and never sell it to anyone."),
            ("Who else processes the data?", "The form is processed by Netlify Forms (by Netlify, Inc.), which forwards the message to our email address. The website itself runs on Netlify by Netlify, Inc.; Netlify may log technical data such as your IP address for security and to keep the site running. Both are based in the United States. If you use the WhatsApp button, WhatsApp's privacy policy also applies."),
            ("Cookies and statistics", "This website uses no cookies, no advertising and no visitor statistics. The fonts are also loaded from this website itself, not from Google. Only the map on the Location page loads map tiles from OpenStreetMap, which can see your IP address."),
            ("How long do we keep your data?", "No longer than necessary: messages that do not lead to a booking are deleted within a year; booking data is kept as long as needed to handle the stay or as required by law."),
            ("Your rights", "You have the right to access, correct or delete your data, and to object to its use. To do so, send an email to the address above. If you are not satisfied with how we handle your data, you can file a complaint with the data protection authority in your country."),
            ("Which laws apply?", "We comply with the European Union's General Data Protection Regulation (GDPR) and Ecuador's personal data protection law (Ley Orgánica de Protección de Datos Personales)."),
        ],
        "es": [
            ("¿Quiénes somos?", f"Mirador Cuenca es una casa vacacional en los alrededores de Cuenca, Ecuador, que alquilamos de forma privada. Somos responsables del tratamiento de sus datos personales a través de este sitio web. Puede contactarnos en <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
            ("¿Qué datos recopilamos?", "Solo los datos que usted ingresa en el formulario de contacto o de reserva: su nombre, correo electrónico, fechas de llegada y salida, número de huéspedes, su mensaje y, en una solicitud de fin de semana, las opciones que elija. Si nos escribe por correo o WhatsApp, también recibimos los datos que comparta allí."),
            ("¿Para qué los usamos?", "Únicamente para responder a su consulta y, si desea reservar, para gestionar su reserva. La base legal es su solicitud de contacto o la ejecución de un (futuro) contrato. No usamos sus datos para publicidad y nunca los vendemos a terceros."),
            ("¿Quién más trata los datos?", "El formulario es procesado por Netlify Forms (de Netlify, Inc.), que reenvía el mensaje a nuestro correo. El sitio web funciona en Netlify de Netlify, Inc.; Netlify puede registrar datos técnicos como su dirección IP por motivos de seguridad y para el funcionamiento del sitio. Ambos están establecidos en Estados Unidos. Si usa el botón de WhatsApp, también se aplica la política de privacidad de WhatsApp."),
            ("Cookies y estadísticas", "Este sitio no utiliza cookies, publicidad ni estadísticas de visitantes. Las fuentes tipográficas también se cargan desde este mismo sitio, no desde Google. Solo el mapa de la página Ubicación carga imágenes de OpenStreetMap, que puede ver su dirección IP."),
            ("¿Cuánto tiempo guardamos sus datos?", "No más de lo necesario: los mensajes que no terminan en una reserva se eliminan en un plazo de un año; los datos de una reserva se conservan el tiempo necesario para gestionarla o según lo exija la ley."),
            ("Sus derechos", "Tiene derecho a acceder, rectificar o eliminar sus datos, y a oponerse a su uso. Para ello, escríbanos al correo indicado arriba. Si no está conforme con el tratamiento de sus datos, puede presentar un reclamo ante la autoridad de protección de datos de su país; en Ecuador, la Superintendencia de Protección de Datos Personales."),
            ("¿Qué leyes se aplican?", "Cumplimos con la Ley Orgánica de Protección de Datos Personales del Ecuador y con el Reglamento General de Protección de Datos (RGPD) de la Unión Europea."),
        ],
    },
    "footer_link": {"nl": "Privacyverklaring", "en": "Privacy", "es": "Privacidad"},
    "form_consent": {
        "nl": "Door te versturen ga je akkoord met onze <a href=\"privacy.html\">privacyverklaring</a>.",
        "en": "By sending, you agree to our <a href=\"privacy.html\">privacy statement</a>.",
        "es": "Al enviar, acepta nuestra <a href=\"privacy.html\">política de privacidad</a>.",
    },
}


def build_privacy(lang):
    secs = "".join(f"<h2>{h}</h2><p>{p}</p>" for h, p in PRIVACY["sections"][lang])
    body = f'''<section class="wrap privacy">
  <h1>{PRIVACY["title"][lang]}</h1>
  <p class="updated">{PRIVACY["updated"][lang]}</p>
  {secs}
</section>'''
    return page_shell(lang, "privacy", PRIVACY["title"][lang], body, PRIVACY["title"][lang] + " · Mirador Cuenca")


FOOD_STORY = {
    "eyebrow": {"nl": "Aan tafel", "en": "At the table", "es": "A la mesa"},
    "title": {"nl": "Samen delen, zoals in Ecuador", "en": "Sharing, the Ecuadorian way", "es": "Compartir, al estilo ecuatoriano"},
    "text": {"nl": "Zo eten wij het liefst: met z'n allen aan een lange tafel, met een grote schaal in het midden. Hier ceviche, patacones (gebakken groene bakbanaan), gebakken vis, rijst en zeevruchten, met een koud drankje erbij.",
             "en": "This is how we love to eat: everyone around a long table, with a big platter in the middle. Here: ceviche, patacones (fried green plantain), fried fish, rice and seafood, with a cold drink on the side.",
             "es": "Así nos gusta comer: todos alrededor de una mesa larga, con una gran bandeja al centro. Aquí: ceviche, patacones, pescado frito, arroz y mariscos, con una bebida fría."},
}


def build_food(lang):
    F = FOOD_STORY
    body = f'''<section class="page-head" style="background-image:url('../images/keuken.jpg')"><h1>{T["nav"][lang]["food"]}</h1></section>
<div class="stories">{story(lang, F["eyebrow"][lang], F["title"][lang], F["text"][lang], img="eten-samen")}</div>
<section class="wrap">
  <p class="lead">{FOOD_INTRO[lang]}</p>
  <div class="trips">{trip_cards(lang, FOOD)}</div>
</section>'''
    return page_shell(lang, "food", T["nav"][lang]["food"], body, FOOD_INTRO[lang][:155])


def build_thanks(lang):
    body = f'''<section class="wrap thanks">
  <h1>{T["thanks_title"][lang]}</h1>
  <p class="lead">{T["thanks_text"][lang]}</p>
  <div class="thanks-sum" hidden data-title="{T["thanks_sum"][lang]}" data-arrive="{T["f_arrive"][lang]}"
    data-depart="{T["f_depart"][lang]}" data-guests="{T["f_guests"][lang]}" data-est="{T["thanks_est"][lang]}"
    data-nights="{T["nights"][lang]}" data-lang="{lang}" data-exp="{escape(T["thanks_exp"][lang])}"></div>
  <a class="btn" href="index.html">{T["thanks_back"][lang]}</a>
</section>'''
    return page_shell(lang, "thanks", T["thanks_title"][lang], body, T["thanks_text"][lang])


# ---------- Stel je Cuenca-ervaring samen (weekendje weg) ----------
PICKUP_PRICE = 15          # per rit, voor de auto (niet per persoon)
BREAKFAST_PRICE = 25       # per verblijf voor 2 personen
BREAKFAST_EXTRA_PP = 10    # per extra persoon
ENGLISH_GUIDE_PP = 10      # per persoon per tour
COCKTAIL_PP = 45           # per persoon, minimaal 2

# (id, icoon, prijs p.p., soort, {titel}, {duur}, entree-niet-inbegrepen)
#   soort: "tour" = telt mee voor de Engelstalige gids, "addon" = aanvulling op een tour
EXPERIENCES = [
    ("centre", "⛪", 45, "tour", {"en": "Cuenca historic centre", "es": "Centro histórico de Cuenca", "nl": "Historisch centrum van Cuenca"},
     {"en": "3 hours", "es": "3 horas", "nl": "3 uur"}, False),
    ("turi", "🌄", 25, "tour", {"en": "Mirador de Turi", "es": "Mirador de Turi", "nl": "Mirador de Turi"},
     {"en": "2 hours", "es": "2 horas", "nl": "2 uur"}, False),
    ("combo", "🏙️", 60, "tour", {"en": "Historic centre + Turi combined", "es": "Centro histórico + Turi", "nl": "Historisch centrum + Turi samen"},
     {"en": "4–5 hours", "es": "4–5 horas", "nl": "4–5 uur"}, False),
    ("cajas", "🏞️", 65, "tour", {"en": "Cajas National Park", "es": "Parque Nacional Cajas", "nl": "Nationaal Park Cajas"},
     {"en": "Half day (~5 hours)", "es": "Medio día (~5 horas)", "nl": "Halve dag (~5 uur)"}, False),
    ("fishing", "🎣", 25, "addon", {"en": "+ Trout fishing in Cajas (gear included)", "es": "+ Pesca de truchas en el Cajas (equipo incluido)", "nl": "+ Forelvissen in Cajas (materiaal inbegrepen)"},
     {"en": "+ ~2 hours", "es": "+ ~2 horas", "nl": "+ ~2 uur"}, False),
    ("giron", "💧", 60, "tour", {"en": "Girón waterfall", "es": "Cascada de Girón", "nl": "Waterval van Girón"},
     {"en": "Half day (~5 hours)", "es": "Medio día (~5 horas)", "nl": "Halve dag (~5 uur)"}, False),
    ("banos", "♨️", 30, "tour", {"en": "Baños hot springs", "es": "Aguas termales de Baños", "nl": "Warmwaterbronnen van Baños"},
     {"en": "3 hours", "es": "3 horas", "nl": "3 uur"}, True),
    ("piedra", "🛁", 70, "tour", {"en": "Luxury spa day: Piedra de Agua (spa circuit included)", "es": "Spa de lujo: Piedra de Agua (circuito de spa incluido)", "nl": "Luxe spadag: Piedra de Agua (spacircuit inbegrepen)"},
     {"en": "3–4 hours", "es": "3–4 horas", "nl": "3–4 uur"}, False),
    ("gualaceo", "💍", 50, "tour", {"en": "Gualaceo & Chordeleg", "es": "Gualaceo y Chordeleg", "nl": "Gualaceo en Chordeleg"},
     {"en": "Half day (~5 hours)", "es": "Medio día (~5 horas)", "nl": "Halve dag (~5 uur)"}, False),
    ("paute", "🌸", 45, "tour", {"en": "Paute", "es": "Paute", "nl": "Paute"},
     {"en": "Half day (~4 hours)", "es": "Medio día (~4 horas)", "nl": "Halve dag (~4 uur)"}, False),
    ("ingapirca", "🏛️", 80, "tour", {"en": "Ingapirca Inca ruins", "es": "Ruinas incas de Ingapirca", "nl": "Inca-ruïnes van Ingapirca"},
     {"en": "Full day (~9 hours)", "es": "Día completo (~9 horas)", "nl": "Hele dag (~9 uur)"}, True),
]

EXP = {
    "nav": {"en": "Build your experience", "es": "Arme su experiencia", "nl": "Stel je ervaring samen"},
    "eyebrow": {"en": "Weekend getaway · Experiences", "es": "Escapada de fin de semana · Experiencias", "nl": "Weekendje weg · Ervaringen"},
    "title": {"en": "Build your Cuenca experience", "es": "Arme su experiencia en Cuenca", "nl": "Stel je Cuenca-ervaring samen"},
    "intro": {
        "en": "Make your stay more than a place to sleep. Choose your pick-up, have the fridge stocked before you arrive, add private guided tours that start at the house, and end the day with Andean cocktails on the terrace. Tick what you like: you'll see an estimated price straight away, and we'll confirm everything by email.",
        "es": "Haga de su estadía mucho más que un lugar para dormir. Elija su recogida, encuentre la refrigeradora llena al llegar, añada tours privados con guía que salen desde la casa y termine el día con cócteles andinos en la terraza. Marque lo que le guste: verá enseguida un precio estimado y le confirmaremos todo por correo.",
        "nl": "Maak van je verblijf meer dan een plek om te slapen. Kies je ophaalservice, vind een gevulde koelkast bij aankomst, voeg privétours met gids toe die bij het huis beginnen, en sluit de dag af met Andes-cocktails op het terras. Vink aan wat je leuk vindt: je ziet meteen een geschatte prijs, en we bevestigen alles per e-mail.",
    },
    "band": {
        "en": "Build your Cuenca experience: pick-up, a stocked fridge, private guided tours and an Andean cocktail evening.",
        "es": "Arme su experiencia en Cuenca: recogida, la refrigeradora llena, tours privados con guía y una noche de cócteles andinos.",
        "nl": "Stel je Cuenca-ervaring samen: ophalen, een gevulde koelkast, privétours met gids en een Andes-cocktailavond.",
    },
    "band_new": {"en": "New", "es": "Nuevo", "nl": "Nieuw"},
    "book_line": {
        "en": "Want to add private tours, a stocked fridge or an Andean cocktail evening?",
        "es": "¿Quiere añadir tours privados, la refrigeradora llena o una noche de cócteles andinos?",
        "nl": "Wil je privétours, een gevulde koelkast of een Andes-cocktailavond toevoegen?",
    },
    "teaser_title": {"en": "Escape the city for a weekend", "es": "Escápese de la ciudad un fin de semana", "nl": "Even weg uit de stad"},
    "teaser": {
        "en": "Living in Cuenca, or visiting? Build your own getaway: pick-up in town, a stocked fridge when you arrive, private tours from the house and cocktails on the terrace.",
        "es": "¿Vive en Cuenca o está de visita? Arme su propia escapada: recogida en la ciudad, la refrigeradora llena al llegar, tours privados desde la casa y cócteles en la terraza.",
        "nl": "Woon je in Cuenca, of ben je op bezoek? Stel je eigen uitje samen: ophalen in de stad, een gevulde koelkast bij aankomst, privétours vanaf het huis en cocktails op het terras.",
    },
    "s1": {"en": "Your dates", "es": "Sus fechas", "nl": "Je data"},
    "s2": {"en": "Pick-up", "es": "Recogida", "nl": "Ophalen"},
    "s3": {"en": "Stock the fridge", "es": "Llenar la refrigeradora", "nl": "Koelkast vullen"},
    "s4": {"en": "Private guided tours", "es": "Tours privados con guía", "nl": "Privétours met gids"},
    "s5": {"en": "Guide language", "es": "Idioma del guía", "nl": "Taal van de gids"},
    "s6": {"en": "Andean cocktail evening", "es": "Noche de cócteles andinos", "nl": "Andes-cocktailavond"},
    "s7": {"en": "Your details & extras", "es": "Sus datos y extras", "nl": "Je gegevens & extra's"},
    "cal_help": {
        "en": "Start here: click your arrival day in the calendar, then your departure day.",
        "es": "Empiece aquí: haga clic en el calendario en su día de llegada y luego en el de salida.",
        "nl": "Begin hier: klik in de kalender op je aankomstdag en daarna op je vertrekdag.",
    },
    "gate": {
        "en": "🔒 First choose your arrival and departure dates (step 1); then you can build your experience.",
        "es": "🔒 Primero elija sus fechas de llegada y salida (paso 1); después podrá armar su experiencia.",
        "nl": "🔒 Kies eerst je aankomst- en vertrekdatum (stap 1); daarna kun je je ervaring samenstellen.",
    },
    "pickup": {
        "en": ["No, I'll get there myself", f"Yes, in Cuenca city centre (${PICKUP_PRICE})", f"Yes, at Cuenca airport (${PICKUP_PRICE})"],
        "es": ["No, llego por mi cuenta", f"Sí, en el centro de Cuenca (${PICKUP_PRICE})", f"Sí, en el aeropuerto de Cuenca (${PICKUP_PRICE})"],
        "nl": ["Nee, ik kom zelf", f"Ja, in het centrum van Cuenca (${PICKUP_PRICE})", f"Ja, op het vliegveld van Cuenca (${PICKUP_PRICE})"],
    },
    "return": {"en": f"Take me back at the end too (${PICKUP_PRICE})", "es": f"Llévenme de regreso al final también (${PICKUP_PRICE})", "nl": f"Breng me na afloop ook terug (${PICKUP_PRICE})"},
    "pickup_note": {"en": "Price per trip for the whole group.", "es": "Precio por trayecto para todo el grupo.", "nl": "Prijs per rit voor de hele groep."},
    "fridge": {
        "en": ["No, thank you", f"Breakfast basics: bread, eggs, fruit, coffee, juice (${BREAKFAST_PRICE} for 2 people, +${BREAKFAST_EXTRA_PP} per extra person)", "Fully stocked: breakfast, lunch and dinner ingredients (price on request)"],
        "es": ["No, gracias", f"Desayuno básico: pan, huevos, fruta, café, jugo (${BREAKFAST_PRICE} para 2 personas, +${BREAKFAST_EXTRA_PP} por persona adicional)", "Completa: desayuno, almuerzo e ingredientes para la cena (precio a consultar)"],
        "nl": ["Nee, dank je", f"Ontbijtpakket: brood, eieren, fruit, koffie, sap (${BREAKFAST_PRICE} voor 2 personen, +${BREAKFAST_EXTRA_PP} per extra persoon)", "Volledig gevuld: ontbijt, lunch en ingrediënten voor het diner (prijs op aanvraag)"],
    },
    "diet": {"en": "Dietary wishes or allergies?", "es": "¿Preferencias alimentarias o alergias?", "nl": "Dieetwensen of allergieën?"},
    "tours_note": {
        "en": "Private tours for your group only, starting at the house, with private transport and a guide. Prices per person for 2 or more guests. Entrance fees and meals not included. Travelling alone? Price on request.",
        "es": "Tours privados solo para su grupo, con salida desde la casa, transporte privado y guía. Precios por persona a partir de 2 huéspedes. Entradas y comidas no incluidas. ¿Viaja solo? Precio a consultar.",
        "nl": "Privétours alleen voor jouw groep, vanaf het huis, met privévervoer en een gids. Prijzen per persoon vanaf 2 gasten. Entree en maaltijden niet inbegrepen. Reis je alleen? Prijs op aanvraag.",
    },
    "pp": {"en": "per person", "es": "por persona", "nl": "p.p."},
    "plus_entry": {"en": "+ entrance", "es": "+ entrada", "nl": "+ entree"},
    "guide": {
        "en": ["Spanish-speaking guide (included)", f"English-speaking guide (+${ENGLISH_GUIDE_PP} per person per tour)"],
        "es": ["Guía de habla hispana (incluido)", f"Guía de habla inglesa (+${ENGLISH_GUIDE_PP} por persona por tour)"],
        "nl": ["Spaanstalige gids (inbegrepen)", f"Engelstalige gids (+${ENGLISH_GUIDE_PP} p.p. per tour)"],
    },
    "cocktail": {
        "en": f"Yes, I'd love a cocktail evening at the house (${COCKTAIL_PP} per person, minimum 2)",
        "es": f"Sí, me encantaría una noche de cócteles en la casa (${COCKTAIL_PP} por persona, mínimo 2)",
        "nl": f"Ja, graag een cocktailavond in het huis (${COCKTAIL_PP} p.p., minimaal 2 personen)",
    },
    "cocktail_text": {
        "en": "A bartender from Cuenca comes to the house and mixes cocktails and drinks from Andean ingredients: naranjilla, uvilla, tree tomato, warm canelazo with local cane spirit, and more. About 2 to 3 hours on the terrace, with a few small snacks.",
        "es": "Un bartender de Cuenca viene a la casa y prepara cócteles y bebidas con ingredientes andinos: naranjilla, uvilla, tomate de árbol, canelazo caliente con aguardiente local y más. Unas 2 a 3 horas en la terraza, con algunos bocaditos.",
        "nl": "Een bartender uit Cuenca komt naar het huis en maakt cocktails en drankjes van ingrediënten uit de Andes: naranjilla, uvilla, boomtomaat, warme canelazo met lokale rietsuikerdrank en meer. Zo'n 2 tot 3 uur op het terras, met wat kleine hapjes.",
    },
    "extras": {
        "en": ["Early check-in or late check-out", "Something to celebrate (flowers, cake or a bottle of wine)"],
        "es": ["Entrada temprana o salida tardía", "Algo que celebrar (flores, pastel o una botella de vino)"],
        "nl": ["Vroeg inchecken of laat uitchecken", "Iets te vieren (bloemen, taart of een fles wijn)"],
    },
    "send": {"en": "Request my experience", "es": "Solicitar mi experiencia", "nl": "Vraag mijn ervaring aan"},
    "note": {
        "en": "A request is not yet a booking: we'll check availability of the guides, send you the final price and confirm everything by email.",
        "es": "Una solicitud aún no es una reserva: comprobaremos la disponibilidad de los guías, le enviaremos el precio final y confirmaremos todo por correo.",
        "nl": "Een aanvraag is nog geen boeking: we checken of de gidsen beschikbaar zijn, sturen je de definitieve prijs en bevestigen alles per e-mail.",
    },
    "labels": {
        "en": {"title": "Your estimate", "stay": "{n} nights + cleaning", "pickup": "Pick-up and transfers", "fridge": "Breakfast basics",
               "tours": "Tours ({g} people)", "english": "English-speaking guide", "cocktail": "Cocktail evening ({g} people)",
               "total": "Estimated total", "request": "Fully stocked fridge: price on request",
               "empty": "Choose your dates and options to see an estimate.",
               "fine": "Entrance fees and meals not included. Final price confirmed by email."},
        "es": {"title": "Su estimación", "stay": "{n} noches + limpieza", "pickup": "Recogida y traslados", "fridge": "Desayuno básico",
               "tours": "Tours ({g} personas)", "english": "Guía de habla inglesa", "cocktail": "Noche de cócteles ({g} personas)",
               "total": "Total estimado", "request": "Refrigeradora completa: precio a consultar",
               "empty": "Elija sus fechas y opciones para ver una estimación.",
               "fine": "Entradas y comidas no incluidas. Precio final confirmado por correo."},
        "nl": {"title": "Jouw schatting", "stay": "{n} nachten + schoonmaak", "pickup": "Ophalen en vervoer", "fridge": "Ontbijtpakket",
               "tours": "Tours ({g} personen)", "english": "Engelstalige gids", "cocktail": "Cocktailavond ({g} personen)",
               "total": "Geschat totaal", "request": "Volledig gevulde koelkast: prijs op aanvraag",
               "empty": "Kies je data en opties om een schatting te zien.",
               "fine": "Entree en maaltijden niet inbegrepen. Definitieve prijs per e-mail bevestigd."},
    },
}
# Oude sleutels voor de homepage-teaser
WEEKEND = {"eyebrow": EXP["eyebrow"], "teaser_title": EXP["teaser_title"], "teaser": EXP["teaser"],
           "teaser_link": EXP["title"]}


def opt(kind, name, value, label, checked=False, attrs=""):
    return (f'<label class="opt"><input type="{kind}" name="{escape(name)}" value="{escape(value)}"{attrs}'
            f'{" checked" if checked else ""}><span>{label}</span></label>')


def exp_card(lang, e):
    eid, icon, price, kind, title, dur, entry = e
    price_txt = f'{"+ " if kind == "addon" else ""}${price} <small>{EXP["pp"][lang]}</small>'
    if entry:
        price_txt += f' <small>{EXP["plus_entry"][lang]}</small>'
    return (f'<label class="exp-card{" addon" if kind == "addon" else ""}">'
            f'<input type="checkbox" name="Tour: {escape(title["nl"])}" value="ja" data-id="{eid}" data-pp="{price}" data-kind="{kind}">'
            f'<span class="exp-ico" aria-hidden="true">{icon}</span>'
            f'<span class="exp-body"><strong>{title[lang]}</strong><span class="exp-dur">{dur[lang]}</span></span>'
            f'<span class="exp-price">{price_txt}</span></label>')


def extras_fieldsets(lang, numbered=True):
    """Ophalen, koelkast, tours, gids en cocktailavond: gedeeld door Weekendje weg en Prijzen."""
    X = EXP
    pickup = "".join(opt("radio", "Ophalen", X["pickup"]["nl"][i], X["pickup"][lang][i], i == 0,
                         f' data-fix="{0 if i == 0 else PICKUP_PRICE}"') for i in range(3))
    ret = opt("checkbox", "Terugbrengen", "ja", X["return"][lang], attrs=f' data-fix="{PICKUP_PRICE}" class="ret"')
    fridge = "".join(opt("radio", "Koelkast", X["fridge"]["nl"][i], X["fridge"][lang][i], i == 0, f' data-fridge="{i}"') for i in range(3))
    cards = "".join(exp_card(lang, e) for e in EXPERIENCES)
    guide = "".join(opt("radio", "Gids", ["Spaans", "Engels"][i], X["guide"][lang][i], i == 0,
                        f' data-en="{i}"') for i in range(2))
    cls = "gated" if numbered else "gated extra"
    step = (lambda n: f'<span class="step">{n}</span>') if numbered else (lambda n: '<span class="step plus">+</span>')
    return f'''<fieldset class="{cls}"><legend>{step(2)}🚐 {X["s2"][lang]}</legend>
    <div class="opts">{pickup}</div><div class="opts">{ret}</div><p class="hint">{X["pickup_note"][lang]}</p></fieldset>
  <fieldset class="{cls}"><legend>{step(3)}🧺 {X["s3"][lang]}</legend><div class="opts">{fridge}</div>
    <label>{X["diet"][lang]} <small>({T["f_optional"][lang]})</small><input type="text" name="Dieetwensen"></label></fieldset>
  <fieldset class="{cls}"><legend>{step(4)}🗺️ {X["s4"][lang]}</legend>
    <p class="hint">{X["tours_note"][lang]}</p><div class="exp-cards">{cards}</div></fieldset>
  <fieldset class="{cls}"><legend>{step(5)}🗣️ {X["s5"][lang]}</legend><div class="opts">{guide}</div></fieldset>
  <fieldset class="{cls}"><legend>{step(6)}🍹 {X["s6"][lang]}</legend><p class="hint">{X["cocktail_text"][lang]}</p>
    <div class="opts">{opt("checkbox", "Cocktailavond", "ja", X["cocktail"][lang], attrs=' class="cocktail"')}</div></fieldset>'''


def exp_form(lang, kind):
    """kind = "weekend" (alles stap voor stap) of "book" (snel boeken, extra's met één klik erbij)."""
    import json
    X = EXP
    book = kind == "book"
    extras = "".join(opt("checkbox", f"Extra: {X['extras']['nl'][i]}", "ja", X["extras"][lang][i]) for i in range(2))
    labels = escape(json.dumps(X["labels"][lang], ensure_ascii=False))
    name = f"boeking-{lang}" if book else f"ervaring-{lang}"
    subject = "booking request" if book else "experience request"
    if book:
        modes = "".join(
            f'<label class="mode-card"><input type="radio" name="Soort boeking" value="{v}" data-long="{i}"{" checked" if i == 0 else ""}>'
            f'<span class="mode-ico" aria-hidden="true">{ico}</span><span><strong>{BOOK["mode"][lang][i][0]}</strong>'
            f'<small>{BOOK["mode"][lang][i][1]}</small></span></label>'
            for i, (v, ico) in enumerate([("Alleen het huis", "🏡"), ("Huis met extra's", "✨")]))
        middle = f'''<fieldset class="gated mode-step"><legend><span class="step">2</span>{BOOK["mode_title"][lang]}</legend>
    <div class="mode-cards">{modes}</div></fieldset>
  {extras_fieldsets(lang, numbered=False)}'''
        details_no, help_txt = 3, BOOK["cal_help"][lang]
        price = (f'<div class="est-price"><p class="price"><span>${PRICE_PER_NIGHT}</span> {T["per_night"][lang]}</p>'
                 f'<ul>{"".join(f"<li>{n}</li>" for n in T["price_notes"][lang][:4])}</ul></div>')
        send, note = BOOK["send"][lang], T["f_note"][lang]
    else:
        middle, details_no, help_txt, price = extras_fieldsets(lang), 7, X["cal_help"][lang], ""
        send, note = X["send"][lang], X["note"][lang]
    return f'''<form class="booking-form exp-form{" book-form" if book else ""}" name="{name}" action="/{lang}/thanks.html" method="POST" data-netlify="true" netlify-honeypot="bot-field" {form_data_attrs(lang)}
      data-labels="{labels}" data-pickup="{PICKUP_PRICE}" data-bf="{BREAKFAST_PRICE}" data-bf-extra="{BREAKFAST_EXTRA_PP}"
      data-en-pp="{ENGLISH_GUIDE_PP}" data-cocktail="{COCKTAIL_PP}"{' data-autoscroll="1"' if book else ""}>
  <input type="hidden" name="form-name" value="{name}">
  <input type="hidden" name="subject" value="Mirador Cuenca – {subject} ({lang.upper()})">
  <input type="hidden" name="Geschatte prijs" class="est-field" value="">
  <input type="text" name="bot-field" class="hp" tabindex="-1" autocomplete="off">
  <div class="exp-layout">
  <div class="exp-steps">
  <fieldset class="dates-step"><legend><span class="step">1</span>📅 {X["s1"][lang]}</legend>
    {calendar_block(lang, help_txt)}
    <div class="row three">
      <label>{T["f_arrive"][lang]}<input type="date" name="aankomst" id="f-arrive" required></label>
      <label>{T["f_depart"][lang]}<input type="date" name="vertrek" id="f-depart" required></label>
      <label>{T["f_guests"][lang]}<select name="gasten">{"".join(f"<option{' selected' if i == 2 else ''}>{i}</option>" for i in range(1, MAX_GUESTS + 1))}</select></label>
    </div>
    <p class="total" hidden data-label="{T["f_total"][lang]}"></p>
    <p class="form-error" role="alert" hidden></p>
  </fieldset>
  <div class="after-dates">
  <p class="gate-note">{BOOK["gate"][lang] if book else X["gate"][lang]}</p>
  {middle}
  <fieldset class="gated"><legend><span class="step">{details_no}</span>✍️ {X["s7"][lang] if not book else BOOK["details"][lang]}</legend>
    <div class="row">
      <label>{T["f_name"][lang]}<input type="text" name="naam" required autocomplete="name"></label>
      <label>{T["f_email"][lang]}<input type="email" name="email" required autocomplete="email"></label>
    </div>
    <div class="opts">{extras}</div>
    <label>{T["f_msg"][lang]} <small>({T["f_optional"][lang]})</small><textarea name="bericht" rows="3"></textarea></label></fieldset>
  </div>
  </div>
  <aside class="estimate" aria-live="polite">{price}<h3>{X["labels"][lang]["title"]}</h3><div class="est-lines"></div>
    <button class="btn" type="submit">{send}</button>
    <p class="form-note">{note} {PRIVACY["form_consent"][lang]}</p></aside>
  </div>
</form>'''


def build_weekend(lang):
    X = EXP
    body = f'''<section class="page-head" style="background-image:url('../images/uitzicht.jpg')"><div><p class="eyebrow light">{X["eyebrow"][lang]}</p><h1>{X["title"][lang]}</h1></div></section>
<section class="wrap narrow"><p class="lead">{X["intro"][lang]}</p></section>
<section class="wrap form-wrap exp-wrap">{exp_form(lang, "weekend")}</section>'''
    return page_shell(lang, "weekend", X["title"][lang], body, X["band"][lang])


BOOK = {
    "cal_help": {
        "nl": "Klik op je aankomstdag en daarna op je vertrekdag. Daarna kun je meteen je boeking aanvragen.",
        "en": "Click your arrival day, then your departure day. You can then request your booking straight away.",
        "es": "Haga clic en su día de llegada y luego en el de salida. Después podrá solicitar su reserva de inmediato.",
    },
    "gate": {
        "nl": "🔒 Kies eerst je aankomst- en vertrekdatum in de kalender hierboven.",
        "en": "🔒 First choose your arrival and departure dates in the calendar above.",
        "es": "🔒 Primero elija sus fechas de llegada y salida en el calendario de arriba.",
    },
    "mode_title": {"nl": "Hoe wil je boeken?", "en": "How would you like to book?", "es": "¿Cómo desea reservar?"},
    "mode": {
        "nl": [("Alleen het huis", "Snel en simpel: je data, je gegevens, klaar."),
               ("Huis met extra's", "Ophalen, een gevulde koelkast, excursies met gids of een cocktailavond.")],
        "en": [("Just the house", "Quick and simple: your dates, your details, done."),
               ("House with extras", "Pick-up, a stocked fridge, guided excursions or a cocktail evening.")],
        "es": [("Solo la casa", "Rápido y sencillo: sus fechas, sus datos, listo."),
               ("Casa con extras", "Recogida, la refrigeradora llena, excursiones con guía o una noche de cócteles.")],
    },
    "details": {"nl": "Je gegevens", "en": "Your details", "es": "Sus datos"},
    "send": {"nl": "Boeking aanvragen", "en": "Request a booking", "es": "Solicitar reserva"},
}


def exp_band(lang):
    return (f'<section class="exp-band"><p><span class="badge">✨ {EXP["band_new"][lang]}</span> {EXP["band"][lang]}</p>'
            f'<a class="btn" href="weekend.html">{EXP["title"][lang]} →</a></section>')


# ---------- Over ons ----------
ABOUT = {
    "title": {"nl": "Over ons", "en": "About us", "es": "Sobre nosotros"},
    "eyebrow": {"nl": "Ons verhaal", "en": "Our story", "es": "Nuestra historia"},
    "h1": {"nl": "Tim & Catalina", "en": "Tim & Catalina", "es": "Tim y Catalina"},
    "lead": {
        "nl": "Wij zijn Tim Willemsen en Catalina Montero Vega. Ons verhaal begon in 2010 in Ecuador, en sindsdien heeft dit land een vaste plek in ons hart. Ons huis bij Cuenca voelt daarom als thuiskomen, en nu delen we het graag met jou.",
        "en": "We are Tim Willemsen and Catalina Montero Vega. Our story began in Ecuador in 2010, and this country has had a place in our hearts ever since. That's why our house near Cuenca feels like coming home, and now we'd love to share it with you.",
        "es": "Somos Tim Willemsen y Catalina Montero Vega. Nuestra historia empezó en Ecuador en 2010, y desde entonces este país ocupa un lugar en nuestro corazón. Por eso nuestra casa cerca de Cuenca se siente como volver a casa, y ahora nos encantaría compartirla con usted."},
    "caption": {"nl": "Wij met ons gezin, op het terras met uitzicht over de bergen",
                "en": "Our family on the terrace, with the mountains behind us",
                "es": "Nuestra familia en la terraza, con las montañas detrás"},
    "timeline_eyebrow": {"nl": "Van 2010 tot nu", "en": "From 2010 to today", "es": "De 2010 a hoy"},
    "timeline": [
        ("2010",
         {"nl": "Verliefd op Ecuador", "en": "Falling in love with Ecuador", "es": "Enamorado de Ecuador"},
         {"nl": "Tim kwam naar Ecuador voor een stage bij Continental Tire Andina S.A. Hij werd verliefd op het land, de mensen en het eten, maar bovenal op Catalina.",
          "en": "Tim came to Ecuador for an internship at Continental Tire Andina S.A. He fell in love with the country, the people and the food, but first of all with Catalina.",
          "es": "Tim llegó a Ecuador para hacer sus prácticas en Continental Tire Andina S.A. Se enamoró del país, de su gente y de su comida, pero sobre todo de Catalina."}),
        ("2010–2013",
         {"nl": "Heen en weer", "en": "Back and forth", "es": "De ida y vuelta"},
         {"nl": "Een paar jaar lang reisden we heen en weer tussen Ecuador en Nederland, tussen twee families, twee talen en twee keukens.",
          "en": "For a few years we travelled back and forth between Ecuador and the Netherlands: two families, two languages and two kitchens.",
          "es": "Durante unos años viajamos de ida y vuelta entre Ecuador y los Países Bajos: dos familias, dos idiomas y dos cocinas."}),
        ("2013",
         {"nl": "Een leven in Nederland", "en": "A life in the Netherlands", "es": "Una vida en los Países Bajos"},
         {"nl": "Uiteindelijk vestigden we ons in Nederland. Maar Ecuador liet ons nooit los: elk jaar gaan we terug, minstens zes weken en soms langer.",
          "en": "In the end we settled in the Netherlands. But Ecuador never let go of us: every year we go back, for at least six weeks and sometimes longer.",
          "es": "Al final nos establecimos en los Países Bajos. Pero Ecuador nunca nos soltó: cada año volvemos, por lo menos seis semanas y a veces más."}),
        ("2018",
         {"nl": "Welkom, Matías", "en": "Welcome, Matías", "es": "Bienvenido, Matías"},
         {"nl": "In 2018 werd onze prachtige zoon Matías geboren.",
          "en": "In 2018 our beautiful son Matías was born.",
          "es": "En 2018 nació nuestro hermoso hijo Matías."}),
        ("2024",
         {"nl": "Ons eigen huis in de bergen", "en": "Our own house in the mountains", "es": "Nuestra propia casa en las montañas"},
         {"nl": "In 2024 bouwden we samen met Catalina's ouders ons eigen huis op een heuvel bij Cuenca, met uitzicht over de Andes. Een plek om telkens naar terug te keren, en die we nu met jou willen delen.",
          "en": "In 2024, together with Catalina's parents, we built our own house on a hillside near Cuenca, overlooking the Andes. A place to keep coming back to, and one we now want to share with you.",
          "es": "En 2024, junto con los padres de Catalina, construimos nuestra propia casa en una colina cerca de Cuenca, con vista a los Andes. Un lugar al que siempre volvemos, y que ahora queremos compartir con usted."}),
    ],
    "why_eyebrow": {"nl": "Waarom we het delen", "en": "Why we share it", "es": "Por qué lo compartimos"},
    "why_title": {"nl": "Ecuador zoals wij het kennen", "en": "Ecuador the way we know it", "es": "Ecuador como lo conocemos"},
    "why": {
        "nl": "We willen dat anderen kunnen beleven wat wij hier elk jaar beleven: de schoonheid van ons huis, het uitzicht over de bergen dat elke dag anders is, de stad Cuenca zelf, en de tours naar de plekken waar we zelf het liefst komen. Je verblijft in ons eigen huis, niet in een hotel, en we helpen je graag met tips, vervoer en een gids.",
        "en": "We'd love for other people to experience what we experience here every year: the beauty of our house, the mountain view that is different every day, Cuenca itself, and the tours to the places we love most. You stay in our own home, not a hotel, and we're happy to help with tips, transport and a guide.",
        "es": "Nos encantaría que otras personas vivieran lo que nosotros vivimos aquí cada año: la belleza de nuestra casa, la vista a las montañas que cambia cada día, la propia Cuenca y los tours a los lugares que más nos gustan. Se queda en nuestra propia casa, no en un hotel, y con gusto le ayudamos con consejos, transporte y un guía."},
    "values": {
        "nl": [("🇪🇨", "Het land", "Bergen, meren, koloniale steden en Inca-ruïnes, allemaal dichtbij."),
               ("🤝", "De mensen", "Hartelijk en gastvrij. Je voelt je hier snel welkom."),
               ("🍲", "Het eten", "Van locro de papas tot verse fruitsappen op de markt.")],
        "en": [("🇪🇨", "The country", "Mountains, lakes, colonial towns and Inca ruins, all close by."),
               ("🤝", "The people", "Warm and welcoming. You'll feel at home here in no time."),
               ("🍲", "The food", "From locro de papas to fresh fruit juices at the market.")],
        "es": [("🇪🇨", "El país", "Montañas, lagunas, ciudades coloniales y ruinas incas, todo cerca."),
               ("🤝", "La gente", "Cálida y acogedora. Aquí uno se siente en casa enseguida."),
               ("🍲", "La comida", "Del locro de papas a los jugos de fruta fresca del mercado.")]},
    "sign": {"nl": "Tot snel in Cuenca!", "en": "See you soon in Cuenca!", "es": "¡Nos vemos pronto en Cuenca!"},
}


def build_about(lang):
    A = ABOUT
    steps = "".join(
        f'<li><span class="tl-when">{w if isinstance(w, str) else w[lang]}</span>'
        f'<h3>{t[lang]}</h3><p>{x[lang]}</p></li>' for w, t, x in A["timeline"])
    vals = "".join(f'<div class="about-val"><span aria-hidden="true">{i}</span><h3>{h}</h3><p>{d}</p></div>'
                   for i, h, d in A["values"][lang])
    body = f"""<section class="about-intro">
  <p class="eyebrow">{A["eyebrow"][lang]}</p>
  <h1>{A["h1"][lang]}</h1>
  <p class="lead">{A["lead"][lang]}</p>
</section>
<figure class="about-photo">
  <img src="../images/familie.jpg" srcset="../images/familie-klein.jpg 900w, ../images/familie.jpg 1800w" sizes="(max-width:1200px) 100vw, 1200px" alt="{escape(A["caption"][lang])}">
  <figcaption>{A["caption"][lang]}</figcaption>
</figure>
<section class="wrap about-timeline">
  <p class="eyebrow center">{A["timeline_eyebrow"][lang]}</p>
  <ol class="timeline">{steps}</ol>
</section>
<section class="about-why">
  <div class="wrap narrow">
    <p class="eyebrow light center">{A["why_eyebrow"][lang]}</p>
    <h2 class="center">{A["why_title"][lang]}</h2>
    <p>{A["why"][lang]}</p>
    <p class="about-sign">{A["sign"][lang]}<br><span>Tim &amp; Catalina</span></p>
  </div>
</section>
<section class="wrap"><div class="about-vals">{vals}</div></section>
<section class="price-band">
  <a class="btn" href="weekend.html">✨ {EXP["title"][lang]}</a>
  <a class="btn btn-ghost" href="book.html">{T["nav_cta"][lang]}</a>
</section>"""
    return page_shell(lang, "about", A["title"][lang], body, A["lead"][lang][:155])


ROOT_INDEX = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mirador Cuenca</title>
<link rel="alternate" hreflang="nl" href="nl/index.html"><link rel="alternate" hreflang="en" href="en/index.html"><link rel="alternate" hreflang="es" href="es/index.html">
<meta http-equiv="refresh" content="0; url=en/index.html">
<link rel="stylesheet" href="assets/style.css?v=4">
</head>
<body class="chooser">
<h1>Mirador Cuenca</h1>
<p><a class="btn" href="en/index.html">English</a> <a class="btn" href="es/index.html">Español</a> <a class="btn" href="nl/index.html">Nederlands</a></p>
</body>
</html>
'''

if __name__ == "__main__":
    builders = {"index": build_index, "house": build_house, "trips": build_trips,
                "book": build_book, "contact": build_contact, "thanks": build_thanks,
                "privacy": build_privacy, "food": build_food, "location": build_location,
                "weekend": build_weekend, "about": build_about}
    for lang in LANGS:
        d = ROOT / lang
        d.mkdir(exist_ok=True)
        for p, fn in builders.items():
            (d / f"{p}.html").write_text(fn(lang), encoding="utf-8")
    (ROOT / "index.html").write_text(ROOT_INDEX, encoding="utf-8")
    (ROOT / ".nojekyll").write_text("")
    print("Klaar: site gebouwd in", ", ".join(LANGS))
