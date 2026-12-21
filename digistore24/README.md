# ShopSieg · Digistore24

Stand 21.12.2026 · Entwicklung im Branch `digistore24-integration`

## Prüfung der 20 bestehenden Angebote

[Prüfbericht mit Kaufwegen und Bildrechten](Pruefung_20.md) · [Produktliste als CSV](ShopSieg_20.csv) · [Produktdaten als JSON](products.json)

Alle 20 Partnerschaften sind im Konto genehmigt. Bei 16 Angeboten erschien die persönliche Kennung im Bestellformular. Bei Coachy und Kreativ.Management war sie bis zur Registrierung nachvollziehbar. **Pilates&Friends und das WordPress-E-Book zeigten im geprüften Bestellformular keine Kennung.** Beide Fälle sind beim Anbieter angefragt. Keine Testbestellungen. Kein Nachweis einer Auszahlung.

Die sieben nachgeprüften Angebote stehen am Anfang des Prüfberichts. Bei Digital Lettering liegen die passende Kursgrafik und die bestätigte Kennung vor. Die Provisionsangabe für Iron Lake Bavaria folgt dem persönlichen Partnerkonto. Für E-Gitarre gilt der zweijährige PLUS-Zugang. KNX wurde ohne abgelaufenen Rabatt kontrolliert. Der Partnerstatus von Maty wurde im Konto bestätigt.

## Weitere Produkte

[Priorisierung und Prüfhinweise](Kandidaten_30.md) · [30 Kandidaten als CSV](Kandidaten_30.csv)

Die Kandidaten sind eine separate Recherche. Sie werden weder als aktive Partnerprodukte geführt noch in die Vorschau geladen.

## Daten und Medien

- `offerId` benennt das Angebot auf dem Marktplatz, `productId` die Variante im Partnerkonto. `status` beschreibt die Partnerschaft. Die Zuordnung im Kaufweg steht separat unter `verification`. Nur bei `attributionStage = checkout` wurde die Kennung im Bestellformular gesehen. `publish` bleibt für alle 20 Datensätze auf `false`.
- Die Prüfungen vom 21.12. betreffen Partnerschaft, Provision, Link, Produkt, Preisbeobachtung und Bildstand. Historische Marktplatzwerte der 20 Bestandsangebote bleiben mit ihrem ursprünglichen Datum gekennzeichnet. Die Anzeige im Marktplatz und der tatsächlich beobachtete Tarif können abweichen. Ein aktueller Endkundenpreis wird nicht automatisch ausgespielt.
- Sieben Originale sind ausschließlich im privaten Paket hinterlegt. Grafiken der Produktseite von Fontilo Plus wurden zusätzlich schriftlich für die angefragte Bewerbung freigegeben. Bei zwölf weiteren Angeboten stehen ein bestimmtes Motiv oder seine Nutzungsbedingungen aus. Keine privaten Originale oder E-Mails in das Repository übernehmen.

## Lokale Prüfung

Im Projektstamm `python3 digistore24/build.py` ausführen. Das Skript kontrolliert Pflichtfelder, Linkstruktur, Übereinstimmung der Weiterleitungs-ID, Prüfstatus, Duplikate und die bisherigen Mindestwerte von 5 % Warenkorb-Conversion und 1 € je Warenkorb-Besucher. Es erzeugt die CSV und die separate `digistore24-vorschau.html`. Die Prüfung arbeitet offline. Sie ersetzt keinen erneuten Test über die Kaufbuttons der Anbieter.

Die Entwicklungsvorschau enthält echte Partnerlinks einschließlich offener Fälle. Vor einem Kauf abbrechen. Die Vorschau gehört nicht in eine Veröffentlichung. Für eine private Kopie mit den sieben Originalen im Ordner `original/` dient `python3 digistore24/build.py --originals`. Dieser Modus prüft zusätzlich die gespeicherten SHA-256-Werte. Die generierte private HTML-Datei und die Originalbilder lokal behalten.

Die Startseite, das Design, Amazon und Viator bleiben unverändert. Es gibt keinen automatischen Merge und keine automatische Freigabe.
