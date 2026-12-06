# Raus damit! — Sprechertext Regelvideo v0.11


## Titel

- Willkommen bei Raus damit! Dem Kartenspiel über den ganz normalen Wahnsinn in einer Softwarefirma. In wenigen Minuten erklären wir dir die Regeln, und am Ende die Erweiterung Change Request.

## Thema & Ziel

- Ihr arbeitet alle bei FIRMA, dem Hersteller von BIS: einem Betriebsinformationssystem mit GIS und vielen Fachmodulen für Versorger und Netzbetreiber.
- Ein Spiel dauert ein Geschäftsjahr, also vier Quartale. Wer danach die meisten Sterne hat, wird Mitarbeiter des Jahres.
- Aber Vorsicht: Bei jedem Service Release gehen Customizings kaputt. Wer viele Customizings hat, sammelt Tickets. Und die kosten am Ende Punkte.

## Die Mehrzweckkarte

- Das Herzstück ist die Mehrzweckkarte. Oben ist ein Mitarbeiter, unten ein Feature oder ein Fachmodul.
- Oben siehst du die Einstellungskosten im Kreis, die Rolle und die Fähigkeiten des Mitarbeiters.
- Unten stehen die Symbole des Features, seine Entwicklungskosten und seine Punkte.
- Jede Karte nutzt du auf genau eine von drei Arten. Erstens: einstellen. Dann arbeitet sie als Mitarbeiter in deinem Team.
- Zweitens: entwickeln. Dann kommt sie als Feature in dein Repo.
- Drittens: bezahlen. Jede Handkarte ist ein Geld wert. Um etwas zu bezahlen, wirfst du entsprechend viele andere Karten ab.

## Symbole

- Es gibt fünf Sparten: Strom, Gas, Wasser, Fernwärme und Telekommunikation. Auf den Karten stehen sie auf orangen Quadraten.
- Dazu vier Technikbereiche, auf blauen Kreisen: GIS, Fachanwendung, Schnittstellen und Außendienst.
- Außerdem: Datenmodelländerungen, Customizings, Tickets und natürlich Sterne.

## Aufbau

- Zum Aufbau legt ihr den BIS-Kern in die Mitte. Er liefert schon Strom, Wasser, GIS und Fachanwendung.
- Jede Person bekommt eine Rollenkarte, also ihre Abteilung. Zu zweit oder zu dritt zieht ihr zwei und behaltet eine. Zu viert gibt es eine Rolle, und zwei liegen zum Tauschen offen aus.
- Alle bekommen fünf Karten auf die Hand.
- In die Mitte kommen so viele Kundenverträge, wie Personen mitspielen, plus zwei. Das ist der Markt. Mindestens zwei davon dürfen nur Strom oder Wasser verlangen, damit ihr schon im ersten Quartal verkaufen könnt. Deckt so lange Kunden auf, bis das passt, und mischt den Rest zurück.
- Und drei Auszeichnungen zeigen, in welchen Kategorien es dieses Jahr Extrapunkte gibt.

## Deine Spielfläche

- Vor dir entstehen drei Reihen: dein Team, dein Repo und deine Kunden.
- Wichtig: BIS gehört allen. Der Kern und alle veröffentlichten Features in allen Repos bilden zusammen das Produkt. Alle dürfen alles verkaufen. Die Sterne eines Features bekommt aber, wer es entwickelt hat.

## Ein Quartal

- Jedes Quartal hat drei Phasen. Im Standup deckt ihr die Quartalskarte und ein Ereignis auf.
- Im Sprint macht ihr reihum je eine Aktion, bis alle drei Aktionen hatten. Zu zweit sind es vier.
- Im Review wird veröffentlicht, migriert und kassiert.
- Für die meisten Aktionen erschöpfst du einen Mitarbeiter: Du drehst ihn quer. Erst in der Retro wird er wieder bereit. Auch deine Rollenkarte zählt als Mitarbeiter.

## Aktionen

- Die Aktionen. Einstellen: Du legst eine Karte ins Team und zahlst ihre Kosten. Höchstens fünf Mitarbeiter. Du kannst auch befördern: Ein teurerer Mitarbeiter derselben Art ersetzt einen aus deinem Team, und du zahlst nur die Differenz, mindestens eine Karte.
- Entwickeln: Ein Standardentwickler mit passender Fähigkeit baut das Feature. Du zahlst die Kosten, und die Karte liegt quer bis zum nächsten Release.
- Verkaufen: Du nimmst einen Vertrag aus dem Markt. Dazu gleich ein Beispiel.
- Stunden buchen: Du ziehst eine Karte. Setzt du dafür einen Projektentwickler oder Berater ein, sind es zwei, denn deren Stunden sind abrechenbar.
- Tickets schließen: Ein Supportler entfernt deine Tickets. Einmal pro Quartal geht das sogar, ohne eine Aktion auszugeben.
- Standardisieren: Ein Standardentwickler entfernt ein Customizing von irgendeinem Vertrag, gegen eine Karte. Das bringt einen Stern.
- Außerdem kannst du eine Sonderfähigkeit mit dem Wort Aktion nutzen, oder passen.

