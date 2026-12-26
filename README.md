# Aandelenradar (GitHub Pages)

Deze website leest nieuws via Google News RSS en publiceert een dagelijks bijgewerkte feed voor 23 aandelen. Geen betaalde API nodig.

## Installatie
1. Maak een **publieke** GitHub-repository, bijvoorbeeld `aandelenradar`.
2. Upload **alle bestanden en mappen** uit dit pakket naar de hoofdmap van de repository, inclusief `.github/workflows/update.yml`.
3. Ga naar **Settings > Actions > General > Workflow permissions** en kies **Read and write permissions**.
4. Ga naar **Settings > Pages**, kies **Deploy from a branch**, branch **main**, map **/(root)**, en sla op.
5. Ga naar **Actions > Update aandelenradar > Run workflow** om de eerste feed te vullen.
6. Open `https://JOUW-GITHUB-NAAM.github.io/aandelenradar/` (pas de naam aan).

## Planning
Het workflowbestand draait een controle om :15 en :30 van ieder uur, maar haalt nieuws alleen op om **06:15 en 06:30 Europe/Amsterdam**. GitHub Actions geplande workflows kunnen vertraagd of overgeslagen worden, dus 06:30 is een streeftijd, geen garantie. De tijdzone wordt automatisch aangepast aan zomer-/wintertijd.

## Beperkingen
- De nieuwsbron is Google Nieuws RSS; de beschikbaarheid, titels en selectie zijn afhankelijk van Google. Soms ontbreken berichten of zijn ze dubbel.
- Berichten worden automatisch op titel gededupliceerd en op datum gesorteerd. De tekst is een RSS-fragment, **geen Nederlandstalige AI-samenvatting**.
- De eerste keer moet de workflow handmatig draaien. Dit pakket wordt niet automatisch online gezet vanuit Copilot.
- De GitHub-repository is publiek, inclusief de watchlist. Gebruik geen vertrouwelijke informatie.
- Controleer nieuws en data altijd bij de oorspronkelijke bron; geen beleggingsadvies.
