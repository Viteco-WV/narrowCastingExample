# SkySpark Configuratie

De SkySpark credentials worden niet in de code opgeslagen, maar via environment variables of een `.env` bestand.

## Setup

1. **Kopieer het voorbeeld bestand:**
   ```bash
   cp env.example .env
   ```

2. **Vul je credentials in:**
   Open `.env` en vul de volgende waarden in:
   ```
   SKYSPARK_URI=https://infinity.skyspark.nl/api/edge_scheffer_en_sminia
   SKYSPARK_USERNAME=je_gebruikersnaam
   SKYSPARK_PASSWORD=je_wachtwoord
   SKYSPARK_AXON_EXPR=infChargingPolesNarrowCasting()
   ```

3. **Het `.env` bestand wordt automatisch geladen** door `python-dotenv` wanneer de applicatie start.

## Alternatief: Environment Variables

Je kunt ook environment variables direct instellen (bijvoorbeeld in je shell of deployment omgeving):

```bash
export SKYSPARK_URI=https://infinity.skyspark.nl/api/edge_scheffer_en_sminia
export SKYSPARK_USERNAME=je_gebruikersnaam
export SKYSPARK_PASSWORD=je_wachtwoord
export SKYSPARK_AXON_EXPR=infChargingPolesNarrowCasting()
```

## Beveiliging

- ✅ Het `.env` bestand staat in `.gitignore` en wordt niet naar git gecommit
- ✅ Credentials staan niet in de code
- ✅ `env.example` is een template zonder echte credentials

## Configuratie Bestanden

- `config.py` - Bevat de configuratie logica en validatie
- `env.example` - Template voor `.env` bestand
- `.env` - Jouw lokale credentials (niet in git)

