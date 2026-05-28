import random

import redis

from redis_client import create_redis_client

r = create_redis_client()

elektronik_produkte = [
    ("Sony WH-1000XM5", "Kabellose Noise-Cancelling-Kopfhoerer mit 30h Akkulaufzeit und Multipoint-Verbindung."),
    ("Samsung Galaxy Tab S9", "10,9-Zoll-AMOLED-Tablet mit S Pen, 256 GB Speicher und Wi-Fi 6E."),
    ("Apple AirPods Pro 2", "In-Ear-Kopfhoerer mit adaptivem Transparency Mode und personalisiertem Raumklang."),
    ("Logitech MX Master 3S", "Ergonomische Hochleistungsmaus mit 8K-DPI-Sensor und leisem Klick."),
    ("Anker PowerCore 26800", "Powerbank mit 26.800 mAh, USB-C Power Delivery und drei Ausgaengen."),
    ("Philips Hue Starter Set", "Smart-Home-Beleuchtungsset mit 4 E27-Lampen und Hue Bridge."),
    ("Kindle Paperwhite 2024", "E-Reader mit 6,8-Zoll-Display, 16 GB, wasserdicht und 10 Wochen Akku."),
    ("Bose SoundLink Flex", "Wasserdichter Bluetooth-Lautsprecher mit 360-Grad-Sound und 12h Laufzeit."),
    ("Garmin Forerunner 265", "GPS-Laufuhr mit AMOLED-Display, Herzfrequenzsensor und Trainingsanalyse."),
    ("GoPro Hero 12 Black", "Action-Kamera mit 5.3K-Video, HyperSmooth 6.0 und AutoBoost-Stabilisierung."),
    ("DJI Mini 4 Pro", "Ultraleichte Drohne unter 250 g mit 4K HDR-Video und Hinderniserkennung."),
    ("Elgato Stream Deck MK.2", "Stream-Controller mit 15 anpassbaren LCD-Tasten fuer Creator und Gamer."),
    ("Razer DeathAdder V3", "Ergonomische Gaming-Maus mit 30K-DPI-Sensor und 90h Akkulaufzeit."),
    ("Jabra Evolve2 55", "Business-Headset mit ANC, zertifiziert fuer Teams und Zoom, 36h Akku."),
    ("TP-Link Deco XE75", "Tri-Band-Mesh-WLAN-System mit Wi-Fi 6E fuer bis zu 330 m2 Abdeckung."),
    ("Seagate Backup Plus 4TB", "Externe Festplatte 4 TB, USB 3.0, kompatibel mit Mac und PC."),
    ("Samsung T7 Shield 2TB", "Externe SSD 2 TB, NVMe-Geschwindigkeit, stoss- und wasserfest."),
    ("Wacom Intuos Pro M", "Professionelles Grafiktablett mit 8192 Druckstufen und Multitouch."),
    ("Ring Video Doorbell 4", "Smarte Tuerklingel mit HD-Video, Farbnachtsicht und Bewegungserkennung."),
    ("Netatmo Wetterstation", "Smarte Innen- und Aussenstation mit CO2-Messung und App-Anbindung."),
]

buerobedarf_produkte = [
    ("Leitz IQ Active Aktenvernichter", "Mikroschnitt-Aktenvernichter fuer 8 Blatt und P-5-Sicherheitsstufe."),
    ("Fellowes Breyta Stehpultaufsatz", "Hoehenverstellbarer Schreibtischaufsatz fuer zwei Monitore bis 32 Zoll."),
    ("Avery Zweckform Etiketten A4", "Universaletiketten 70 x 36 mm, 2400 Stueck, fuer Laser und Inkjet."),
    ("Sigel Glas-Magnettafel", "Magnetisches Whiteboard aus Sicherheitsglas, 100 x 65 cm, kratzfest."),
    ("Staedtler Mars Lumograph 12er", "Zeichenstiftset 8B-2H, bruchfest und pigmentiert."),
    ("Herlitz Haengeregistratur", "Haengeregistraturschrank A4, 10 Mappen, Taben-Set, gruen."),
    ("Durable Sichttafelstaender", "Standgeraet mit 20 A4-Sichttafeln, drehbar, schwarzes Aluminium."),
    ("Leitz WOW Locher", "2-Loch-Locher fuer 30 Blatt mit Anschlagschiene."),
    ("Post-it Super Sticky XXL", "Haftnotizen 101 x 101 mm, 12 Bloecke, Neonfarben-Mix."),
    ("Pilot FriXion Ball 10er", "Loeschbare Gelschreiber 0,7 mm in 10 Farben."),
    ("Rexel Optima 40 Heftgeraet", "Elektrisches Heftgeraet fuer 40 Blatt."),
    ("Esselte Ordner VIVIDA A4", "Ordner 7,5 cm Rueckenbreite, 10er-Pack, farbig."),
    ("3M Scotch Magic Tape 10er", "Unsichtbares Klebeband 19 mm x 33 m, matt und beschreibbar."),
    ("Kensington Trackball Expert", "Kabellose Trackball-Maus mit 4-Wege-Scroll-Ring."),
    ("Brunnen Lehrerkalender A5", "Jahreskalender Wochenplaner A5, Softcover."),
    ("Moleskine Classic Notizbuch XL", "Hardcover-Notizbuch XL, liniert, 192 Seiten."),
    ("Bantex Projekthuelle A4", "Projekthuellen mit 6 Faechern, A4, 10er-Pack."),
    ("Edding 4400 Textmarker 10er", "Textmarker keilfoermig 1-5 mm, 10 Farben."),
    ("Jalema Secolor Briefablage", "Stapelbare Briefablage A4, Metall, 5er-Set."),
    ("Wedo Taschenrechner Solar", "12-stelliger Buerorechner mit Dual-Power."),
]

