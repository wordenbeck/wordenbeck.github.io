# wordenbeck.github.io

Portfolio von Thomas Wordenbeck: Produkte für den eigenen Alltag und für Menschen im Umfeld.

- Texte (DE/EN) und Projektdaten: `content.js`
- Aufbau und Aussehen: `assets/` (`app.js` Startseite, `glas-ui.js` Projekt-, Warum- und Über-mich-Seite, `core.js` gemeinsame Helfer)
- Seiten neu erzeugen: `python3 _build/make-pages.py`
- Kachelbilder der Startseite neu erzeugen (nach jedem neuen Bild): `python3 _build/make-thumbs.py`
- Demo-Kopien der Apps neu erzeugen: `python3 _build/make-demos.py`
- Mahlzeit-Demo bauen: siehe `_build/mahlzeit/vite.config.mjs`
- Verlauf der Gestaltung: `HISTORIE.md` (alter Stand in Git: Markierung `v1`, Entwürfe im Zweig `historie`)

Rezeptfoto im Mahlzeit-Screen (`img/v2/mahlzeit-rezept-foto.jpg`): Sara Dubler, Unsplash-Lizenz.
Unscharfe Profilfotos auf „Über mich“ (`img/ueber-mich/fake-1.jpg`, `fake-2.jpg`): Unsplash (photo-1494790108377-be9c29b29330, photo-1507003211169-0a1dd7228f2d), Unsplash-Lizenz.

## Zwei Looks

„Ruhig“ ist der Standard, „Bühne“ (`assets/buehne.css`) zeigt jedes Projekt in seiner eigenen Farbe und Schrift. Umgeschaltet wird im Kopf jeder Seite und über den Projekten (`lookButtons` in `assets/glas-ui.js`), die Wahl merkt sich der Browser. Soll „Bühne“ der Standard werden, reicht eine Änderung an `THEME_JS` in `_build/make-pages.py`. Neues Projekt: Farbwelt in `buehne.css` ergänzen.
