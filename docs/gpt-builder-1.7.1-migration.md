# Migration 1.0.2 → 1.1.0 (GPT Byggaren 1.7.1)

1. Inventering: 156 spårade filer i e0d31a9. Behåll modeller, policyer, workflows, all domänlogik och evalfall.
2. Projektmodell: sex peer targets, Custom GPT historiskt, en sammanhållen Skill med explicit resurslista; ingen uppdelning utan godkännande.
3. Motor: kanonisk installerare och självtest från installerad 1.7.1. Projektspecifik Engine för åtta ursprungliga researchhjälpare plus deklarerade resurser och verkligt offline-självtest.
4. Distributioner: separat Project ZIP och sex runtime-ZIP samt Engine ZIP, gemensamma checksummor och manifest.
5. Dokumentation/hygien: uppdatera CI/release, README, PROJECT, STATUS, plan och struktur. Äldre byggskript bevaras för historik men anropas inte av CI. Ersatta linter/validatorer och packagingtest bevaras i legacy-1.0.2. CHECKSUMS.sha256 var en gammal snapshot av källfiler och tas bort; ny distributionschecksumma genereras. Inga domänfiler borttagna.
6. Slutverifiering: kanonisk lint, regressionssvit, 14 automatiska evalfall, Engine-smoke-test, distributions- och delivery-validatorer, reproducibilitet. Fyra manuella runtime-evals och verklig värdparitet återstår före runtime-release.

Utgångslägets inventering finns i migration-inventory-1.7.1.json. Den rapporten är en oförändrad initial inventering, inte slutstatus. Schema för Skill-kontraktet hämtades från GPT Byggaren v1.7.1 och kompletterades med det fält resource_policy som motorn använder men ursprungsschemat saknade.
