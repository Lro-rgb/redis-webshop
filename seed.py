import redis

from redis_client import create_redis_client

r = create_redis_client()

# Datenbank leeren
r.flushdb()
print("Starte Daten-Import")

# 1. User erstellen
users = [
    {"id": "1", "Username": "admin", "Email": "admin@example.local", "PasswortHash": "admin", "Adresse": "Adminstrasse 1, 8000 Zuerich", "Rolle": "Admin"},
    {"id": "2", "Username": "user", "Email": "user@example.local", "PasswortHash": "user", "Adresse": "Userweg 2, 3000 Bern", "Rolle": "User"},
    {"id": "3", "Username": "keller_p", "Email": "peter.keller@hotmail.com", "PasswortHash": "x8cv7as", "Adresse": "Freiestrasse 44, 4051 Basel", "Rolle": "Admin"},
    {"id": "4", "Username": "laura_w", "Email": "laura.weber@gmx.ch", "PasswortHash": "89asd7f", "Adresse": "Seestrasse 120, 6006 Luzern"},
    {"id": "5", "Username": "huber.f", "Email": "fabian.huber@proton.me", "PasswortHash": "jkl2345", "Adresse": "Langstrasse 88, 8004 Zuerich", "Telefon": "+41 76 987 65 43"},
    {"id": "6", "Username": "s_roth", "Email": "simon.roth@bluewin.ch", "PasswortHash": "qwe9876", "Adresse": "Kramgasse 16, 3011 Bern", "Newsletter": "Inaktiv"},
    {"id": "7", "Username": "m_baumann", "Email": "mirjam.baumann@gmail.com", "PasswortHash": "bnm4567", "Adresse": "Bogenstrasse 2, 9000 St. Gallen"},
    {"id": "8", "Username": "graf_d", "Email": "daniel.graf@outlook.com", "PasswortHash": "tyu1234", "Adresse": "Rathausplatz 1, 5000 Aarau", "Firma": "Graf IT GmbH"},
    {"id": "9", "Username": "n_wyss", "Email": "nadine.wyss@gmx.ch", "PasswortHash": "iop6789", "Adresse": "Centralweg 9, 3600 Thun"},
    {"id": "10", "Username": "ch_egger", "Email": "christian.egger@hotmail.com", "PasswortHash": "zxcv123", "Adresse": "Dorfplatz 4, 3800 Interlaken", "Telefon": "+41 78 555 44 33"},
    {"id": "11", "Username": "el_steiner", "Email": "elena.steiner@bluewin.ch", "PasswortHash": "asdf098", "Adresse": "Morgental 15, 8038 Zuerich"},
    {"id": "12", "Username": "j_freuler", "Email": "jonas.freuler@gmail.com", "PasswortHash": "lkjh765", "Adresse": "Roemergasse 22, 4058 Basel", "Newsletter": "Aktiv"},
    {"id": "13", "Username": "a_widmer", "Email": "alina.widmer@proton.me", "PasswortHash": "mnob123", "Adresse": "Alpenstrasse 7, 6004 Luzern"},
    {"id": "14", "Username": "m_hober", "Email": "marc.hober@gmx.ch", "PasswortHash": "uvwx456", "Adresse": "Schlossberg 3, 3600 Thun"},
    {"id": "15", "Username": "s_gerber", "Email": "sarah.gerber@outlook.com", "PasswortHash": "rtyu789", "Adresse": "Poststrasse 11, 9000 St. Gallen", "Telefon": "+41 79 111 22 33"},
    {"id": "16", "Username": "f_lehmann", "Email": "florian.lehmann@bluewin.ch", "PasswortHash": "ghij012", "Adresse": "Hauptstrasse 55, 4500 Solothurn"},
    {"id": "17", "Username": "k_marti", "Email": "karin.marti@gmail.com", "PasswortHash": "cdef345", "Adresse": "Aareweg 8, 3005 Bern", "Rolle": "Kunde"},
    {"id": "18", "Username": "t_vogel", "Email": "tobias.vogel@hotmail.com", "PasswortHash": "pqrs678", "Adresse": "Limmatquai 40, 8001 Zuerich"},
    {"id": "19", "Username": "r_pfister", "Email": "ramona.pfister@gmx.ch", "PasswortHash": "klmn901", "Adresse": "Burgstrasse 14, 4410 Liestal", "Newsletter": "Aktiv"},
    {"id": "20", "Username": "y_kaufmann", "Email": "yannick.kaufmann@proton.me", "PasswortHash": "wxyz234", "Adresse": "Zuercherstrasse 89, 8400 Winterthur", "Telefon": "+41 76 444 88 99"},
]

