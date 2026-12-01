# AI Search Readiness-audit — VinVerdenenRundt.dk

Dato: 2026-12-01

## Status før implementering

### Styrker

- `robots.txt` tillader Googlebot, bingbot, GPTBot, ClaudeBot, PerplexityBot og Applebot.
- Sitemapet er indsendt i Google Search Console.
- 162 artikler har Article-schema.
- Artikelsider har BreadcrumbList-schema, canonical og forfatteren Klaus Kryger.
- Publisher er angivet som VinVerdenenRundt.
- Der er allerede crawlaktivitet på en stor del af sitet.

### Mangler

- Der fandtes ingen `/om-os/`-side i den genererede statiske struktur.
- Forsidens WebSite-schema angav Klaus Kryger som `publisher` med typen `Person`, hvor VinVerdenenRundt bør være en `Organization`.
- Artikel-schemaets author pegede på forsiden i stedet for en tydelig forfatterprofil.
- Artikel-publisher havde ikke stabil `@id`-reference til organisationen.
- Der fandtes ingen `llms.txt`. Det er ikke et krav eller en rankinggaranti, så det prioriteres efter de stærkere entitets- og indholdssignaler.
- AI-synlighed kan ikke måles direkte i den nuværende GitHub Pages-opsætning; Search Console og Bing Webmaster er de primære indirekte målepunkter.

## Implementering

- Opret en faktuel `/om-os/`-side med Klaus Kryger, VinVerdenenRundt og redaktionelt fokus.
- Tilføj `ProfilePage`, `Person` og `Organization`-schema med stabile URL’er og relationer.
- Ret WebSite-schemaets publisher til `Organization`.
- Ret Article-schemaets author URL til `/om-os/`.
- Tilføj `/om-os/` til sitemapet.

## Kvalitetskriterier

- Entitetsoplysninger er synlige som almindelig HTML-tekst, ikke kun JSON-LD.
- Schema matcher den synlige tekst.
- Ingen opdigtede meritter, medlemskaber, priser eller sociale profiler.
- Siden er crawlbar, canonicaliseret og med korrekt dansk sprogmarkering.
- Build og HTML-audit består før deploy.
