#!/usr/bin/env python3
"""
scripts/create_jule_vinmenuer.py
Opretter juleaftens vinmenu-guide med 3 sidestillede menuer og links til anerkendte danske vinhandlere.
"""

import sys
import os

BASE_DIR = "/Users/agenten/vinverdenenrundt"
sys.path.append(os.path.join(BASE_DIR, "scripts"))
from add_article import add_article

TITLE = "De tre vinmenuer til juleaften: Discount, det gode bord og prestige side om side"
CATEGORY = "Mad & Vin"
TAGS = ["julevin", "vinmenu", "mad og vin", "gastronomi", "julemad"]
EXCERPT = "Fra velkomstbobler til røget laks, and, flæskesteg og risalamande. Vi sidestiller tre komplette vinmenuer til juleaften: discount, det gode bord og prestige."

IMAGE_REL = "/images/de-tre-vinmenuer-til-juleaften-discount-det-gode-bord-og-prestige-side-om-side.jpg"

BODY = """Juleaftens middag er årets måske største gastronomiske udfordring. På én og samme aften skal vinene favne alt fra fed og røget forret til det monumentale hovedretssammensurium af and, sprød flæskesteg, karamelliserede brune kartofler, syrlig rødkål og fed skysovs – for til sidst at runde af med risalamande, fed fløde og syrligsød kirsebærsauce, mens hele selskabet leder intenst efter den hele mandel.

Træder du forkert i vinvalget, ender du i klassiske julefælder: En ung, tannintung rødvin, der tørrer ganen helt ud i mødet med rødkålens eddike og kartoflernes sukker, eller en overdrevet sød industri-Amarone, der får hele måltidet til at føles kvælende tungt. Læs også vores gennemgang af [Supermarkedets Amarone-fælde](/supermarkedets-amarone-faelde-hvorfor-discount-flaskerne-skuffer-til-jul-og-hvor-du-finder-aegte-value-for-money-i-veneto/).

For at gøre det overskueligt og hjælpe dig sikkert i mål, har vi sammensat og sidestillet tre komplette vinmenuer med konkrete flasker og henvisninger til stærke danske vinhandlere som [Laudrup Vin](https://www.laudrup.dk), [Kjær & Sommerfeldt](https://www.kjaer-sommerfeldt.dk), [Philipson Wine](https://www.philipsonwine.com) og [Supervin](https://www.supervin.dk).

Hver menu dækker de fire faste akter:
1. **Velkomstbobler** (til snacken og juletræet)
2. **Lille forret** (koldrøget laks)
3. **Hovedret** (andesteg og flæskesteg med hele det klassiske tilbehør)
4. **Dessert** (risalamande med lun kirsebærsauce og mandeljagt)

Her er de tre niveauer: **Discount** (supermarkedets skarpeste fund), **Det Gode Bord** (sommelierens value-for-money) og **Prestige** (ikoniske producenter og kælderskatte).

---

## Terroir, Jordbund & Geografi: Fra Penedès til Dourodalen

Når en vinmenu skal fungere fra start til slut, må man forstå oprindelsen bag hver flaske. De tre menuer trækker på vidt forskellige europæiske og oversøiske terroirs:

* **De mousserende zoner:** Hvor billig tankgæret Prosecco fra Venetos lavland ofte mangler struktur og syre, henter vi i stedet velkomsten fra de kalkholdige skråninger i catalanske Sant Sadurní d'Anoia (Cava / Corpinnat hos bl.a. [Laudrup Vin](https://www.laudrup.dk)), de kølige kalklerjorde i Bourgogne (Crémant) eller de berømte kridtbakker i Vallée de la Marne og Montagne de Reims i Champagne.
* **Hvidvinsmarkerne til laksen:** Røget laks kræver mineralsk friskhed. I Muscadet ved Loires udmunding giver den vulkanske gnejs og skifer en knastør, salt mineralitet. I Sancerre og Chablis er det Kimmeridge-kalkstenen fyldt med fossile østersskaller, der leverer den laserpræcise syre, mens de skiferklædte terrasser i Nahe og Mosel tilfører Riesling en sitrende spændstighed.
* **Rødvinsmarkerne til anden og stegen:** Hovedretten kræver varme og moden frugt, men med fastholdt syre. I det sydlige Rhône (Gigondas, Châteauneuf-du-Pape) giver de rullestenstækkede marker (*galets roulés*) Grenache og Mourvèdre maksimal modenhed. I Ribera del Duero ligger vinmarkerne i 750–900 meters højde på den spanske højslette, hvor de ekstreme temperatursvingninger mellem dag og nat bevarer syren i Tempranillo-druen trods tæt sol og koncentration. Vælger man oversøisk, henter [oversøisk Pinot Noir fra Russian River Valley eller Oregon](/pinot-noir-til-julemaden-hvorfor-oversoeisk-sol-og-frugt-redder-julebordet/) sin frugtighed fra tågen fra Stillehavet og kølige vinde.
* **Portvinens skiferskrænter:** Til finalen er Douro-dalens stejle skifterrasser i det nordlige Portugal uomgængelige. De tørre, bagende somre koncentrerer sukker og syre i Touriga Nacional og Touriga Franca, som forstærkes og lagres på store egetræsfade.

---

## Druen & Vinfremstillingen: Balancegang mellem syre, sødme og tannin

En vellykket julemenu handler om kemi og vinifikationsteknik:

1. **Autolyse og andengæring på flaske:** Både Cava, Crémant og Champagne gennemgår andengæring på flaske og lagring på gærcellerne (*sur lie*). Det tilfører brød- og briochenoter, der skaber en blødere mousse og en tør finish, der vækker smagsløgene uden at sukkerchokere før forretten.
2. **Sur lie og malolaktisk kontrol til laksen:** Laksen indeholder kraftigt røget fedt. Hvis hvidvinen har ligget for tungt på nyt egetræ med udtalt vanilje, overdøves laksen. Derfor søger vi hvidvine med enten ren stålgæring, lagring på bærmen (sur lie) for tekstur eller diskret brug af store, ældre fade.
3. **Maceration og tanninstyring til anden:** And og flæskesvær har masser af fedt, som i teorien kalder på tanniner. Men tilbehøret – de sukkerbrune kartofler og den syltede rødkål – gør aggressive, umodne trætanniner metalliske og bitre på tungen. Løsningen er bløde, fuldmodne tanniner, saftig frugtkoncentration og tilstrækkelig frugtsyre til at rense ganen mellem bidderne.
4. **Oxidation vs. reduktion i portvinen:** Skal risalamanden have en frisk, mørk frugtbombe (Ruby / LBV) eller de nøddeagtige, oxidative fadnoter fra en Tawny? Begge dele har deres berettigelse, som vi uddyber i vores guide om [risalamandens sande venner](/risalamandens-sande-venner-hvorfor-tawny-port-recioto-og-banyuls-redder-juleaftens-finale/).

---

## Smagsprofil & Karakteristik: De tre menuer ret for ret

Her er de tre menuer stillet op mod hinanden, så du kan vælge det niveau, der passer til dit bord og hente inspiration hos de danske forhandlere:

| Ret på julemenuen | Menu 1: Discount (ca. 250–350 kr.) | Menu 2: Det Gode Bord (ca. 600–900 kr.) | Menu 3: Prestige (ca. 1.800–3.000+ kr.) |
| :--- | :--- | :--- | :--- |
| **1. Velkomstbobler** | **Cava Brut Nature / Reserva** (Spanien) | **Crémant de Bourgogne** el. **Corpinnat** (fx Llopart hos [Laudrup Vin](https://www.laudrup.dk)) | **Grower Champagne** el. årgangschampagne (fx Roederer Vintage hos [Kjær & Sommerfeldt](https://www.kjaer-sommerfeldt.dk)) |
| **2. Røget laks** | **Muscadet Sèvre et Maine sur lie** | **Sancerre** (fx Henri Bourgeois) el. **Chablis** | **Meursault** (fx hos [Philipson Wine](https://www.philipsonwine.com)) el. Riesling GG |
| **3. And & flæskesteg** | **Côtes du Rhône** el. spansk **Garnacha** | **Oversøisk Pinot Noir** (fx Russian River) el. **Gigondas** (fx hos [Supervin](https://www.supervin.dk)) | **Ribera del Duero Reserva** (fx Dominio del Águila hos [Laudrup Vin](https://www.laudrup.dk)) el. Châteauneuf |
| **4. Risalamande & mandel** | **Late Bottled Vintage (LBV) Portvin** | **10- el. 20-års Tawny Portvin** (fx Taylor's hos [Kjær & Sommerfeldt](https://www.kjaer-sommerfeldt.dk)) | **Top 20/30-års Tawny** el. moden **Recioto della Valpolicella** |

### Menu 1: Discount / Supermarkedets klogeste hug
* **Bobler:** Gå direkte uden om billig Prosecco og vælg en spansk Cava mærket *Brut Nature* eller *Reserva*. Den traditionelle flaskegæring giver sprøde æbler, ristet brød og nul unødigt sukker.
* **Laks:** En ung Muscadet Sèvre et Maine sur lie eller en knastør tysk basis-Riesling Trocken. Høj citrussyre og salt mineralitet, der ubesværet skærer igennem laksens røg.
* **Hovedret:** En saftig Côtes du Rhône (Grenache-domineret) eller en spansk Garnacha fra Calatayud eller Campo de Borja. Den varme, mørke bærfrugt møder rødkålen i øjenhøjde, uden at tørre munden ud.
* **Risalamande:** En Late Bottled Vintage (LBV) fra et klassisk portvinshus (fx Graham's, Niepoort eller Quinta do Crasto). Mørke kirsebær og brombær, der spiller perfekt op mod den lune kirsebærsauce.

### Menu 2: Det Gode Bord / Sommelierens Value-for-Money
* **Bobler:** Crémant de Bourgogne eller en catalansk Corpinnat (som håndværkshuset Llopart hos [Laudrup Vin](https://www.laudrup.dk)). Mere fylde, cremet mousse og dybere autolyse.
* **Laks:** En mineralsk og præcis Sancerre (fx Henri Bourgeois hos [Kjær & Sommerfeldt](https://www.kjaer-sommerfeldt.dk)) eller en klassisk Chablis. Her får du flint, stikkelsbær og en knivskarp kalket finish, der renser fedmen fra fisken.
* **Hovedret:** Her skiller vandene mellem to fremragende veje: En krydret, struktureret Gigondas fra Sydrhône (findes bl.a. hos [Supervin](https://www.supervin.dk) og [Philipson Wine](https://www.philipsonwine.com)) eller en generøs, solmoden [oversøisk Pinot Noir fra Californien eller Oregon](/pinot-noir-til-julemaden-hvorfor-oversoeisk-sol-og-frugt-redder-julebordet/). Saftig rød frugt, der danser let over andefedtet og skysovsen uden at blive tung.
* **Risalamande:** En 10- eller 20-års Tawny Port (fx legendariske Taylor's hos [Kjær & Sommerfeldt](https://www.kjaer-sommerfeldt.dk)). De tørrede abrikoser, valnødder og karamelnoter i Tawnyen smelter fuldkommen sammen med de hakkede mandler og vaniljekornene i risalamanden.

### Menu 3: Prestige / Den Store Juleaften
* **Bobler:** En karakterfuld Grower Champagne eller en stor årgangschampagne som Louis Roederer Vintage hos [Kjær & Sommerfeldt](https://www.kjaer-sommerfeldt.dk). Friskhed, dybde og en finkornet mousse, der indleder aftenen med absolut autoritet.
* **Laks:** En fyldig, mineralsk hvid bourgogne som Meursault (fx Domaine Vincent Latour hos [Philipson Wine](https://www.philipsonwine.com)) eller en tysk Riesling Grosses Gewächs (GG). Ristede hasselnødder og cremet tekstur matcher røget laks på ristet surdejsbrød eller blinis til perfektion.
* **Hovedret:** En monumental vin fra øverste hylde. Dominio del Águila Reserva fra Ribera del Duero (importeret af [Laudrup Vin](https://www.laudrup.dk)) er et pragteksemplar: Gamle vinstokke, biodynamisk dyrkning, ufiltreret kraft og en finkornet tanninstruktur med moden syre, der tager kampen op mod både and, svær og intens flæskestegssky. Alternativt en moden Châteauneuf-du-Pape (fx Domaine du Pegau eller Beaucastel).
* **Risalamande:** En 20- eller 30-års Tawny af højeste karat eller en moden Recioto della Valpolicella. Når den hele mandel findes, skal vinen i glasset være lige så mindeværdig som jagten på den.

---

## Gastronomi & Servering: Temperaturer og dekantering til julebordet

Selv den bedste julevin kan tabes på gulvet, hvis serveringen glipper midt i travlheden i køkkenet:

* **Boblerne:** Serveres ved 7–9 grader. Undgå at servere dem direkte fra en 2 grader kold fryser, da kulden lukker frugten og aromaerne helt inde.
* **Hvidvinen til laksen:** Holdes på 9–11 grader. En god Meursault eller Sancerre må ikke være iskold; lad glasset temperere let, så mineraliteten og fadnuancerne folder sig ud.
* **Rødvinen til anden:** Serveres ved 15–17 grader – aldrig ved 22 graders overophedet stuetemperatur. Står vinen for varmt, slår alkoholen igennem og overdøver maden. Giv gerne både Gigondas, californisk Pinot Noir og stor Ribera del Duero 1–2 timers dekantering i en bred karaffel inden middagen.
* **Portvinen:** Skal serveres sval ved 14–16 grader. En let kælderkold Tawny løfter nødde- og figennoterne markant og forhindrer, at den høje alkohol brænder i munden efter en tung middag.

---

## Klaus' Vurdering & Hvilken Menu Skal Du Vælge?

Det fascinerende ved juleaften er, at der ikke findes ét enkelt facit. Du behøver ikke at tømme opsparingen for at få en vinmenu, der fungerer: En bevidst sammensat discountmenu med tør Cava, sprød Muscadet, saftig Côtes du Rhône og en frisk LBV Portvin slår til enhver tid fire tilfældige supermarkedsflasker, der er valgt ud fra gule tilbudsskilte.

Søger du det optimale skæringspunkt mellem pris og oplevelse, rammer **Det Gode Bord** plet: Her får du præcis syre og håndværk i alle fire serveringer for en brøkdel af prestige-prisniveauet. Og vil du forkæle gæsterne med det ypperste, leverer **Prestige-menuen** flasker, der bliver husket længe efter, at juletræets lys er slukket.

Husk: Vinens fornemste opgave juleaften er at skabe balance og rense ganen, så næste bid af anden smager lige så godt som den første – hele vejen frem til mandlen i risalamanden."""

def main():
    slug = add_article(
        title=TITLE,
        category=CATEGORY,
        tags=TAGS,
        excerpt=EXCERPT,
        markdown_body=BODY,
        image_rel=IMAGE_REL,
        auto_push=False
    )
    print(f"✅ Færdig! Artikel opdateret lokalt med forhandler-links: {slug}")

if __name__ == "__main__":
    main()