for user in users:
    uid = user.pop("id")
    r.hset(f"user:{uid}", mapping=user)

print("User erstellt.")

# 2. Produkte erstellen
products = [
    {"id": "1001", "Name": "MacBook Pro 16\"", "Beschreibung": "Apple M3 Max, 36GB RAM", "Preis": "3499.00", "Lagerbestand": "15", "Kategorie": "Elektronik", "BildURL": "/img/mbp16.jpg", "Hersteller": "Apple", "Gewicht": "2.14 kg", "Bewertung": "4.9", "Garantie": "2 Jahre", "Speicherkapazitaet": "1 TB SSD"},
    {"id": "1002", "Name": "iPhone 15 Pro", "Beschreibung": "Titanium, 256GB, Schwarz", "Preis": "1099.00", "Lagerbestand": "45", "Kategorie": "Elektronik", "BildURL": "/img/ip15.jpg", "Hersteller": "Apple", "Gewicht": "0.187 kg", "Bewertung": "4.8", "Garantie": "2 Jahre", "Speicherkapazitaet": "256 GB"},
    {"id": "1003", "Name": "Sony WH-1000XM5", "Beschreibung": "Noise Cancelling Kopfhoerer", "Preis": "329.00", "Lagerbestand": "30", "Kategorie": "Elektronik", "BildURL": "/img/sony.jpg", "Hersteller": "Sony", "Gewicht": "0.25 kg", "Bewertung": "4.7", "Garantie": "2 Jahre", "Akkulaufzeit": "30 Stunden"},
    {"id": "1004", "Name": "LG OLED 65 Zoll", "Beschreibung": "4K Smart TV", "Preis": "1499.00", "Lagerbestand": "8", "Kategorie": "Elektronik", "BildURL": "/img/tv.jpg", "Hersteller": "LG", "Gewicht": "24.5 kg", "Bewertung": "4.9", "Garantie": "5 Jahre", "Spannung": "230V"},
    {"id": "1005", "Name": "Nintendo Switch OLED", "Beschreibung": "Hybrid-Konsole Neon-Rot/Blau", "Preis": "319.00", "Lagerbestand": "100", "Kategorie": "Elektronik", "BildURL": "/img/switch.jpg", "Hersteller": "Nintendo", "Gewicht": "0.42 kg", "Bewertung": "4.6", "Garantie": "2 Jahre"},
    {"id": "1006", "Name": "Logitech MX Master 3S", "Beschreibung": "Ergonomische Funkmaus", "Preis": "99.90", "Lagerbestand": "85", "Kategorie": "Elektronik", "BildURL": "/img/mouse.jpg", "Hersteller": "Logitech", "Gewicht": "0.14 kg", "Bewertung": "4.8", "Garantie": "2 Jahre"},
    {"id": "1007", "Name": "Levi's 501 Original", "Beschreibung": "Klassische Straight Fit Jeans", "Preis": "119.90", "Lagerbestand": "120", "Kategorie": "Kleidung", "BildURL": "/img/levis.jpg", "Hersteller": "Levi's", "Gewicht": "0.6 kg", "Bewertung": "4.5", "Groesse": "32/32", "Material": "100% Baumwolle", "Farbe": "Blau"},
    {"id": "1008", "Name": "The North Face Nuptse", "Beschreibung": "Retro Daunenjacke", "Preis": "329.90", "Lagerbestand": "25", "Kategorie": "Kleidung", "BildURL": "/img/tnf.jpg", "Hersteller": "The North Face", "Gewicht": "0.8 kg", "Bewertung": "4.8", "Groesse": "L", "Material": "Nylon, Gaensedaune", "Farbe": "Schwarz"},
    {"id": "1009", "Name": "Nike Air Force 1", "Beschreibung": "Klassischer Sneaker", "Preis": "129.90", "Lagerbestand": "60", "Kategorie": "Kleidung", "BildURL": "/img/af1.jpg", "Hersteller": "Nike", "Gewicht": "0.9 kg", "Bewertung": "4.7", "Groesse": "43", "Material": "Leder", "Farbe": "Weiss"},
    {"id": "1010", "Name": "Patagonia T-Shirt", "Beschreibung": "P-6 Logo Responsibili-Tee", "Preis": "45.00", "Lagerbestand": "200", "Kategorie": "Kleidung", "BildURL": "/img/pat.jpg", "Hersteller": "Patagonia", "Gewicht": "0.2 kg", "Bewertung": "4.6", "Groesse": "M", "Material": "Bio-Baumwolle, recyceltes Polyester", "Pflegehinweis": "30 Grad waschen"},
    {"id": "1011", "Name": "Calvin Klein Boxershorts", "Beschreibung": "3er Pack Trunks", "Preis": "49.90", "Lagerbestand": "150", "Kategorie": "Kleidung", "BildURL": "/img/ck.jpg", "Hersteller": "Calvin Klein", "Gewicht": "0.3 kg", "Bewertung": "4.4", "Groesse": "M", "Material": "95% Baumwolle, 5% Elasthan"},
    {"id": "1012", "Name": "Clean Code", "Beschreibung": "A Handbook of Agile Software Craftsmanship", "Preis": "45.50", "Lagerbestand": "40", "Kategorie": "Buecher", "BildURL": "/img/cleancode.jpg", "Hersteller": "Prentice Hall", "Gewicht": "0.8 kg", "Bewertung": "4.9", "Autor": "Robert C. Martin", "ISBN": "978-0132350884", "Seitenanzahl": "464", "Einband": "Taschenbuch"},
    {"id": "1013", "Name": "Der Herr der Ringe", "Beschreibung": "Gesamtausgabe", "Preis": "35.00", "Lagerbestand": "80", "Kategorie": "Buecher", "BildURL": "/img/hdr.jpg", "Hersteller": "Klett-Cotta", "Gewicht": "1.2 kg", "Bewertung": "5.0", "Autor": "J.R.R. Tolkien", "ISBN": "978-3608939842", "Seitenanzahl": "1296", "Einband": "Gebunden"},
    {"id": "1014", "Name": "1984", "Beschreibung": "Dystopischer Roman", "Preis": "12.00", "Lagerbestand": "110", "Kategorie": "Buecher", "BildURL": "/img/1984.jpg", "Hersteller": "Ullstein", "Gewicht": "0.3 kg", "Bewertung": "4.8", "Autor": "George Orwell", "ISBN": "978-3548234106", "Seitenanzahl": "400"},
    {"id": "1015", "Name": "Der Marsianer", "Beschreibung": "Rettet Mark Watney", "Preis": "15.90", "Lagerbestand": "35", "Kategorie": "Buecher", "BildURL": "/img/marsianer.jpg", "Hersteller": "Heyne", "Gewicht": "0.4 kg", "Bewertung": "4.7", "Autor": "Andy Weir", "ISBN": "978-3453315839", "Seitenanzahl": "512"},
    {"id": "1016", "Name": "Lavazza Qualita Rossa", "Beschreibung": "Kaffeebohnen 1kg", "Preis": "16.50", "Lagerbestand": "300", "Kategorie": "Lebensmittel", "BildURL": "/img/lavazza.jpg", "Hersteller": "Lavazza", "Gewicht": "1.0 kg", "Bewertung": "4.5", "Ablaufdatum": "2027-05-12", "Roestung": "Mittel"},
    {"id": "1017", "Name": "Lindt Excellence", "Beschreibung": "Dunkle Schokolade 85% Cacao", "Preis": "3.20", "Lagerbestand": "500", "Kategorie": "Lebensmittel", "BildURL": "/img/lindt.jpg", "Hersteller": "Lindt & Spruengli", "Gewicht": "0.1 kg", "Bewertung": "4.8", "Ablaufdatum": "2026-11-01", "Allergene": "Kann Spuren von Nuessen enthalten"},
    {"id": "1018", "Name": "Bio Olivenoel Extra Vergine", "Beschreibung": "Kaltgepresst aus Italien, 500ml", "Preis": "14.90", "Lagerbestand": "90", "Kategorie": "Lebensmittel", "BildURL": "/img/olive.jpg", "Hersteller": "Alnatura", "Gewicht": "0.8 kg", "Bewertung": "4.6", "Ablaufdatum": "2026-08-20", "Bio": "Ja"},
    {"id": "1019", "Name": "Victorinox Huntsman", "Beschreibung": "Schweizer Taschenmesser, Rot", "Preis": "39.00", "Lagerbestand": "150", "Kategorie": "Haushalt", "BildURL": "/img/vic.jpg", "Hersteller": "Victorinox", "Gewicht": "0.1 kg", "Bewertung": "4.9", "Garantie": "Lebenslang", "Funktionen": "15"},
    {"id": "1020", "Name": "Dyson V15 Detect", "Beschreibung": "Kabelloser Staubsauger", "Preis": "699.00", "Lagerbestand": "22", "Kategorie": "Haushalt", "BildURL": "/img/dyson.jpg", "Hersteller": "Dyson", "Gewicht": "3.1 kg", "Bewertung": "4.7", "Garantie": "2 Jahre", "Akkulaufzeit": "60 Minuten"},
]