## Verkaufen: ein Beispiel

- Ein Beispiel: Der Wasser- und Abwasserverband will Wasser, zweimal GIS, Fachanwendung und Außendienst. Im Produkt steckt bisher nur der BIS-Kern.
- Jede Sparte muss im Produkt sein, und Wasser ist da. GIS und Fachanwendung liefert der Kern auch. Es fehlen aber ein zweites GIS und der Außendienst.
- Fehlende Technik können Mitarbeiter abdecken. Für das zweite GIS setzt du einen Berater ein. Er konfiguriert nur, was BIS schon hat, und Schnittstellen nie.
- Außendienst hat BIS noch gar nicht. Den muss ein Projektentwickler programmieren, und auf den Vertrag kommt ein Customizing. Das bringt sofort Projekterlös, aber bei jedem Release Ärger.
- Du ziehst drei Karten Lizenzgebühr plus zwei Karten Projekterlös, also fünf. Danach zahlt der Vertrag jedes Quartal Wartung und bringt am Ende seine Sterne. Weil hier ein Gremium entscheidet, ist dieser Kunde allerdings erst ein Quartal nach dem Aufdecken zu haben.

## Review

- Im Review passiert zuerst das Service Release. Alle quer liegenden Features werden aufgerichtet und sind ab jetzt Teil von BIS. Doppeltes lohnt sich nicht: Ein Fachmodul für eine Sparte, die es schon gibt, zählt am Ende nur einen Stern. Ebenso ein Feature, dessen Technik BIS schon zweimal hat.
- Dann kommt die Migration. Für jedes deiner Customizings zahlst du eine Karte oder nimmst ein Ticket.
- War eine Datenmodelländerung im Release, wird es teuer: Jedes Customizing kostet doppelt, und alle, die Verträge haben, nehmen ein Ticket.
- Danach zahlt jeder Vertrag seine Wartung. Wer vier oder mehr Tickets hat, eskaliert und hat im nächsten Quartal eine Aktion weniger.
- In der Retro macht ihr alle Mitarbeiter bereit, werft auf sieben Handkarten ab und füllt den Markt auf. Wer die wenigsten Sterne auf dem Tisch hat, beginnt das nächste Quartal.

## Die vier Quartale

- Jedes Quartal hat eine Sonderregel. Im ersten gibt es Budget: Alle ziehen zwei Karten. Im zweiten ist Messezeit: ein Vertrag mehr im Markt.
- Im dritten Quartal ist Sommerurlaub: Ein Mitarbeiter fällt aus. Das vierte ist die Jahresendrallye: mehr Projekterlös und mehr Verträge. Aber jedes neue Customizing bringt ein Ticket, und migriert wird nur noch mit Tickets.

## Jahresabschluss

- Nach dem vierten Quartal ist Jahresabschluss. Du zählst die Sterne deiner Verträge und deines Repos, dazu deine Sternmarker.
- Jede gewonnene Auszeichnung bringt drei Sterne. Und für je drei Karten, die dir am Ende auf der Hand bleiben, gibt es einen Stern, als Ausgleich für unbezahlte Überstunden.
- Jedes Ticket kostet einen Stern. Wer die meisten Sterne hat, ist Mitarbeiter des Jahres. Alle anderen bekommen eine Tasse.

## Die Rollen

- Jetzt noch die Rollen. Jede Abteilung hat ihre eigene Stärke. Die Standardentwicklung entwickelt günstiger und sammelt Sterne. Die Projektentwicklung darf fehlende Sparten hinprogrammieren, für zwei Customizings, und kommt bei Datenmodell-Upgrades billiger weg.
- Der Vertrieb verkauft Fachmodule, die es noch gar nicht gibt, und bekommt beim Verkauf eine Karte extra. Die Beratung punktet mit sauberen Standardverträgen.
- Die Projektleitung macht Mitarbeiter wieder bereit und ignoriert Customizings bei der Migration. Und der Support kassiert mehr Wartung und schließt Tickets.

## Erweiterung: Change Request

- Und jetzt die Erweiterung Change Request. Sie bringt neue Kolleginnen und neue Kunden, aber keine neuen Regeln: Was eine Karte tut, steht auf der Karte. Mit Change Request könnt ihr auch zu fünft spielen.
- Vier neue Rollen: QS und Test, technische Projektleitung, Verwaltung und Produktmanagement. Mit der Erweiterung bekommen alle zwei Rollen und behalten eine, egal wie viele mitspielen.
- Zehn neue Kunden. Darunter Ingenieurbüros, die gar keine Sparte brauchen und deshalb früh verkaufbar sind, und IT-Dienstleister, die bei jedem Service Release ein Ticket bringen.
- Dazu neue Ereignisse und Auszeichnungen, vom Herbststurm bis zur Weihnachtsfeier. Ihr mischt sie einfach in die Stapel des Grundspiels.
- Wer mag, nimmt noch zwei Zusatzpakete dazu: geheime Zielvereinbarungen, die bei Spielende Sterne bringen, und Jahresmottos, die eine ganze Partie verändern.

## Abspann

- Das war's. Mischt die Karten, verteilt die Rollen, und dann: Raus damit!
