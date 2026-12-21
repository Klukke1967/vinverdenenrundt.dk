#!/usr/bin/env python3
"""
scripts/upgrade_top10_articles.py
Udfører opgradering og oprydning af de 10 nøgleartikler for VinVerdenenRundt:
- Gruppe A: 2 dubletter slettes fra indekset og 301-redirectes
- Gruppe B: 2 tabte artikler (McLaren Vale & Sydrhône) genoplives med dybde
- Gruppe C: 6 ultrakorte artikler udvides massivt med terroir, gastronomi og interne links
"""

import os
import json
import subprocess

BASE_DIR = "/Users/agenten/vinverdenenrundt"
CONTENT_DIR = os.path.join(BASE_DIR, "content", "articles")
DATA_FILE = os.path.join(BASE_DIR, "data", "articles_index.json")

# 1. Håndter Gruppe A: Slet dubletter
delete_slugs = [
    "vin-til-julemad-hvad-skal-du-servere-til-and-flaeskesteg-og-risalamande",
    "alternativer-vin-til-jule-middagen-de-skjulte-julevine-fra-syd"
]

for s in delete_slugs:
    md_file = os.path.join(CONTENT_DIR, f"{s}.md")
    if os.path.exists(md_file):
        os.remove(md_file)
        print(f"🗑️  Fjernede markdown: {s}.md")

with open(DATA_FILE, "r", encoding="utf-8") as f:
    articles = json.load(f)

articles = [a for a in articles if a.get("slug") not in delete_slugs]
print(f"📋 articles_index.json har nu {len(articles)} artikler efter sletning af 2 dubletter.")

