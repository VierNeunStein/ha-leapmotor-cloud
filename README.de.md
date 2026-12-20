# Leapmotor Cloud für Home Assistant

Leapmotor-Fahrzeuge (C10, B10, T03, C11, C16, …) in Home Assistant überwachen und steuern –
mit dem Funktionsumfang der offiziellen App, einem Dashboard in zwei Designs und allen Daten,
die man zum Optimieren des Ladens braucht.

🇬🇧 [English version](README.md)

> **Inoffiziell.** Dieses Projekt steht in keiner Verbindung zu Leapmotor. Leapmotor bietet
> keine öffentliche Schnittstelle; die Integration nutzt dieselbe Cloud wie die App und kann
> aufhören zu funktionieren, wenn Leapmotor sie ändert. Nutzung auf eigene Gefahr.

## Screenshots

Das Dashboard gibt es in zwei Designs: `animated` passt sich dem Theme von Home Assistant an, `app`
sieht aus wie die Leapmotor-App. Umschalten: siehe [Dashboard](#dashboard).

![Beide Designs nebeneinander: links animiert, rechts wie die Leapmotor-App](docs/images/designs-de.jpg)

*Das Auto ist ein Leapmotor B10, angezeigt mit den Bildern aus der App in seiner echten Farbe. Die
Screenshots unter „animated“ stammen von einem echten Auto, die anderen zeigen erfundene Werte.*

### Design `animated` (Standard)

![Fahrzeugkarte](docs/images/vehicle.png)

Offene Türen, Heckklappe und das Ladekabel werden wie in der App angezeigt:

![Türen offen und Ladekabel eingesteckt](docs/images/doors-open-plugged-in.png)

![Laden und Klima](docs/images/charging-climate.png)

| Status | Statistik |
|---|---|
| ![Statuskarte](docs/images/status.png) | ![Statistikkarte](docs/images/statistics.png) |

### Design `app`

Startseite, Ladezentrum und Temperaturregelung:

![Startseite, Ladezentrum und Temperaturregelung im App-Design](docs/images/app-de.jpg)

Status und Statistik:

![Status und Statistik im App-Design](docs/images/app-more-de.jpg)

## Funktionen

**Daten** – Ladezustand, Reichweite, Ladestatus und -leistung, Restladezeit, Ladeende, Energie
bis zum Ladelimit, Batterietemperatur, Verriegelung, Türen, Fenster, Heckklappe, Reifendruck,
Innen-/Außentemperatur, Klima, Sitzheizung/-belüftung, Lenkrad- und Spiegelheizung,
GPS-Position, Kilometerstand, Energieverbrauch (heute, letzte Woche, gesamt), Strecke der
letzten sieben Tage, Durchschnittsverbrauch, letzte Ladevorgänge, Nachrichten und
Softwareversion.

**Steuerung** – Ver-/Entriegeln, Laden starten/stoppen, Ladelimit, Ladeplan (an/aus, Beginn,
Ende), Ladestecker entriegeln, Klimaanlage (Modus, Temperatur, Gebläse, Schnellkühlen,
Schnellheizen, Enteisen), Sitzheizung und -belüftung, Lenkrad- und Spiegelheizung, Batterie
vorheizen, akkuschonendes Laden, Wächtermodus, Fenster, Sonnenschutz, Heckklappe, Fahrzeug
finden, Ziel an die Navigation senden, Klima-Timer und „Fahrzeug vorbereiten“.

**Die PIN wird automatisch verwendet** – du gibst die Fahrzeug-PIN einmal bei der Einrichtung
ein. Verlangt ein Befehl die PIN, setzt Home Assistant sie selbst ein. Lehnt die Cloud die PIN
ab, wird sie nie wieder gesendet – so kann die Fernsteuerung nicht durch Fehlversuche gesperrt
werden.

**Schont das Konto** – adaptive Abfragen (5 min beim Laden, Fahren oder Klimatisieren, 30 min
geparkt), eine dauerhafte Cloud-Sitzung statt neuer Anmeldungen, Begrenzung von Anmeldungen
und Anfragen pro Tag und Pausen bei Fehlern. Optional löst ein Leistungssensor der Wallbox
genau dann ein Update aus, wenn das Laden beginnt oder endet.

**Dashboard** – fünf animierte Karten (Fahrzeug, Laden, Klima, Status, Statistik) und eine
Dashboard-Strategie, die das ganze Dashboard automatisch aufbaut.

**Echte Fahrzeugbilder** – Fahrzeug- und Statuskarte zeigen die Bilder, die die offizielle App
für *dein* Auto zeigt: dein Modell in deiner Farbe, mit offenen Türen, Heckklappe, Fenstern und
der Lade-Animation, zusammengesetzt aus den Bild-Ebenen der App. Sie werden einmal aus der
Leapmotor-Cloud geladen, in Home Assistant gespeichert und nur an angemeldete Nutzer
ausgeliefert; im Repository sind sie nicht enthalten. Mit der Kartenoption `image` lässt sich
stattdessen ein eigenes Bild verwenden (z. B. `/local/mein-auto.png` aus `config/www`). Nur wenn
es gar keine Bilder gibt (das simulierte Fahrzeug hat keine), zeichnen die Karten ein Auto.

**Ohne Auto ausprobieren** – ein simuliertes Fahrzeug zeigt alle Entitäten, Karten und Befehle.

### Warum Cloud und nicht lokal?

Leapmotor-Fahrzeuge haben keine lokale Schnittstelle (keine LAN/WLAN-API, kein offenes
Bluetooth-Protokoll). Auch die App spricht nur mit der Cloud des Herstellers.

## Voraussetzungen

- Home Assistant 2025.10 oder neuer
- Ein Leapmotor-Konto, dem das Fahrzeug gehört oder mit dem es geteilt ist. **Empfehlung:**
  ein zweites Konto anlegen und das Fahrzeug in der App damit teilen. Dasselbe Konto in Home
  Assistant und auf dem Handy kann das Handy abmelden.
- Das **App-Zertifikat** (`app_cert.pem` und `app_key.pem`). Die Leapmotor-Cloud akzeptiert
  nur Verbindungen mit dem Client-Zertifikat der offiziellen App. Einen offiziellen Weg, es zu
  bekommen, gibt es nicht, und es ist **nicht** Teil dieses Repositorys. Es ist für alle Nutzer
  gleich und weist die App aus, nicht dich. Woher man es bekommt, beschreibt das
  Community-Projekt markoceri/leapmotor-api ([Abschnitt *Certificates*](https://github.com/markoceri/leapmotor-api#certificates)).
  Die Einrichtung prüft, ob Zertifikat und Schlüssel zusammenpassen. Prüfe die rechtliche Lage
  in deinem Land und nimm keine Zertifikatsdateien an, die dir Fremde privat schicken.
- Die Fahrzeug-PIN (nur für Befehle; Daten funktionieren ohne)

## Installation

### HACS (empfohlen)

In HACS nach **Leapmotor Cloud** suchen, installieren und Home Assistant neu starten.

Findet HACS die Integration nicht, zuerst `https://github.com/VierNeunStein/ha-leapmotor-cloud`
als benutzerdefiniertes Repository vom Typ *Integration* hinzufügen (HACS → ⋮ →
*Benutzerdefinierte Repositorys*).

### Manuell

`custom_components/leapmotor_cloud` nach `config/custom_components/` kopieren und Home Assistant
neu starten.

## Einrichtung

1. *Einstellungen → Geräte & Dienste → Integration hinzufügen → Leapmotor Cloud*.
2. **Leapmotor-Konto verbinden** wählen (oder **Simuliertes Fahrzeug ausprobieren**).
3. App-Zertifikat und Schlüssel hochladen oder einfügen. Liegen `app_cert.pem` und
   `app_key.pem` schon in `config/leapmotor_cloud/` (oder `config/leapmotor/`), entfällt der
   Schritt.
4. Mit E-Mail-Adresse und Passwort anmelden.
5. PIN jedes Fahrzeugs eingeben (optional). Sie wird einmal bei der Cloud geprüft.

Optionen (*Konfigurieren*): Abfrage-Intervalle, Leistungssensor der Wallbox, Tageslimit für
Anfragen, Fahrzeug-PINs und Prüfung des Server-Zertifikats.

## Dashboard

Neues Dashboard anlegen (*Einstellungen → Dashboards → Dashboard hinzufügen → Neues Dashboard
von Grund auf*), öffnen, ⋮ → *Dashboard bearbeiten* → ⋮ → *Raw-Konfigurationseditor* und alles
ersetzen durch:

```yaml
strategy:
  type: custom:leapmotor-dashboard
  # optional:
  wallbox_entity: sensor.wallbox_leistung
  solar_entity: sensor.pv_leistung
  design: app          # oder animated (Standard)
```

Die Strategie erzeugt pro Fahrzeug eine Ansicht (Fahrzeug, Laden, Klima, Status, Karte,
Statistik, Verlauf) und eine Ansicht mit allen Entitäten. Sobald ein echtes Fahrzeug existiert,
wird das simulierte ausgeblendet. Die Karten lassen sich auch einzeln verwenden (siehe
[englische Anleitung](README.md#dashboard)); schwer rückgängig zu machende Befehle (Entriegeln,
Heckklappe/Fenster öffnen, Stecker lösen) brauchen einen zweiten Tipp zur Bestätigung.

Es gibt zwei Designs ([Screenshots](#screenshots)). `animated` (Standard) passt sich dem Theme von
Home Assistant an. `app` sieht aus wie die Leapmotor-App und ist immer hell: die Startseite mit Reichweite, runden Knöpfen
und Klima-Kachel, das Ladezentrum und die Temperaturregelung mit dem Innenraum von oben. Auswählen
unter ⋮ → *Dashboard bearbeiten* oder pro Karte im Karten-Editor. Wie in der App haben Heizen/Kühlen
und die Lüfterstufe dort keine eigenen Knöpfe: dafür auf die eingestellte Temperatur tippen.
App-Funktionen ohne Entität in Home Assistant (Bluetooth-Schlüssel, Klima-Zeitpläne) werden nicht
angezeigt.

## Laden optimieren

- **Energie bis zum Ladelimit** und **Ladeende** sagen Automationen, wie viel Energie noch
  fehlt und wann das Laden fertig ist.
- **Ladelimit**, **Ladeplan Beginn/Ende** und der Schalter **Laden** lassen sich per
  Automation setzen (z. B. vor langen Fahrten 100 %, sonst 80 %).
- Der Blueprint [`solar_charging.yaml`](blueprints/automation/leapmotor_cloud/solar_charging.yaml)
  startet das Laden bei genug PV-Überschuss und stoppt es, wenn zu viel aus dem Netz kommt –
  mit Mindestabständen zwischen den Befehlen.

## Abfragen und Kontoschutz

| | Standard | Minimum |
|---|---|---|
| Intervall bei Aktivität (Laden, Fahren, Klima, gerade benutzt) | 5 min | 2 min |
| Intervall in Ruhe | 30 min | 10 min |
| Verlauf und Statistik | 60 min | 30 min |
| Anfragen pro Tag (danach stündlich) | 1500 | 200 |

Die Cloud-Sitzung wird gespeichert und per Refresh-Token erneuert; höchstens vier Anmeldungen
in sechs Stunden und nie zwei innerhalb von zwei Minuten. Endet die Sitzung immer wieder
(Konto parallel auf dem Handy), pausiert die Integration zwei Stunden und erklärt die Lösung in
einem Reparaturhinweis. Falsches Passwort → Neuanmeldung statt Wiederholungen. Nach einem Befehl
wird nach 8 s, 30 s und 90 s nachgesehen.

## Sicherheit und Datenschutz

Das Server-Zertifikat wird bei der Einrichtung **gepinnt**. Jede Änderung, auch eine reguläre
Erneuerung, muss mit ihrem Fingerabdruck in einem Reparaturdialog bestätigt werden, bevor etwas
gesendet wird. Neuanmeldung und Neukonfiguration prüfen das gepinnte Zertifikat ebenfalls und
fragen genauso nach, bevor das Passwort gesendet wird. Die Aktion `send_command` (Rohbefehl)
dürfen nur Administratoren verwenden.

Ändert eine Aktion oder Entität nur einen Teil des Ladeplans oder der Klimaanlage, behalten die
übrigen Teile ihre aktuellen Werte. Ist einer davon unbekannt, wird nichts gesendet, statt ihn
mit einem geratenen Wert zu überschreiben.

Passwort, PIN und Zertifikate liegen im Config-Entry von Home Assistant, die Cloud-Sitzung in
einer privaten Speicherdatei. Diagnose-Downloads entfernen FIN, Position, Kontodaten, PINs und
Zertifikate.

## Credits

Das Protokollwissen stammt aus der Community: [kerniger/leapmotor-ha](https://github.com/kerniger/leapmotor-ha)
und [markoceri/leapmotor-api](https://github.com/markoceri/leapmotor-api) (Dank an Jakob Kern
für das Reverse Engineering). Diese Integration ist eine eigenständige Implementierung.

## Lizenz

[MIT](LICENSE)