moebel_produkte = [
    ("FlexiSpot E7 Pro Schreibtisch", "Elektrisch hoehenverstellbarer Stehschreibtisch 160 x 80 cm."),
    ("Herman Miller Aeron Stuhl", "Ergonomischer Buerostuhl Groesse B, vollstaendig verstellbar."),
    ("IKEA KALLAX Regal 4x4", "Wuerfelregal 147 x 147 cm, 16 Faecher."),
    ("Hay About a Chair AAC22", "Stapelbarer Konferenzstuhl mit Armlehnen."),
    ("Montana Panton Wire Regal", "Wandregal aus verzinktem Stahldraht, 68 x 15 x 35 cm."),
    ("USM Haller Sideboard 3x2", "Modulares Sideboard 150 x 75 cm mit Rollladentuer."),
    ("Vitra Eames DAW", "Armchair auf Holzgestell mit glasfaserverstaerkter Sitzschale."),
    ("Muuto Leaf Stehlampe", "Designerlampe 130 cm, Aluminium, stufenlos schwenkbar."),
    ("String Pocket Wandregal", "Schwebendes Wandregal 58 x 20 cm, zwei verstellbare Boeden."),
    ("Ligne Roset Togo Sofa 2-Sitzer", "Niedriges Polstersofa mit Schaumstoffstruktur."),
    ("BoConcept Occa Couchtisch", "Runder Couchtisch 90 cm, Massivholz Eiche geoelt."),
    ("Kartell Componibili 3 Module", "Modularer Rollcontainer mit 3 Schubladen."),
    ("Hettich Actro 5D Schubladenfuehrung", "Vollauszug-Schubladenfuehrung 500 mm, 70 kg Traglast."),
    ("Nils Holger Moormann Tischbock", "Tischbock-Paar aus Stahl, hoehenverstellbar 68-86 cm."),
    ("Cane-line Outdoor Lounge Set", "4-teiliges Gartenmoebel-Set mit wetterfesten Polstern."),
    ("Eva Solo Outdoor Haengelampe", "Pendelleuchte IP44 aus satiniertem Glas."),
    ("Flou Nathalie Bett 180x200", "Doppelbett mit gepolstertem Kopfteil und Lattenrost."),
    ("Vitra Akari 55A Stehleuchte", "Papierleuchte nach Noguchi mit Bambus-Gestell."),
    ("Rolf Benz Sofa ONDA 3-Sitzer", "Modulsofa mit Wellenfedern, Leder oder Stoff."),
    ("Kettnaker Matteo Kleiderschrank", "Schiebetuerenschrank B 250 cm mit individueller Inneneinteilung."),
]