# 2. Definer indhold for de 8 artikler (Gruppe B & Gruppe C)
ARTICLES_UPGRADE = {
    # GRUPPE B: Genopliv
    "mclaren-vale-vin-magi-en-dybdegaaende-guide-til-topvine-og-historien-bag-australiens-vinparadis": {
        "title": "McLaren Vale: Guide til topvine, historiske vinstokke og Australiens vinparadis",
        "category": "Rødvin",
        "tags": ["australien", "mclaren vale", "shiraz", "grenache", "rødvin", "terroir"],
        "featured_image": "/images/australien-vin.jpg",
        "excerpt": "Dyk ned i McLaren Vale i South Australia. Oplev hvorfor over 100 år gamle vinstokke, havbriser og geologisk mangfoldighed skaber Australiens mest balancerede vine.",
        "body": """McLaren Vale, beliggende blot 45 minutters kørsel syd for Adelaide i South Australia, er en af verdens mest dynamiske og fascinerende vinregioner. Hvor Barossa Valley mod nord ofte forbindes med monumentale, muskuløse og fadprægede bulderbasser, repræsenterer McLaren Vale en anden filosofi: Her mødes intens sol og over 100 år gamle vinstokke med kølende vinde fra havet, hvilket skaber en sjælden balance mellem koncentration, frisk syre og mineralsk præcision.

Området har en ubrudt vinhistorie, der går tilbage til 1838, hvor de første vinstokke blev sat af britiske nybyggere. I dag er regionen et forbillede for bæredygtig og biodynamisk vinavl, hvor historiske familieejede vingårde arbejder side om side med innovative vinmagere.

---

## Terroir, Jordbund & Geografi: Havets indflydelse og ældgammel geologi

McLaren Vale er indrammet af den barske kystlinje ved Gulf St Vincent mod vest og Mount Lofty Ranges mod øst. Denne placering skaber et decideret maritimt middelhavsklima:

* **De kølende havbriser:** Om eftermiddagen fejer en frisk brise – lokalt døbt *"The Gulf St Vincent Breeze"* – ind over vinmarkerne. Den dæmper den bagende sommervarme og sikrer kølige nætter, hvilket forhindrer druerne i at koge over og bevarer den livsvigtige naturlige frugtsyre.
* **Geologisk kludetæppe:** McLaren Vale regnes for en af verdens mest geologisk komplekse regioner med mere end 40 distinkte jordbundstyper, der varierer fra 550 millioner år gammel skifer og sandsten til rødbrun lerjord (*terra rossa*) og sandede skråninger. Vinmarker plantet i det dybe sand (såsom i sub-regionen Blewitt Springs) frembringer bemærkelsesværdigt florale, finkornede og aromatiske vine, mens de tunge lerjorde i de lavere liggende områder giver massiv krop og mørk frugtdybde.

---

## Druerne: Fra ældgamle Shiraz-stokke til Grenache-renæssancen

McLaren Vale er hjemsted for nogle af klodens ældste uindpodede vinstokke, der overlevede vinluseepidemien (*phylloxera*):

1. **Shiraz:** Regionens ubestridte flagskib. Hvor [nordrhône-syrah](/en-rejse-gennem-nordrhones-vin-historie/) er præget af hvid peber og råt kød, leverer McLaren Vale-shiraz en overdådig profil af modne brombær, blåbær, mørk chokolade, lakrids og kold aske. De bedste producenter undgår overdreven ny amerikansk eg og lader i stedet den rå frugt og de finkornede tanniner tale.
2. **Grenache (Regionens sande juvel):** De seneste år har McLaren Vale gennemgået en sand Grenache-revolution. Gamle, knortede buskvinstokke (*bush vines*) plantet i slutningen af 1800-tallet og starten af 1900-tallet giver vine med en hypnotiserende elegance, der ofte sammenlignes med stor Pinot Noir eller Châteauneuf-du-Pape: Vilde hindbær, tørret lavendel, hvid peber og en rank, mineralsk nerve.
3. **Mourvèdre (Mataro) og Cabernet Sauvignon:** Mourvèdre bruges både i klassiske GSM-blends (Grenache-Shiraz-Mourvèdre) og som enkeltdruevin med animalsk kant, læder og jordnoter.

---

## Smagsprofil & Karakteristik

Når du hælder en stor McLaren Vale-rødvin i glasset, mødes du af:
* **Farve:** Dyb granatrød med violette reflekser i ungdommen, der udvikler varme teglfarvede kanter med årene.
* **Aroma:** Modne solbær, brombærmarmelade, ristede kaffebønner, eukalyptus, mynte og et strejf af havsalt og flint.
* **Gane:** Fyldig og viskøs krop, men båret af en bemærkelsesværdig saftighed. Tanninerne er modne og afrundede uden den aggressive tørhed, man kan finde i unge europæiske vine. Eftersmagen er lang og krydret med varmende alkohol (typisk 14–15%), der dog er pakket flot ind i frugtkoncentration.

---

## Gastronomi & Servering

De rige og aromatiske vine fra McLaren Vale kræver mad med tilsvarende smagsintensitet:
* **Grillet kød & BBQ:** Grillet lammekølle med rosmarin og hvidløg, langtidsrøget oksebryst (*brisket*) eller flamberet peberbøf.
* **Efterårets simreretter:** En kraftig oksehaleragout eller braiserede svinekæber med bagte rodfrugter.
* **Serveringstemperatur:** Serveres ideelt ved **16–17 grader**. Pas på med at servere vinen for varm; ved stuetemperatur (21–22 grader) vil den høje alkohol dominere aromabilledet. Giv gerne flasken 1 times luft på karaffel forinden.

---

## Klaus' Vurdering & Producenter at Søge Efter

McLaren Vale er et af de områder, der modbeviser enhver fordom om, at oversøisk vin mangler terroir. De gamle Grenache- og Shiraz-marker i Blewitt Springs og Seaview leverer noget af den mest sjælfulde vin på den sydlige halvkugle.

Søg især efter benchmark-producenter som **d'Arenberg** (ikoniske *The Dead Arm Shiraz*), **Clarendon Hills**, **Yangarra Estate** (biodynamisk mesterklasse på Grenache) og **Bekkers Wine**. Det er vine med et lagringspotentiale på 10–20 år, der med alderen udvikler en fascinerende kompleksitet af tobak, trøffel og tørret frugt."""
    },

    "udforsk-vin-fra-det-sydlige-rhone-en-rejse-gennem-solskin-og-smag": {
        "title": "Udforsk det sydlige Rhône: En komplet guide til terroir, druer og de 16 Cru-landsbyer",
        "category": "Rødvin",
        "tags": ["rhone", "sydrhone", "grenache", "chateauneuf du pape", "cotes du rhone", "terroir"],
        "featured_image": "/images/laudun.jpg",
        "excerpt": "Fra Châteauneuf-du-Pape til Gigondas og de 16 Côtes du Rhône Villages. Lær hvorfor mistralvinden, rullesten og Grenache gør Sydrhône til et gastronomisk mekka.",
        "body": """Hvor det nordlige Rhône er en smal, kølig kløft domineret af stejle granitskrænter og ren Syrah, åbner [det sydlige Rhône](/rhone-til-julebordet-fra-cotes-du-rhone-til-chateauneuf-du-pape/) sig op i et vidtstrakt, solbeskinnet amfiteater af vinstokke, cypresser, lavendelmarker og ældgamle olivenlunde. 

Sydrhône står for over 90 % af den samlede vinproduktion i Rhône-dalen, og spændvidden er enorm: Fra saftige, ukomplicerede hverdagsvine under AOC Côtes du Rhône til verdensberømte kælderskatte fra Châteauneuf-du-Pape, Gigondas og Vacqueyras. Fællesnævneren er en generøs frugtfylde, provencalsk krydderi og en uovertruffen gastronomisk anvendelighed.

---

## Terroir, Jordbund & Geografi: Mistralen og de berømte rullesten

Klimaet i det sydlige Rhône er rent middelhavsklima med over 2.700 solskinstimer om året, varme, tørre somre og milde vintre. Terroiret formes af to altoverskyggende naturkræfter:

1. **Mistralvinden:** Den berømte, tørre nordenvind, der blæser ned gennem Rhônedalen med op mod 100 km/t. Mistralen fungerer som naturens egen føntørrer: Den renser vinmarkerne for fugt efter regn, forhindrer svampesygdomme og råd, og gør, at Sydrhône har en af de højeste andele af økologisk og biodynamisk vinavl i hele Frankrig. Samtidig tvinger vinden vinstokkene til at udvikle dybe rødder for at modstå tørken.
2. **Galets Roulés (De store rullesten):** Særligt berømte i Châteauneuf-du-Pape, men udbredt i store dele af regionen. Disse glatslebne kvartsitsten blev ført med smeltevandet fra Alperne under istiden. Om dagen opsuger stenene solens varme, og om natten afgiver de den langsomt til vinstokkene. Det sikrer optimal fysiologisk modenhed for druerne – selv i køligere efterårsmåneder.
3. **Kalksten og safranfarvet mergel:** På de højere liggende skråninger mod øst – nær bjergkæden *Dentelles de Montmirail* ved Gigondas og Beaumes-de-Venise – erstattes rullestenene af kalkstensskrænter og mergel. Her bevares en bemærkelsesværdig syre og mineralitet, der balancerer den sydlige sol.

---

## Druerne: Grenache som konge over det provencalske blend

Mens Nordrhône næsten udelukkende tillader enkeltdruevine, er Sydrhône blendeds absolutte højborg:

* **Grenache Noir (Hjertet):** Udgør rygraden i næsten alle røde vine (ofte 60–80 %). Grenache elsker varme og tørke og bidrager med høj alkohol, lavt tanninindhold og overdådige noter af modne kirsebær, vilde jordbær, tørrede figner og hvid peber.
* **Syrah (Farve og struktur):** Tilfører mørk farve, faste tanniner og kølige noter af viol, brombær og sort peber.
* **Mourvèdre (Ryggrad og alder):** Kræver maksimal varme for at modne. Bidrager med dybde, læder, vildt og faste tanniner, der gør vinene ekstremt lagringsdygtige.
* **Cinsault og Carignan:** Cinsault giver friskhed, lethed og røde bær (særligt i rosé og lettere rødvine), mens Carignan tilfører syre og rustik kant.

---

## Kvalitetshierarkiet: Fra basis til de 16 Cru-toppe

For at navigere i Sydrhônes vinverden skal man kende pyramiden:

1. **AOC Côtes du Rhône:** Regionens brede fundament. Saftige, drikkevenlige vine med masser af umiddelbar frugtcharme.
2. **AOC Côtes du Rhône Villages:** Druer fra udvalgte kommuner med lavere høstudbytte og højere krav til alkohol og modenhed.
3. **AOC Côtes du Rhône Villages med bynavn (De navngivne landsbyer):** Landsbyer som [Cairanne](/cairanne-en-charmerende-vinby-i-rhone-dalen/), [Laudun](/vinene-fra-laudun/), [Rasteau](/vin-fra-rasteau-2/), Roaix og Sablet, der har dokumenteret et særligt højt niveau.
4. **De selvstændige Cru-appellationer:** Toppen af kransekagen, der har gjort sig fortjent til eget appellationsnavn:
   * **Châteauneuf-du-Pape:** Pavens historiske sommerresidens. Komplekse, monumentale vine godkendt med op til 13 forskellige druesorter.
   * **Gigondas:** Kraftfuld, mørk og pebret; ofte kaldt Châteauneuf-du-Papes modige lillebror.
   * **Vacqueyras:** Mere rustik, animalsk og frugtdrevet.
   * **Lirac og Tavel:** Beliggende på flodens højre bred. Tavel er Frankrigs eneste rene rosé-Cru, mens Lirac leverer fremragende value-for-money på både rød og hvid.

---

## Gastronomi & Servering

Sydrhône er skabt til det rustikke køkken og varme krydderier:
* **Det provencalske køkken:** Lammeragout med rosmarin, timian og hvidløg (*herbes de provence*), ratatouille og grillede pølser.
* **Vinterens simreretter:** Boeuf Daube Provencale (oksekød simret i rødvin med appelsinskal og oliven).
* **Servering:** Rødvinene nydes bedst ved **15–17 grader**. Pas på med for varme glas, da Grenache hurtigt kan virke sprittet ved over 19 grader."""
    },

    # GRUPPE C: Udvid de 6 vigtigste
    "det-franske-grand-cru-system-forklaret": {
        "title": "Det franske Grand Cru-system forklaret: Fra Bourgogne og Bordeaux til Champagne og Alsace",
        "category": "Viden om vin",
        "tags": ["grand cru", "aoc", "bourgogne", "bordeaux", "champagne", "klassifikation"],
        "featured_image": "/images/AOC_winemag.png",
        "excerpt": "Hvad betyder Grand Cru egentlig på en fransk vinflaske? Forstå de afgørende forskelle mellem Bourgogne, Bordeaux 1855, Champagne og Alsace én gang for alle.",
        "body": """Ordene *Grand Cru* er blandt de mest magtfulde og prestigefyldte i hele vinens verden. For mange forbrugere er det et universelt kvalitetsstempel, der signalerer sublim smag og høj pris. 

Men her opstår en af de største misforståelser i vinverdenen: **Grand Cru betyder ikke det samme i Frankrigs forskellige vinregioner.** 

Hvor Grand Cru i Bourgogne refererer til en mikroskopisk, præcist afgrænset plet jord (terroir), refererer det i Bordeaux til et specifikt slot (brand), i Champagne til en hel landsby, og i Saint-Émilion til en standardiseret appellation. Uden denne viden risikerer man at betale overpris for en etiket, der lover mere, end indholdet kan bære. 

Lad os gennemgå de fire vigtigste franske klassifikationer skridt for skridt.

---

## 1. Bourgogne: Terroirets ypperste hierarki

I [Bourgogne](/vin-fra-bourgogne/) er klassifikationen udelukkende bundet til **jorden**, ikke til producenten eller slottet. Munkene kortlagde i middelalderen mikroklimatiske forskelle ned til få meter, og dette system danner i dag rygraden i AOC-hierarkiet:

1. **Régionale (Bourgogne Rouge/Blanc):** Druer fra hele regionen.
2. **Village (f.eks. Gevrey-Chambertin, Meursault):** Druer fra en specifik kommune.
3. **Premier Cru (1er Cru):** Særligt velplacerede enkeltmarker med perfekt hældning og dræning (fx *Meursault 1er Cru Charmes*).
4. **Grand Cru:** Den absolutte top (udgør under 1,5 % af Bourgognes samlede produktion). Der findes kun 33 Grand Cru-vinmarker i hele Bourgogne (f.eks. *Romanée-Conti*, *Chambertin*, *Clos de Vougeot*, *Le Montrachet*).

*Vigtig detalje:* Flere forskellige vinbønder kan eje parceller på den samme Grand Cru-mark. En Grand Cru-flaske fra en middelmådig producent kan derfor sagtens smage dårligere end en Premier Cru fra en stjerneproducent.

---

## 2. Bordeaux: 1855-klassifikationen (Slottet som Grand Cru)

I Bordeaux findes begrebet "Grand Cru" i flere afskygninger, men det mest berømte er **1855-klassifikationen** i Médoc og Graves:

* Kejser Napoleon III beordrede i 1855 vinmæglerne til at rangordne de bedste slotte forud for Verdensudstillingen i Paris. Slotte blev inddelt i 1. til 5. Cru (*Grand Cru Classé*).
* De fem legendariske 1. Cru-slotte er i dag: *Château Lafite Rothschild, Château Latour, Château Margaux, Château Haut-Brion* og *Château Mouton Rothschild* (oprykket i 1973).

*Forskellen til Bourgogne:* I Bordeaux følger klassifikationen **slottet/ejendommen**, ikke marken. Hvis Château Margaux køber en nabomark i morgen, må druerne herfra indgå i deres Grand Cru Classé.

*Fælden i Saint-Émilion:* På Bordeauxs højre bred findes *Saint-Émilion Grand Cru*. Dette er blot en almindelig appellation med lidt strengere høstudbytteregler end basis-Saint-Émilion. Hvis du vil have ægte topklasse herfra, skal etiketten bære ordene **Grand Cru Classé** eller det ypperste: **Premier Grand Cru Classé** (fx Château Cheval Blanc).

---

## 3. Champagne: Échelle des Crus og de 17 Grand Cru-landsbyer

I Champagne blev Grand Cru-systemet historisk baseret på *Échelle des Crus* (Cru-skalaen), som blev skabt for at fastsætte druernes pris mellem de store champagnehuse og de lokale vinbønder:

* Hele landsbyer/kommuner – og ikke individuelle vinmarker – blev tildelt en procentsats fra 80 % til 100 %.
* **Grand Cru (100 %):** Der findes kun **17 Grand Cru-kommuner** i hele Champagne (heriblandt berømte byer som [Ambonnay](/tag/ambonnay/), [Bouzy](/aybeaumont-sur-vesle-en-perle-i-champagne/), [Verzenay](/verzenay-hvor-boblerne-bobler-og-drueskoven-rasler/), [Avize](/avize-skatten-i-champagne-regionen/) og [Le Mesnil-sur-Oger](/le-mesnil-sur-oger/)).
* **Premier Cru (90–99 %):** 42 landsbyer (f.eks. Hautvillers og Mareuil-sur-Aÿ).

*Vigtig detalje:* Hvis en Champagne-etiket bærer betegnelsen "Grand Cru", betyder det, at **100 % af druerne i flasken** skal stamme fra en eller flere af disse 17 officielle landsbyer.

---

## 4. Alsace: De 51 afgrænsede lieux-dits

I Alsace blev Grand Cru-systemet officielt etableret i 1975 for at fremhæve regionens mest spektakulære, stejle skråninger:

* Der findes **51 strengt afgrænsede Grand Cru-marker** (*lieux-dits*) såsom *Rangen*, *Schlossberg* og *Geisberg*.
* Kun fire ædle druesorter må traditionelt anvendes til Alsace Grand Cru: **Riesling, Pinot Gris, Gewurztraminer og Muscat** (med ganske få historiske undtagelser som Sylvaner i Zotzenberg).
* Vinene skal have lavere høstudbytte, højere naturligt sukkerindhold ved høst og afspejle den unikke jordbund (fra vulkansk aske og granit til kalksten).

---

## Klaus' Vurdering: Hvad skal du kigge efter som forbruger?

Når du står foran vinreolen, skal du huske denne tommelfingerregel:

1. **I Bourgogne og Alsace:** Grand Cru garanterer en historisk enestående vinmark, men producentens talent er stadig afgørende. Kig efter producentens navn først!
2. **I Bordeaux:** Lad dig ikke narre af billige "Saint-Émilion Grand Cru"-flasker til 99 kr. i supermarkedet. Kig efter *Grand Cru Classé*.
3. **I Champagne:** Grand Cru-bobler leverer næsten altid enestående dybde og mineralitet, men en dygtig *Grower Champagne* (håndværksbonde) fra en god Premier Cru- eller lieux-dit-mark overgår ofte en industriel Grand Cru fra de store mastodonter."""
    },

    "amarone-en-rejse-i-vin-gennem-tiden": {
        "title": "Amarone: Historien om det glemte fad i Negrar og Appassimento-metoden",
        "category": "Rødvin",
        "tags": ["amarone", "veneto", "corvina", "appassimento", "recioto", "valpolicella"],
        "featured_image": "/images/amarone-jpeg.webp",
        "excerpt": "Historien om hvordan Amarone della Valpolicella blev født ved et uheld i 1936 fra et glemt fad sød Recioto. Lær alt om appassimento, terroir og servering.",
        "body": """Amarone della Valpolicella er en af Italiens mest ikoniske, beundrede og til tider misforståede vine. Mange kender den som en tæt, kraftfuld bulderbasse med tårnhøj alkohol og intense tørrede frugtnoter. 

Men hvad de færreste ved er, at **Amarone slet ikke var tiltænkt at eksistere.** 

Den moderne tørre Amarone blev bogstaveligt talt født ved en forglemmelse i en kælder i 1936. Før den tid var kongen af Veneto en sød dessertvin ved navn *Recioto*. 

Dette er historien om, hvordan en glemt tønde skabte en af vinverdenens største klassikere, hvordan den tidskrævende *Appassimento*-metode fungerer, og hvorfor du skal passe på med at falde i [supermarkedets billige Amarone-fælde](/supermarkedets-amarone-faelde-hvorfor-discount-flaskerne-skuffer-til-jul-og-hvor-du-finder-aegte-value-for-money-i-veneto/).

---

## Historien: Romerne, Recioto og uheldet i Negrar i 1936

I romertiden var de tørre, tanninrige vine sjældne. Romerne elskede rige, tyktflydende og søde vine, og i bakkerne nord for Verona skabte man *Acinatico* – forfaderen til nutidens Recioto della Valpolicella. Druerne blev tørret efter høst for at koncentrere sukkeret, og gæringen blev stoppet i tide, så vinen forblev sød.

Men i foråret **1936** i kælderen hos kooperativet *Cantina Sociale di Negrar* skete uheldet:
Kældermesteren Adelino Lucchese opdagede en tønde Recioto, som var blevet overset og glemt bagerst i kælderen. Gærcellerne var ikke gået i dvale som planlagt; de havde spist rub og stub af det naturlige sukker og omdannet det til alkohol. 

Da kældermesteren og direktøren Gaetano Dall’Ora frygtsomt smagte på den formodede ødelagte vin, udbrød Dall’Ora i begejstring: 
> *"Dette er ikke bare en bitter vin (amaro) – det er en Amarone! (en stor bitter vin)"*

Vinen var knastør, intens, fyldt med noter af tørrede kirsebær, kaffe, tobak og en behagelig, mandelagtig bitterhed i finishen. Navnet **Amarone** var født, og en ny æra begyndte.

---

## Vinfremstillingen: Den kostbare Appassimento-metode

Det, der gør ægte Amarone unik (og kostbar), er den traditionelle tørringsproces:

1. **Høsten:** Kun de sundeste, løseste drueklaser håndplukkes i september/oktober. De primære druer er **Corvina** (giver syre og kirsebærfrugt), **Corvinone** (tilfører krop og krydderi) og **Rondinella** (farve og robusthed).
2. **Tørringen (Appassimento):** Druerne lægges i flade kasser af træ eller plast i specielle tørrerum (*fruttai*). Her tørrer de i **100–120 dage** frem til januar eller februar. Under tørringen fordamper 30–40 % af vandet i druerne, mens sukker, syre, polyfenoler og aromaer koncentreres til et ekstremt niveau.
3. **Den langsomme vintergæring:** I februar presses de indtørrede druer. Fordi mosten er så sukkerholdig og kældrene kolde, kan gæringen tage op mod 30–50 dage.
4. **Fadlagring:** DOCG-reglerne kræver minimum 2 års lagring på træfade (4 år for *Riserva*). Traditionelle producenter bruger store slavonske egetræsfade (*botti*), som ikke overdøver frugten med vanilje, mens moderne producenter eksperimenterer med mindre franske barriques.

---

## Smagsprofil: Storhed kontra den syntetiske sukkerfælde

En klassisk, vellavet Amarone fra de historiske bakker (*Valpolicella Classico*) smager ikke som en sukkersød marmeladebombe:
* **Farve:** Dyb granatrød med modne mahogni-reflekser.
* **Aroma:** Tørrede figner, Amarena-kirsebær, svesker, mørk chokolade, tørrede roser, tobak, kanel og læder.
* **Gane:** Fyldig, varm og cremet, men båret af Corvina-druens markante, naturlige frugtsyre. Finishen er tør med en karakteristisk, let bitter tone af ristede mandler.

*Advarsel:* Pas på billig industri-Amarone fra supermarkederne til 99–129 kr. De fremstilles ofte af umodne druer fra fladlandet, hvor man stopper gæringen kunstigt for at efterlade 12–15 gram restsukker for at skjule den manglende kvalitet. Resultatet er en klistret, ubalanceret vin, der giver tung mave og hovedpine.

---

## Gastronomi & Servering

Amarone er en vin med 15–16,5 % alkohol, og den skal matches med omhu:
* **Perfekt match:** Braiserede oksekæber i Amarone-sky, vildsvineragout, langtidsstegt lammekølle eller modne, salte oste som 36 måneders Parmigiano-Reggiano eller moden Gorgonzola piccante.
* **En vin til eftertanke (*Vino da Meditazione*):** Italienerne drikker ofte en stor Amarone for sig selv efter måltidet foran pejsen med en god bog.
* **Servering:** Serveres ved **16–18 grader** – aldrig varmere. Træk gerne proppen 2 timer før servering, så de mange lag af tørret frugt og krydderier kan ilte."""
    },

    "zinfandel-en-episk-vin-rejse-gennem-tid-og-terroir": {
        "title": "Zinfandel: DNA-mysteriet, Californiens 'Old Vines' og forbindelsen til Primitivo",
        "category": "Rødvin",
        "tags": ["zinfandel", "californien", "primitivo", "terroir", "rødvin", "lodi"],
        "featured_image": "/images/zin.jpg",
        "excerpt": "Historien om Zinfandels utrolige rejse: Fra kroatiske Tribidrag til italiensk Primitivo og Californiens legendariske Old Vines. Lær at kende de bedste flasker.",
        "body": """I årtier betragtede amerikanerne Zinfandel som deres helt egen nationale stolthed – en ærke-californisk drue uden modstykke i den gamle verden. Men bag denne populære rødvin gemmer sig en af vinverdenens mest spektakulære detektivhistorier.

Takket være moderne DNA-forskning ved vi i dag, at Zinfandel har rejst tværs over Middelhavet og Atlanten under vidt forskellige navne. Fra en glemt kyststrækning i Kroatien til det solbagte Puglia i Syditalien og videre til guldgravernes Californien.

Her er hele historien om Zinfandels sande ophav, forskellen på industriel syltetøjsvin og aristokratiske *Old Vines*, samt hvordan du serverer den til perfektion.

---

## DNA-detektiverne: Fra Tribidrag til Zinfandel

I slutningen af 1960'erne bemærkede den amerikanske botaniker Austin Goheen en slående lighed mellem den italienske drue **Primitivo** fra Apulien og Californiens **Zinfandel**. Smagsmæssigt og botanisk lignede de tvillinger.

I 1990'erne gik den legendariske professor Carole Meredith fra University of California, Davis i gang med banebrydende DNA-fingeraftryk:
1. **Første gennembrud (1993):** DNA-profilerne bekræftede, at Zinfandel og Primitivo er **genetisk identiske** (samme klon af samme drue). Men italienske historiske kilder viste, at Primitivo først var ankommet til Syditalien i 1700-tallet. Den måtte stamme et andet sted fra.
2. **Jagten i Dalmatien (2001):** Efter flere års eftersøgning langs Adriaterhavets kyst i Kroatien fandt forskerne i 2001 en enkelt ældgammel vinstok i en forladt have nær Split. Analysen var entydig: Zinfandel stammer oprindeligt fra den kroatiske drue **Crljenak Kaštelanski** (også kendt som **Tribidrag** i middelalderlige dokumenter fra 1400-tallet!).

Druen ankom til USA i 1820'erne via en planteskole i Long Island og rejste med pionererne vestpå under det californiske guldfeber i 1850'erne, hvor den trivedes fænomenalt i det tørre, solrige klima.

---

## Terroir og Forskellen: Zinfandel vs. Primitivo

Selvom DNA'et er identisk, skaber terroir og klima vidt forskellige udtryk:

* **Italiensk Primitivo (Puglia / Manduria):** Grus og rød lerjord (*terra rossa*) under en brændende syditaliensk sol. Vinene er ofte mere mørke, rustikke og bløde med noter af tørrede blommer, lakridsrod, kakao og middelhavsurter.
* **Californisk Zinfandel:** Strækker sig over et kæmpe geografisk spænd:
  * **Lodi (Central Valley):** Sandede jorde og intens varme. Her laves fyldige, modne og let drikkelige vine med masser af hindbærmarmelade og vanilje.
  * **Dry Creek Valley & Russian River (Sonoma County):** Køligere nætter og vulkansk jord. Leverer Zinfandel i verdensklasse med peber, vilde brombær, frisk syre og exceptionel struktur.
  * **Napa Valley & Sierra Foothills:** Dyrket i højden på stenede skråninger, hvor vinene opnår en granitagtig mineralitet og stramme tanniner, der minder om stor Syrah.

---

## Fænomenet "Old Vine Zinfandel"

Zinfandel-druen har en unik botanisk svaghed: Klaserne modner ekstremt ujævnt. På én og samme klase kan der sidde grønne, umodne druer side om side med fuldmodne bær og rosinagtige, overmodne druer. På unge vinstokke kan det resultere i en ubalanceret vin, der er både sur og marmeladeagtig.

Men på **gamle vinstokke (Old Vines)** sker der noget magisk:
* Vinstokkene sætter markant færre klaser, rødderne stikker 10–15 meter ned i undergrunden, og modningen bliver helt ensartet.
* Californien rummer nogle af verdens ældste Zinfandel-marker plantet mellem 1880 og 1920 (ofte mærket *Heritage Vines*). Disse vine besidder en ufattelig kompleksitet af vilde bær, tørret salvie, skovbund og knust sort peber uden spor af syntetisk restsukker.

---

## Gastronomi & Servering

Zinfandel er grill- og kødvinens ubestridte konge:
* **Klassisk BBQ & Røg:** Pulled pork med røget barbecue-sauce, spareribs med brun farin og chili, flammegrillede burgere eller krydrede lammekoteletter.
* **Vildt & Gryderetter:** Rådyrkølle med tyttebær og svampe eller en krydret chili con carne.
* **Serveringstemperatur:** Serveres ved **16–17 grader**. Hold den endelig fra for varme stuer, da Zinfandels typiske 14,5–15,5 % alkohol ellers vil brænde i ganen."""
    },

    "condrieu-vin-historie-jordbundsforhold-og-top-5-dygtige-producenter-at-udforske": {
        "title": "Condrieu: Nordrhônes gyldne hvidvinsjuvel, granitterrasser og Viognier-druens frelse",
        "category": "Hvidvin",
        "tags": ["condrieu", "nordrhone", "viognier", "hvidvin", "terroir", "guigal"],
        "featured_image": "/images/condrieu-jpg.webp",
        "excerpt": "Oplev Condrieu i Nordrhône. Lær hvordan stejle granitterrasser reddede Viognier-druen fra udryddelse og skabte verdens mest aromatiske luksushvidvin.",
        "body": """Højt hævet over Rhône-flodens krumning, lige syd for de legendariske rødvinsmarker i Côte-Rôtie, klynger en række svimlende stejle terrasser sig til bjergsiden. Dette er **Condrieu** – en af verdens mest fascinerende, sjældne og ekstreme hvidvinsappellationer.

Hvor næsten alle andre store hvide vine i verden er bygget på Chardonnay, Riesling eller Sauvignon Blanc med høj, sprød syre, vælger Condrieu en fuldstændig modsat vej: Her regerer **100 % Viognier**, som leverer en overdådig, cremet og parfumeret nektar fyldt med hvide ferskner, abrikoser og violer.

Men i midten af det 20. århundrede var Condrieu ved at forsvinde fra verdenskortet for altid.

---

## Historien: Fra romernes terrasser til Viogniers næsten-død

Vindyrkning i Condrieu går tilbage til romerne, der huggede smalle terrasser direkte ud i den hårde klippe for at plante vinstokke. Navnet Condrieu stammer fra det provencalske *Coin de Ruisseau* (hjørnet ved bækken).

I 1960'erne var appellationen dog ramt af en dyb krise:
* Det nådesløse terræn – hvor skråningerne er så stejle, at intet maskineri kan køre, og alt arbejde skal udføres med håndkraft – fik generationer af bønder til at flygte til de lune fabriksjob i Lyon.
* I **1965 var der kun sølle 8 hektar vinmarker tilbage i hele Condrieu**. Viognier-druen var på randen af global udryddelse!

Redningen kom fra pionerer som **Georges Vernay**, der stædigt nægtede at opgive sine stejle parceller. Gennem kompromisløs kvalitet beviste han over for verden, at granitterrasserne i Condrieu frembragte en hvidvin, der ikke kunne genskabes noget andet sted på kloden. I dag er appellationen genopstået i fuld glans og dækker omkring 200 hektar.

---

## Terroir: Chaillées og den nedbrudte biotit-granit

Condrieus terroir er brutalt og unikt:

1. **Les Chaillées (De smalle terrasser):** Vinmarkerne ligger på mikroskopiske terrasser, som holdes oppe af ældgamle tørmure af kampesten (*chaillées*). Hvis en mur styrter sammen efter et kraftigt uvejr, må vinbonden bære sten og jord op ad bjerget på ryggen.
2. **Arzelle (Den nedbrudte granitjord):** Jordbunden består af en særlig, bleg granit rig på glimmer og biotit, lokalt kaldet *arzelle*. Denne stenede, karrige jord tvinger rødderne dybt ned i klipperne og tilfører vinen en intens salt mineralitet og røget flint, som forhindrer Viognier-druen i at blive vammel.
3. **Mikroklima:** Skråningerne vender mod syd og sydøst i en hesteskoformet dal, beskyttet mod de koldeste nordenvinde, hvilket giver maksimal solindstråling.

---

## Druen Viognier: Den vilde balancekunst

Viognier er en af vinverdenens sværeste druer at mestre:
* Den har et mikroskopisk høstvindue på blot 48–72 timer. Høstes den en dag for tidligt, smager den grønt og bittert uden aroma; høstes den to dage for sent, forsvinder den sparsomme syre, og alkoholen eksploderer op over 15 %.
* **Smagsprofil:** I glasset har Condrieu en gylden stråfarve. Næsen er en eksplosion af friske abrikoser, hvide ferskner, appelsinblomst, kaprifolie, litchi og knust hvid peber. I munden er vinen olieret, fed og viskøs med en forførende blødhed, der afsluttes af en forfriskende bitterhed af grapefrugtskal og mineralsk salt.

---

## Top 5 Benchmark-producenter i Condrieu

Hvis du vil opleve Condrieu, når det er allerstørst:

1. **Domaine Georges Vernay:** Legenden, der reddede appellationen. Deres top-cuvée *Coteau de Vernon* (fra over 80 år gamle vinstokke) regnes som en af Frankrigs største hvidvine nogensinde.
2. **E. Guigal:** Husets berømte enkeltmarks-Condrieu *La Doriane* gæres på 100 % nye egetræsfade og fremstår som en overdådig, ristet luksusvin.
3. **Domaine Yves Cuilleron:** Mesteren af renhed og præcision. Prøv *Les Chaillets* for et rent udtryk af de gamle terrasser.
4. **Domaine André Perret:** Kendt for cuvéen *Chery*, der har en enestående kalket syre og blomstrende elegance.
5. **François Villard:** Tidligere kok, der laver Condrieu med exceptionel gastronomisk struktur og nerve (f.eks. *Le Grand Vallon*).

---

## Gastronomi & Servering

Glem alt om at servere Condrieu til lette sommersalater – vinen har fedme og alkohol som en rødvin:
* **Det ultimative match:** Smørstegt pighvar med hummersauce, grillede jomfruhummere, kammuslinger med safrancreme eller asiatiske retter med mild karry og ingefær.
* **Den lokale osteklassiker:** Den lokale franske gedeost fra nabolandsbyen, **Rigotte de Condrieu**.
* **Servering:** Serveres ved **10–12 grader** (aldrig iskold fra køleskabet, da det dræber de fantastiske blomsteraromaer). De fleste Condrieu-vine skal drikkes unge (inden for 3–5 år), mens de sprudler af frisk frugt."""
    },

    "cairanne-en-charmerende-vinby-i-rhone-dalen": {
        "title": "Cairanne: Hvorfor Sydrhônes nye Cru-stjerne slår sine naboer på friskhed",
        "category": "Rødvin",
        "tags": ["cairanne", "rhone", "sydrhone", "grenache", "cru", "terroir"],
        "featured_image": "/images/Cairanne-jpeg.webp",
        "excerpt": "Cairanne rykkede i 2016 op som fuldgyldig Cru i Rhône. Opdag hvorfor kalkstensplateauet og gamle Grenache-stokke leverer elegance og drikkeglæde.",
        "body": """I mange årtier stod den lille provencalske landsby **Cairanne** i skyggen af sine mere berømte og larmende naboer i det sydlige Rhône. Mod nordøst stjal Châteauneuf-du-Pape og Gigondas rampelyset med monumental kraft og tårnhøje priser, mens nabobyen Rasteau var berømt for sine tunge, mørke bulderbasser.

Men i **2016** skete det velfortjente gennembrud: Det franske appellationsinstitut (INAO) tildelte Cairanne officiel status som **selvstændig Cru des Côtes du Rhône**. 

Cairanne forlod dermed "Villages"-klassen og indtrådte i den eksklusive superliga side om side med Hermitage, Côte-Rôtie og Châteauneuf-du-Pape. 

Og årsagen er klar for enhver vinelsker: Hvor meget Sydrhône i dag kæmper med overophedning og tung alkohol, besidder Cairanne et terroir, der leverer en sjælden saftighed, elegance og silkebløde tanniner.

---

## Terroir: Kalkstensplateauet mod himlen

Cairanne ligger på en bakketop med udsigt over Aygues-flodens slette og de takkede bjergtoppe ved *Dentelles de Montmirail*. Terroiret opdeles i to markante zoner:

1. **Le Plateau du Bel-Air (Kalksten og hvidt ler):** Vinmarkerne på toppen af plateauet ligger i op til 300 meters højde. Undergrunden er domineret af kalksten og mergel dækket af lyse sten. Kalkstenen fungerer som en naturlig svamp, der holder på vinterens regnvand og giver vinstokkene fugt gennem den tørre sommer. Det tilfører vinene en rank mineralitet og en frisk, spændstig syre.
2. **Skråningerne mod sydvest (Sand og rullesten):** Her er jorden varmere og mere sandet, hvilket giver fantastisk aromatiske Grenache-druer med bløde, indsmigrende tanniner uden bitterhed.
3. **Ventoux- og Mistral-briserne:** Den høje beliggenhed sikrer konstant luftcirkulation, hvilket giver køligere nattetemperaturer end nede på den flade slette.

---

## Druerne: Grenache med silkekappe

I Cairanne er vinen altid et mesterligt blend:

* **Grenache Noir (Minimum 50 %):** Rygraden. Men i modsætning til de kogte, marmeladeagtige Grenache-vine, man kan finde i fladlandet, leverer Cairanne-grenache friske hindbær, røde kirsebær, vilde brombær og tørrede provencalske urter (*garrigue*).
* **Mourvèdre og Syrah (Minimum 20 %):** Syrah tilfører mørke bær og peber, mens Mourvèdre giver struktur, dybde og lagringsevne.
* **De hvide Cairanne-vine (En overset perle):** Cirka 5 % af produktionen er hvidvin lavet på Clairette, Grenache Blanc og Roussanne. De er bemærkelsesværdigt sprøde med noter af hvide blomster, anis og fennikel.

En vigtig regel i Cairannes Cru-regulativ er et strengt forbud mod ukrudtsmidler og krav om lavt høstudbytte, hvilket har gjort byen til et epicenter for naturlig og biodynamisk vinavl.

---

## Smagsprofil: Finesse over rå muskelkraft

Hvor en ung Gigondas kan kræve flere års lagring for at blødgøre sine stramme tanniner, er Cairanne kendt for sin umiddelbare charme:
* **Aroma:** Knuste jordbær, skovbær, violer, lakrids, laurbærblade og friskkværnet sort peber.
* **Gane:** Fyldig, men utrolig let på tå. Tanninerne føles som fint sandpapir eller silke frem for groft træværk. Finishen er saftig og efterlader munden ren og frisk.

---

## Top 3 Producenter i Cairanne

1. **Domaine Marcel Richaud:** Den ubestridte pioner og naturvinslegende i Rhône. Richaud beviste for 30 år siden, at ufiltreret vin uden tilsat svovl fra gamle Cairanne-stokke overgik de fleste Châteauneuf-vine i ren drikkeglæde.
2. **Domaine de l'Oratoire Saint-Martin:** Biodynamisk ikon ejet af Alary-familien gennem 10 generationer (i dag overtaget af Yves Gangloff-gruppen). Deres enkeltmarksvine *Haut-Coustias* og *Réserve des Seigneurs* er referencepunkter for appellationen.
3. **Domaine Brusset:** Mestre i at kombinere traditionel frugtfylde med moderne præcision på cuvéen *Les Travers*.

---

## Gastronomi & Servering

Cairannes saftige syre og krydrede profil gør den til en fantastisk madvin året rundt:
* **Gourmet & Hverdag:** Rosa-stegt andebryst med timian, langtidsbagt lammekølle med hvidløg, krydrede kødboller i tomatsauce eller grillet flanksteak med urtesmør.
* **Servering:** Serveres sval ved **15–16 grader**. Det fremhæver den friske bærfrugt og holder alkoholen i skak."""
    },

    "dagen-i-dag-er-aarets-pinot-noir-dag": {
        "title": "Pinot Noir: Den lunefulde drue, dens terroir-krav og regionale forskelle",
        "category": "Druer & Typer",
        "tags": ["pinot noir", "bourgogne", "californien", "oregon", "druer", "terroir"],
        "featured_image": "/images/green-red-vineyard-rows-sunset-moldova-glowing-orange-sun-1024x768.jpg",
        "excerpt": "En dybdegående guide til Pinot Noir: Hvorfor kaldes den 'hjerteknuseren'? Forstå de store forskelle mellem Bourgogne, Californien, Oregon og New Zealand.",
        "body": """Ingen drue i vinens verden fremkalder så dyb fanatisme, så megen frustration og så store gastronomiske åbenbaringer som **Pinot Noir**. 

Blandt vinbønder og sommelierer er den kendt under kælenavnet *"Hjerteknuseren"*. Den er tyndskallet, genetisk ustabil, modtagelig over for råd og frost, og nægter pure at trives på uegnede jorde. Men når alt klapper – når jordbunden, hældningen, klimaet og vinmagerens håndværk smelter sammen – skaber Pinot Noir vine af en så æterisk elegance, at alle andre rødvine blegner i sammenligning.

Her er den definitive guide til Pinot Noirs unikke væsen, dens historiske rødder og de afgørende forskelle mellem verdens førende Pinot-regioner.

---

## Druens biologi: Hvorfor er Pinot Noir så krævende?

For at forstå Pinot Noir må man forstå dens sarte anatomi:
1. **Den tynde skal:** I modsætning til Cabernet Sauvignon eller Syrah har Pinot Noir-bærret en papirtynd skal. Skallen indeholder færre tanniner og mindre farvestof (*anthocyaniner*). Derfor er Pinot Noir-rødvine altid lysere i glasset – ofte gennemsigtige som lys granatrød eller rubin.
2. **Køligt klima er et absolut krav:** Fordi skallen er så tynd, bliver druen bogstaveligt talt solskoldet i varme zoner. I hed sol mister den lynhurtigt sin syre og forvandles til en kønsløs, flad marmeladesaft. Den kræver kølige morgener, oceaniske vinde eller tågebanker for at modne langsomt over en lang vækstsæson.
3. **Klonernes mangfoldighed:** Pinot Noir er en af verdens ældste kultiverede druer (mindst 1.000 år ældre end Cabernet Sauvignon). Gennem århundrederne har den muteret vildt, og i dag findes der hundredvis af kloner (f.eks. de berømte Dijon-kloner *115, 667, 777*), der hver især bidrager med vidt forskellig frugtstørrelse, krydderi og syreniveau.

---

## De 4 store Pinot Noir-stilarter i verden

Pinot Noir er et flydende spejl af sit voksested. Her er de fire store profiler, du skal kende:

### 1. Bourgogne (Côte d'Or, Frankrig) – Jordbundens og mineralitetens arnested
Det historiske moderland for druen. På den smalle kalkstensstribe i Côte de Nuits (Gevrey-Chambertin, Chambolle-Musigny, Vosne-Romanée) skabes de mest komplekse Pinot Noir-vine i verden:
* **Karakter:** Røde kirsebær, skovjordbær, tørrede roser, trøfler, våd skovbund og knust kalksten.
* **Struktur:** Høj, præcis syre og finkornede, faste tanniner, der kræver mange års lagring for at folde sig helt ud.

### 2. Oregon (Willamette Valley, USA) – Den gyldne middelvej
Willamette Valley ligger på samme breddegrad som Bourgogne og er afkølet af Stillehavet. Jordbunden af vulkansk basalt (*Jory-jord*) giver vine, der forener fransk elegance med amerikansk frugt:
* **Karakter:** Friske tranebær, mørke kirsebær, rød te, pibetobak og et markant strejf af jern og mineralitet.

### 3. Californien (Russian River Valley & Santa Rita Hills) – Sol, havgus og generøs frugt
I Californiens kystnære dale ruller den berømte stillehavståge (*fog*) ind over markerne hver aften og holder temperaturen nede trods den bagende sol om dagen:
* **Karakter:** Dyb, intens bærfrugt af modne hindbær, brombær, granatæble, sød kanel og cola.
* **Struktur:** Fyldigere krop, silkebløde tanniner og en forførende saftighed, der gør dem fantastiske som unge – som vi også beskriver i vores guide om [oversøisk Pinot Noir til julebordet](/pinot-noir-til-julemaden-hvorfor-oversoeisk-sol-og-frugt-redder-julebordet/).

### 4. Tyskland (Spätburgunder i Baden, Ahr og Pfalz) – Den oversete præcision
Klimaforandringerne har gjort Tyskland til et af verdens mest spændende Pinot Noir-lande under det lokale navn *Spätburgunder*:
* **Karakter:** Syrlige kirsebær, røg, tyttebær og en knivskarp skifersyre. Fantastisk gastronomisk præcision til en brøkdel af Bourgogne-priserne.

---

## Gastronomi: Hvorfor Pinot Noir er sommelierens hemmelige våben

Pinot Noirs lave tanninindhold og høje naturlige frugtsyre gør den til en af verdens mest alsidige madvine:
* **Fuglevildt og and:** Stegt andebryst, fasan, vagtler eller klassisk coq au vin. Syren skærer let igennem fuglekødets fedme.
* **Svampe og umami:** Retter med morkler, kantareller eller trøffelpasta spejler Pinot Noirs naturlige skovbundsaromaer perfekt.
* **Laks og tun:** En kølig Pinot Noir er en af de ganske få rødvine, der fungerer fænomenalt til fed fisk som stegt laks eller tunbøf.

---

## Serveringstemperatur

En af de mest udbredte fejl er at servere Pinot Noir for varm:
* **Optimal temperatur:** **14–16 grader** (let sval). 
* Hvis vinen står ved 21 graders stuetemperatur, forsvinder de sarte florale viol- og bæraromaer, og alkoholen overtager scenen. Sæt flasken 20–30 minutter i køleskabet før servering, og nyd den i et stort, bredt Bourgogne-glas."""
    }
}

