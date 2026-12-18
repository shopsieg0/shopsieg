# ShopSieg · Digistore24

Stand 18.12.2026. Nur Entwicklung. Alle 20 Angebote haben einen im Konto bestätigten Link. Es wurden weder Bestellungen noch Zuordnungs- oder Auszahlungstests durchgeführt. Die Kennzahlen sind historische Plattformwerte. Der Cartwert bezieht sich auf den Warenkorb und erlaubt keine Prognose je Websitebesucher.

## Vorschau

Im Projektstamm `digistore24-vorschau.html` lokal öffnen. Die Vorschau enthält echte Werbelinks. Sie verwendet die unveränderten Kategorie-Symbolbilder und CSS-Regeln der Startseite. Die zusätzlichen Kacheln stehen nach den vorhandenen Angeboten. Die Reiseseite bleibt unangetastet. Die Vorschau ist nicht von der Startseite verlinkt. Noindex ist kein Zugriffsschutz.

## Erweiterung

1. Einen Datensatz in `products.json` ergänzen. Angebots-ID und Ziel-ID können verschieden sein. Den vollständigen persönlichen Link aus dem Konto kopieren. Das Fragment bei direkten Links muss erhalten bleiben.
2. Aktuelle EUR-Werte, deutschsprachiges Ziel, Zahlungsmodell, Partnerstatus, Kennzeichnung und Bildrechte prüfen. Provisionswerte und Endkundenpreise getrennt halten.
3. Im Projektstamm `python3 digistore24/build.py` ausführen. Das Skript erzeugt die CSV und die separate Vorschau aus dem aktuellen HTML. Es überschreibt weder die Startseite noch die Reiseseite. Kontrolliert werden Pflichtfelder, IDs, Linkform, Duplikate, 5 % Conversion und 1 EUR pro Cartbesucher. Unterhalb der Schwellen bricht der Lauf ab. Keine automatische Löschung, Aktivierung oder Veröffentlichung.
4. Mobil und am Desktop vergleichen. Vor einer Veröffentlichung Affiliate-Zuordnung, Zielseiten, Cookie- und Datenschutzhinweise, Bildfreigaben und Zugänglichkeit prüfen. Keine echten Käufe zum Testen. Kein automatischer Merge.

## Medien

Nur das private Paket enthält sieben Originaldateien. Im lokalen Paket mit `python3 digistore24/build.py --originals` erneut erzeugen. Das Skript verifiziert die Dateiprüfsummen und verknüpft die Motive mit dem jeweiligen Partnerlink. Die Partnerfreigaben beziehen sich auf die Bewerbung des einzelnen Angebots. Die Weitergabe als öffentliches Bildarchiv ist nicht abgesichert. Originaldateien, fremde Gesichter und Inhalte anderer Kurse nicht ungeprüft übernehmen. Die übrigen Produkte verwenden die vorhandenen Symbolbilder. Partnerquellen und offene Fragen stehen in der CSV und im JSON.

## Offene Prüfungen

Iron Lake nennt im Text 30 % und im Datenfeld 40 %. Coachy zeigte eine englische Seite. Bei E-Gitarre, WordPress und KNX die Angebotsvariante oder Preisaktualität prüfen. Keine deutschen Kassenzuschüsse für Österreich versprechen. Bei Maty hat Digistore24 den Link trotz angekündigter persönlicher Prüfung sofort ausgegeben. Kein API-Schlüssel, Importdienst oder automatischer Versand eingerichtet. Live-Abruf und Nutzungsrechte sind vor einer späteren Synchronisierung zu verifizieren.