sport_produkte = [
    ("Garmin Edge 840 Solar", "GPS-Radcomputer mit Solarladen, ClimbPro und Routenfuehrung."),
    ("On Running Cloudmonster 2", "Maximal gedaempfter Laufschuh mit CloudTec-Phase-Sohle."),
    ("Hydro Flask 32 oz Wide Mouth", "Isolierflasche 950 ml, 24h kalt / 12h warm."),
    ("Blackroll Standard Faszienrolle", "Faszienrolle 15 x 30 cm, mittlere Haerte."),
    ("TRX HOME2 System", "Schlingentrainer-Set mit Tueranker und Trainingsplan."),
    ("Patagonia Nano Puff Jacket", "Isolationsjacke mit PrimaLoft-Gold-Fuellung."),
    ("Mammut Ophir Klettergurt", "Allround-Klettergurt mit 4 Materialschlaufen."),
    ("Salomon XT-6 Advanced", "Trail-Running-Schuh mit Quicklace und Contagrip-Sohle."),
    ("Reebok Nano X4 Trainingsschuh", "Crossfit-Schuh mit Flexweave-Obermaterial."),
    ("Kettler Crosstrainer CTR1", "Ellipsentrainer mit 22 Widerstandsstufen und Bluetooth."),
    ("Decathlon 900 Yogamatte", "Rutschfeste Yogamatte 185 x 65 cm, 5 mm."),
    ("GymAware FLEX Geschwindigkeitssensor", "Bluetooth-Trainingssensor fuer Krafttraining."),
    ("Polar H10 Herzfrequenzgurt", "ANT+/BLE-Herzfrequenzgurt mit integriertem Speicher."),
    ("Osprey Stratos 24 Rucksack", "Tagesrucksack 24 L mit Regenhuelle."),
    ("Ergon GP5 Fahrradgriffe", "Ergonomische Fahrradgriffe mit Naturkork-Griffzone."),
    ("Vaude Moab Air 26 MTB-Helm", "Mountainbike-Helm mit MIPS-System."),
    ("Casall ExoBar Multi Grip", "Mehrgriff-Klimmzugstange fuer Tuerrahmen."),
    ("Compressport Run Shirt HZ", "Kompressions-Laufshirt langarm mit UPF 50+."),
    ("Leki Micro Vario Carbon Stoecke", "Faltstoecke 100-120 cm aus Carbon."),
    ("Suunto Race GPS-Sportuhr", "Multisport-Uhr mit AMOLED-Display und GNSS."),
]

alle_produkte = {
    "Elektronik": elektronik_produkte,
    "Buerobedarf": buerobedarf_produkte,
    "Moebel": moebel_produkte,
    "Sport": sport_produkte,
}

farben = ["Schwarz", "Weiss", "Silber", "Blau", "Rot", "Gruen", "Grau", "Beige"]
garantie_el = ["1 Jahr", "2 Jahre", "3 Jahre"]
garantie_sp = ["6 Monate", "1 Jahr", "2 Jahre"]

preise = {
    "Elektronik": (29.90, 1899.00),
    "Buerobedarf": (3.50, 349.00),
    "Moebel": (89.00, 4999.00),
    "Sport": (19.90, 1299.00),
}

print("Starte Massenimport von 1000 Produkten...")

product_id = 10000
kategorien = list(alle_produkte.keys())
varianten_suffixe = ["", " - Bestseller", " (2024 Edition)", " Pro", " Lite", " Bundle"]

for i in range(1000):
    kategorie = kategorien[i % len(kategorien)]
    basis_produkte = alle_produkte[kategorie]
    basis_name, basis_beschreibung = basis_produkte[i % len(basis_produkte)]

    suffix = varianten_suffixe[(i // len(basis_produkte)) % len(varianten_suffixe)]
    name = basis_name + suffix

    preis_min, preis_max = preise[kategorie]
    preis = round(random.uniform(preis_min, preis_max) / 0.05) * 0.05

    produkt = {
        "Name": name,
        "Beschreibung": basis_beschreibung,
        "Preis": f"{preis:.2f}",
        "Lagerbestand": str(random.randint(0, 500)),
        "Kategorie": kategorie,
        "Bewertung": f"{random.uniform(3.5, 5.0):.1f}",
        "Bewertungen": str(random.randint(5, 2400)),
    }

    if kategorie in ("Elektronik", "Sport", "Moebel") and random.random() < 0.6:
        produkt["Farbe"] = random.choice(farben)

    if kategorie == "Elektronik":
        produkt["Garantie"] = random.choice(garantie_el)
    elif kategorie == "Sport" and random.random() < 0.4:
        produkt["Garantie"] = random.choice(garantie_sp)

    if kategorie in ("Elektronik", "Sport") and random.random() < 0.5:
        produkt["Gewicht_g"] = str(random.randint(80, 2500))

    r.hset(f"product:{product_id}", mapping=produkt)
    r.sadd(f"idx:kategorie:{kategorie}", str(product_id))

    product_id += 1

print(f"Erfolgreich 1000 Datensaetze in Redis importiert (IDs 10000-{product_id - 1})")