# 3. Skriv opgraderede Markdown-filer og opdater articles_index.json
for slug, data in ARTICLES_UPGRADE.items():
    md_path = os.path.join(CONTENT_DIR, f"{slug}.md")
    
    # Hent eksisterende metadata hvis tilgængelig
    existing_entry = next((a for a in articles if a.get("slug") == slug), None)
    date_iso = existing_entry.get("date", "2024-01-01T00:00:00") if existing_entry else "2024-01-01T00:00:00"
    
    safe_title = data["title"].replace('"', '\\"')
    safe_excerpt = data["excerpt"].replace('"', '\\"')
    
    frontmatter = [
        "---",
        f'title: "{safe_title}"',
        f'slug: "{slug}"',
        f'date: "{date_iso}"',
        f'modified: "2026-12-21T18:00:00"',
        f'category: "{data["category"]}"',
        f'categories: {json.dumps([data["category"]], ensure_ascii=False)}',
        f'tags: {json.dumps(data["tags"], ensure_ascii=False)}',
        f'featured_image: "{data["featured_image"]}"',
        f'excerpt: "{safe_excerpt}"',
        "---",
        "",
        data["body"].strip(),
        ""
    ]
    
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(frontmatter))
    print(f"✨ Opgraderede Markdown: {slug}.md")
    
    # Opdater eller indsæt i articles
    if existing_entry:
        existing_entry["title"] = data["title"]
        existing_entry["category"] = data["category"]
        existing_entry["tags"] = data["tags"]
        existing_entry["image"] = data["featured_image"]
        existing_entry["excerpt"] = data["excerpt"]
    else:
        articles.insert(0, {
            "title": data["title"],
            "slug": slug,
            "date": date_iso,
            "category": data["category"],
            "tags": data["tags"],
            "image": data["featured_image"],
            "excerpt": data["excerpt"]
        })

