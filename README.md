# Myndighetsteknikradarn 1.1.0

Evidensbaserad kartläggning av svenska myndigheters användning av teknologi, med separat kontaktresearch, checkpoint/återupptagning och Markdown/PDF/Confluence-export.

## Distribution
Sex jämbördiga mål: ChatGPT Chat, OpenAI Plugin, Claude Projects, Claude Skills, Claude Plugin och OpenCode. Custom GPT är historiskt och byggs inte längre. Projektspecifik Engine ZIP levereras separat med Python-resurser, modeller, policyer, workflows och offline-självtest. Ingen inbäddad ZIP.

Bygg med den versionslåsta kanoniska motorn (GPT Byggaren 1.7.1, installerad i källprojektet):
```sh
python -m pip install -r requirements-dev.txt
python scripts/build_distributions.py --project-root . --version 1.1.0
python scripts/validate_distributions.py --project-root .
python scripts/validate_generated_delivery.py --project-root . --dist-dir dist --version 1.1.0 --require-current-targets
```

I Claude Projects: komplettera instruktioner och knowledge med motsvarande Engine ZIP. Samtliga värdar måste erbjuda aktuell webbsökning och lämpligt state-/kodstöd för full funktion. Faktisk värdmiljöparitet är inte verifierad.

Se [projektbeskrivning](PROJECT.md), [status](STATUS.md) och [migrationsplan](docs/gpt-builder-1.7.1-migration.md). GitHub Release-taggen styr artefaktversionen. Tidigare distributionsskript och dokument är historiska och ingår inte i aktuellt buildflöde.
