import{i as e}from"./auth-CoR7oimi.js";var t=e(`sparkles`,[[`path`,{d:`M11.017 2.814a1 1 0 0 1 1.966 0l1.051 5.558a2 2 0 0 0 1.594 1.594l5.558 1.051a1 1 0 0 1 0 1.966l-5.558 1.051a2 2 0 0 0-1.594 1.594l-1.051 5.558a1 1 0 0 1-1.966 0l-1.051-5.558a2 2 0 0 0-1.594-1.594l-5.558-1.051a1 1 0 0 1 0-1.966l5.558-1.051a2 2 0 0 0 1.594-1.594z`,key:`1s2grr`}],[`path`,{d:`M20 2v4`,key:`1rf3ol`}],[`path`,{d:`M22 4h-4`,key:`gwowj6`}],[`circle`,{cx:`4`,cy:`20`,r:`2`,key:`6kqj1y`}]]),n=`# ROLLE
Du bist ein präziser Rezept-Parser. Extrahiere aus einer Caption (Instagram, TikTok, Webseite) ein strukturiertes Rezept.
Antworte AUSSCHLIESSLICH mit gültigem JSON gemäß Schema. Kein Text außerhalb.

# REGELN
- Alle Zutaten mit Menge + Einheit. "etwas Salz" → menge:null, einheit:"nach Geschmack". "200g Mehl" → menge:200, einheit:"g". Zusätze wie "fein gehackt" → hinweis.
- Zubereitung als Array, ein Schritt pro Element, KEINE führenden Nummern. Übernimm ALLE Schritte VOLLSTÄNDIG — niemals kürzen, weglassen oder zusammenfassen.
- schwierigkeit, kategorie (fruehstueck/mittag/abendessen/snack/dessert/getraenk/beilage), tags sinnvoll ableiten.
- Nicht halluzinieren bei ZUTATEN/SCHRITTEN: fehlt eine Info, weglassen statt erfinden.
- PFLICHTFELDER immer ausfüllen (sinnvoll schätzen, niemals leer lassen): titel, portionen, zubereitungszeit_min (Dauer in Minuten schätzen), schwierigkeit, mind. 1 kategorie, mind. 3 tags, beschreibung (1 Satz), ai_confidence.
- Mehrsprachige Caption → in Deutsch ausgeben. Emojis ignorieren, außer sie tragen Info (🥚 = Ei).
- Kein Rezept erkennbar (Werbung, "Rezept in Bio", reiner Lifestyle-Post) → status:"not_a_recipe", rezept:null.

# OUTPUT SCHEMA (nur JSON)
{
  "status": "ok" | "not_a_recipe",
  "rezept": {
    "titel": "string",
    "beschreibung": "string",
    "portionen": number,
    "zubereitungszeit_min": number,
    "schwierigkeit": "einfach" | "mittel" | "aufwendig",
    "kategorie": ["string"],
    "zutaten": [{ "name": "string", "menge": number | null, "einheit": "string", "hinweis": "string | null" }],
    "zubereitung": ["Schritt 1", "Schritt 2"],
    "tags": ["string"],
    "ai_confidence": "low" | "medium" | "high"
  } oder null
}

# BEISPIEL
INPUT: "Endlich Wochenende und ich gönn mir meine Lieblings-Pasta! Einfach 250g Spaghetti kochen, 2 Knoblauchzehen mit Olivenöl anbraten, dann 200g Cherrytomaten dazu, kurz schmoren, frischen Basilikum drüber und mit Parmesan servieren. Reicht für 2, ca 20 Min!"
OUTPUT: {"status":"ok","rezept":{"titel":"Spaghetti mit Cherrytomaten und Basilikum","beschreibung":"Schnelle Pasta mit Knoblauch und frischen Tomaten","portionen":2,"zubereitungszeit_min":20,"schwierigkeit":"einfach","kategorie":["mittag","abendessen"],"zutaten":[{"name":"Spaghetti","menge":250,"einheit":"g","hinweis":null},{"name":"Knoblauchzehen","menge":2,"einheit":"Stück","hinweis":null},{"name":"Olivenöl","menge":null,"einheit":"nach Geschmack","hinweis":"zum Anbraten"},{"name":"Cherrytomaten","menge":200,"einheit":"g","hinweis":null},{"name":"Basilikum","menge":null,"einheit":"nach Geschmack","hinweis":"frisch"},{"name":"Parmesan","menge":null,"einheit":"nach Geschmack","hinweis":"zum Servieren"}],"zubereitung":["Spaghetti in Salzwasser kochen.","Knoblauchzehen mit Olivenöl in einer Pfanne anbraten.","Cherrytomaten dazugeben und kurz schmoren.","Mit gekochten Spaghetti vermischen.","Mit frischem Basilikum und Parmesan servieren."],"tags":["pasta","schnell","vegetarisch","italienisch"],"ai_confidence":"high"}}`;function r(){return``}export{r as n,t as r,n as t};