for product in products:
    pid = product.pop("id")
    r.hset(f"product:{pid}", mapping=product)

print("Produkte erstellt.")

# 3. Bestellungen erstellen
orders = [
    {"id": "5001", "u_id": "1", "Bestelldatum": "2026-03-01", "Gesamtpreis": "3499.00", "Status": "bezahlt", "items": {"1001": "1"}},
    {"id": "5002", "u_id": "1", "Bestelldatum": "2026-03-10", "Gesamtpreis": "129.90", "Status": "versendet", "items": {"1009": "1"}},
    {"id": "5003", "u_id": "2", "Bestelldatum": "2026-02-15", "Gesamtpreis": "144.90", "Status": "abgeschlossen", "items": {"1006": "1", "1010": "1"}},
    {"id": "5004", "u_id": "3", "Bestelldatum": "2026-03-11", "Gesamtpreis": "45.50", "Status": "offen", "items": {"1012": "1"}},
    {"id": "5005", "u_id": "4", "Bestelldatum": "2026-01-20", "Gesamtpreis": "1515.50", "Status": "abgeschlossen", "items": {"1004": "1", "1016": "1"}},
    {"id": "5006", "u_id": "5", "Bestelldatum": "2026-03-08", "Gesamtpreis": "329.90", "Status": "versendet", "items": {"1008": "1"}},
    {"id": "5007", "u_id": "6", "Bestelldatum": "2026-03-05", "Gesamtpreis": "36.40", "Status": "bezahlt", "items": {"1017": "2", "1018": "2"}},
    {"id": "5008", "u_id": "7", "Bestelldatum": "2026-02-28", "Gesamtpreis": "699.00", "Status": "versendet", "items": {"1020": "1"}},
    {"id": "5009", "u_id": "8", "Bestelldatum": "2026-03-12", "Gesamtpreis": "2198.00", "Status": "offen", "items": {"1002": "2"}},
    {"id": "5010", "u_id": "9", "Bestelldatum": "2026-02-10", "Gesamtpreis": "119.90", "Status": "abgeschlossen", "items": {"1007": "1"}},
    {"id": "5011", "u_id": "10", "Bestelldatum": "2026-03-02", "Gesamtpreis": "358.00", "Status": "bezahlt", "items": {"1005": "1", "1019": "1"}},
    {"id": "5012", "u_id": "11", "Bestelldatum": "2026-01-05", "Gesamtpreis": "35.00", "Status": "abgeschlossen", "items": {"1013": "1"}},
    {"id": "5013", "u_id": "12", "Bestelldatum": "2026-03-09", "Gesamtpreis": "329.00", "Status": "versendet", "items": {"1003": "1"}},
    {"id": "5014", "u_id": "13", "Bestelldatum": "2026-03-11", "Gesamtpreis": "149.80", "Status": "offen", "items": {"1011": "3"}},
    {"id": "5015", "u_id": "14", "Bestelldatum": "2026-02-20", "Gesamtpreis": "27.90", "Status": "abgeschlossen", "items": {"1014": "1", "1015": "1"}},
    {"id": "5016", "u_id": "15", "Bestelldatum": "2026-03-06", "Gesamtpreis": "16.50", "Status": "bezahlt", "items": {"1016": "1"}},
    {"id": "5017", "u_id": "16", "Bestelldatum": "2026-01-30", "Gesamtpreis": "3898.00", "Status": "abgeschlossen", "items": {"1001": "1", "1002": "1", "1019": "1"}},
    {"id": "5018", "u_id": "17", "Bestelldatum": "2026-03-12", "Gesamtpreis": "99.90", "Status": "offen", "items": {"1006": "1"}},
    {"id": "5019", "u_id": "18", "Bestelldatum": "2026-02-25", "Gesamtpreis": "45.00", "Status": "versendet", "items": {"1010": "1"}},
    {"id": "5020", "u_id": "19", "Bestelldatum": "2026-03-04", "Gesamtpreis": "133.10", "Status": "bezahlt", "items": {"1009": "1", "1017": "1"}},
]

for order in orders:
    oid = order["id"]
    uid = order["u_id"]

    r.hset(
        f"order:{oid}",
        mapping={
            "Bestelldatum": order["Bestelldatum"],
            "Gesamtpreis": order["Gesamtpreis"],
            "Status": order["Status"],
        },
    )
    r.sadd(f"user:{uid}:orders", oid)
    r.hset(f"order:{oid}:items", mapping=order["items"])

print("Bestellungen und Relationen erstellt.")
print("Datenbank gefuellt")
