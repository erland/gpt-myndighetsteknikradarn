# Runtime build
> Historisk dokumentation för 1.0.2. Aktuell distributionsmodell och status: se README.md och docs/gpt-builder-1.7.1-migration.md i källprojektet.


Chat ZIP är primär runtime för Myndighetsteknikradarn.

Bygg med:

```bash
python scripts/build_chat_runtime.py --project-root . --version <version>
```

Bygget kompilerar canonical instruktionens utvecklingsvägar till runtimevägar och inkluderar endast filer som behövs vid körning.