with open(DATA_FILE, "w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)
print("📋 Opdaterede data/articles_index.json med alle 8 opgraderede artikler.")

# 4. Opdater build_site.py med redirects for de 2 slettede artikler
build_site_path = os.path.join(BASE_DIR, "build_site.py")
with open(build_site_path, "r", encoding="utf-8") as f:
    build_code = f.read()

redirect_additions = """    "vin-til-julemad-hvad-skal-du-servere-til-and-flaeskesteg-og-risalamande": "de-tre-vinmenuer-til-juleaften-discount-det-gode-bord-og-prestige-side-om-side",
    "alternativer-vin-til-jule-middagen-de-skjulte-julevine-fra-syd": "de-skaeve-julematch-soed-riesling-lambrusco-og-andre-alternativer","""

if "vin-til-julemad-hvad-skal-du-servere-til-and-flaeskesteg-og-risalamande" not in build_code:
    build_code = build_code.replace('LEGACY_REDIRECTS = {', f'LEGACY_REDIRECTS = {{\n{redirect_additions}')
    with open(build_site_path, "w", encoding="utf-8") as f:
        f.write(build_code)
    print("🔀 Tilføjede 301-redirects til build_site.py for de to slettede juleartikler.")

print("🚀 Kører prototype og build_site...")
subprocess.run(["python3", os.path.join(BASE_DIR, "generate_prototype.py")], check=True)
subprocess.run(["/Users/agenten/.hermes/tools/python-3.14.9+20261021-darwin-arm64/bin/python3", build_site_path], check=True)
print("🎉 Alle opgraderinger gennemført og verificeret lokalt!")
