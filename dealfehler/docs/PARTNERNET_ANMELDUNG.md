# Amazon PartnerNet – Anmeldung „DealFehler“ (Ausfüllhilfe)

Die Anmeldung musst du selbst abschicken: Du bestätigst dabei deine Identität (Telefon-PIN), deine Steuer- und
Zahlungsdaten und akzeptierst den Partnervertrag. Alles andere kannst du unten kopieren.

> Ehrlich bleiben: Amazon prüft die angegebenen Kanäle. Nur Kanäle eintragen, die schon existieren.
> Fehlende Kanäle später unter *Konto → Website- und Mobile-App-Liste* ergänzen.

## Schritt 1 – Kontoinformationen
Deine echten Daten (Name des Zahlungsempfängers, Anschrift, Telefonnummer). Als Hauptansprechpartner dich selbst.

## Schritt 2 – Website- und Mobile-App-Liste
Eintragen (nur was bereits existiert):
```
https://www.instagram.com/dealfehler
https://www.pinterest.de/dealfehler
https://t.me/dealfehler
https://www.DEINE-DOMAIN.de
```
WhatsApp-Kanal-Link ebenfalls eintragen, sobald der Kanal angelegt ist.

„Sind Ihre Websites oder Apps auf Kinder unter 13 Jahren ausgerichtet?“ → **Nein**

## Schritt 3 – Profil

**Bevorzugte Partner-ID (Store-ID):** `dealfehler` (Amazon hängt `-21` an). Falls vergeben: `dealfehlerde` oder `dealfehler0`.

**Worum geht es auf Ihren Websites und mobilen Apps?**
```
DealFehler stellt täglich ausgewählte Angebote und auffällig günstige Preise auf Amazon.de vor – vor allem aus Technik, Haushalt, Werkzeug, Küche, Garten, Gaming, Baby & Kind, Auto, Sport und Drogerie. Jeder Deal wird gegen unsere eigene Preishistorie der letzten 90 Tage geprüft, damit nur echte Preissenkungen gezeigt werden (keine UVP-Vergleiche). Die Deals erscheinen mit Preis-Zeitstempel und eigener Grafik auf unserer Website sowie auf Instagram, Pinterest, Telegram und in unserem WhatsApp-Kanal. Alle Partnerlinks sind als Werbung gekennzeichnet.
```

**Themen:** Elektronik & Computer · Haus & Garten · Baumarkt · Küche · Games · Baby · Auto & Motorrad · Sport & Freizeit · Drogerie & Körperpflege

**Art der Websites/Apps:** die Option für *Angebote/Gutscheine/Preisvergleich* (falls nicht vorhanden: *Blog* bzw. *Social Media*)

**Wie generieren Sie Traffic?** Social Media · Suchmaschinenoptimierung (SEO) · E-Mail/Newsletter nur auf eigene Website (siehe COMPLIANCE.md)

**Wie nutzen Sie Ihre Websites und Apps, um Einnahmen zu generieren?** Affiliate-Marketing

**Wie erstellen Sie normalerweise Links?** Eigene Software/Tools (automatisch erzeugte Produktlinks mit Partner-ID)

**Gesamtzahl der monatlichen Besucher:** ehrlich die aktuelle Zahl wählen (zu Beginn meist die kleinste Stufe)

**Hauptgrund für den Beitritt:**
```
Ich möchte meinen Followern geprüfte Angebote von Amazon.de mit Partnerlinks empfehlen und über Provisionen meine Deal-Plattform DealFehler finanzieren.
```

## Schritt 4 – Identitätsprüfung
Telefonnummer eingeben → Anruf/SMS → PIN eingeben. Partnervertrag lesen und akzeptieren.

## Schritt 5 – Danach (im PartnerNet-Konto)
1. **Steuer- und Zahlungsinformationen** hinterlegen (sonst keine Auszahlung).
2. **Tracking-IDs anlegen** (*Konto → Tracking-IDs verwalten*): `dealfehler09ig-21`, `dealfehler09pin-21`, `dealfehler09tg-21`, `dealfehler09wa-21`, `dealfehler09web-21` (Namen nach Verfügbarkeit).
3. In die `.env` auf dem Server:
   ```
   AMAZON_PARTNER_TAG=dealfehler09-21
   AMAZON_CHANNEL_TRACKING_IDS=instagram=dealfehler09ig-21,pinterest=dealfehler09pin-21,telegram=dealfehler09tg-21,whatsapp=dealfehler09wa-21,website=dealfehler09web-21
   ```
4. **Frist:** Innerhalb von 180 Tagen müssen qualifizierte Verkäufe erzielt werden, sonst wird das Konto geschlossen (Bedingungen im Konto prüfen). Danach ist auch der Zugang zur Creators API möglich.
5. In jedem Profil (Instagram-Bio, Pinterest, Kanäle) den Hinweis „Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.“ und einen Impressums-Link setzen.

## Status
- [x] Anmeldung abgeschlossen – Partner-ID: **dealfehler09-21**
- [ ] Zahlungs- und Steuerinformationen
- [ ] Tracking-IDs je Kanal angelegt
