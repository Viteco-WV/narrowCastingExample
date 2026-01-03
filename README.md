# Laadpaal Monitoring Dashboard

Een live narrowcasting dashboard voor het monitoren van elektrische laadpalen in real-time. Dit dashboard is ontworpen voor weergave op schermen en toont de status van meerdere laadpalen tegelijkertijd.

![Dashboard Preview](https://img.shields.io/badge/Status-Active-success) ![Python](https://img.shields.io/badge/Python-3.8+-blue) ![React](https://img.shields.io/badge/React-18.2-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green)

## 📋 Inhoudsopgave

- [Overzicht](#overzicht)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structuur](#project-structuur)
- [Installatie](#installatie)
- [Gebruik](#gebruik)
- [API Documentatie](#api-documentatie)
- [Configuratie](#configuratie)
- [Ontwikkeling](#ontwikkeling)
- [Deployment](#deployment)

## 🎯 Overzicht

Dit project bestaat uit een Python FastAPI backend die monitoring data serveert en een React/Vite frontend die deze data visualiseert op een narrowcasting dashboard. Het dashboard ondersteunt dynamisch 1-14 laadpalen, met automatische layout aanpassing voor optimale weergave.

### Belangrijke kenmerken:

- **Narrowcasting**: Ontworpen voor fullscreen weergave zonder scrollen
- **Real-time updates**: Automatische data refresh elke 20 seconden
- **SkySpark integratie**: Haalt live data op van SkySpark API met automatische fallback
- **Caching**: Slimme caching om API calls te beperken (max 1 call per 20 seconden)
- **Dynamische layout**: Ondersteunt 1-14 laadpalen met automatische grid aanpassing
- **Drie statussen**: Laden, Beschikbaar, en Vol met visuele indicatoren
- **Responsive design**: Past zich aan aan verschillende schermformaten

## ✨ Features

### Status Indicatoren

- **Laden** (Charging)
  - Donkergrijze achtergrond met witte tekst
  - Groene status dot met knipperende animatie
  - Witte auto icon met groene achtergrond/border
  - Toont: Vermogen (kW), Geladen (kWh), Aangesloten (tijd)

- **Beschikbaar** (Available)
  - Donkergrijze achtergrond met witte tekst
  - Grijze status dot
  - Grijze auto icon met witte achtergrond
  - Toont alleen status tekst

- **Vol** (Full)
  - Donkergrijze achtergrond met witte tekst
  - Oranje status dot
  - Witte auto icon met oranje achtergrond/border
  - Toont: Vermogen (0 kW), Geladen (kWh), Aangesloten (tijd)

### Layout Features

- **Dynamische grid**: Automatische aanpassing van kolommen en rijen
  - Max 7 laadpalen per rij
  - Max 2 rijen (totaal max 14 laadpalen)
  - Compacte modus voor 2-rij layout
- **LocalStorage**: Slaat aantal laadpalen op voor consistentie
- **Fallback data**: Werkt ook zonder backend verbinding

## 🛠 Tech Stack

### Backend
- **Python 3.8+**
- **FastAPI**: Moderne, snelle web framework voor API's
- **Uvicorn**: ASGI server
- **Pydantic**: Data validatie en serialisatie

### Frontend
- **React 18.2**: UI library
- **Vite**: Snelle build tool en dev server
- **React Icons**: Icon library (FaBolt, FaCar)
- **CSS3**: Custom styling met animations

## 📁 Project Structuur

```
infNarrowCasting/
├── backend/
│   ├── main.py              # FastAPI server met monitoring endpoint
│   ├── config.py            # SkySpark configuratie logica
│   ├── requirements.txt     # Python dependencies
│   ├── env.example          # Template voor .env bestand
│   ├── .env                 # SkySpark credentials (niet in git)
│   └── README_CONFIG.md     # Uitgebreide configuratie instructies
├── frontend/
│   ├── public/
│   │   └── Infinity Logo RGB black.svg  # Bedrijfslogo
│   ├── src/
│   │   ├── components/
│   │   │   ├── Dashboard.jsx           # Hoofd dashboard component
│   │   │   ├── Dashboard.css           # Dashboard styling
│   │   │   ├── ChargingPoleCard.jsx    # Individuele laadpaal kaart
│   │   │   └── ChargingPoleCard.css    # Kaart styling
│   │   ├── App.jsx                     # Hoofd app component met data fetching
│   │   ├── App.css                     # App styling
│   │   ├── main.jsx                    # React entry point
│   │   └── index.css                   # Global styles
│   ├── index.html                      # HTML template
│   ├── package.json                    # Node dependencies
│   └── vite.config.js                  # Vite configuratie
└── README.md
```

## 🚀 Installatie

### Vereisten

- Python 3.8 of hoger
- Node.js 16 of hoger
- npm of yarn

### Backend Setup

1. Navigeer naar de backend directory:
```bash
cd backend
```

2. Maak een virtual environment aan:
```bash
python -m venv venv
```

3. Activeer de virtual environment:
```bash
# Op macOS/Linux:
source venv/bin/activate

# Op Windows:
venv\Scripts\activate
```

4. Installeer dependencies:
```bash
pip install -r requirements.txt
```

5. **Configureer SkySpark credentials** (vereist voor live data):
```bash
# Kopieer het voorbeeld bestand
cp env.example .env

# Open .env en vul je SkySpark credentials in:
# SKYSPARK_URI=https://infinity.skyspark.nl/api/edge_scheffer_en_sminia
# SKYSPARK_USERNAME=je_gebruikersnaam
# SKYSPARK_PASSWORD=je_wachtwoord
# SKYSPARK_AXON_EXPR=infChargingPolesNarrowCasting()
```

> **Belangrijk**: Zonder `.env` bestand zal de backend automatisch fallback naar dummy data gebruiken. Zie `backend/README_CONFIG.md` voor meer details.

6. Start de server:
```bash
python main.py
```

De backend draait nu op `http://localhost:8000`

> **Tip**: Als je de frontend build hebt gemaakt (`npm run build` in de frontend directory), dan serveert de backend automatisch de frontend build op `http://localhost:8000`. Je hebt dan geen aparte frontend server nodig!

### Frontend Setup

1. Navigeer naar de frontend directory:
```bash
cd frontend
```

2. Installeer dependencies:
```bash
npm install
```

3. Start de development server:
```bash
npm run dev
```

De frontend draait nu op `http://localhost:5173`

## 💻 Gebruik

### Development Mode

**Optie 1: Aparte servers (aanbevolen voor development)**

1. Start eerst de backend server:
   ```bash
   cd backend
   python main.py
   ```

2. Start daarna de frontend development server (in een nieuwe terminal):
   ```bash
   cd frontend
   npm run dev
   ```

3. Open je browser en ga naar `http://localhost:5173`

**Optie 2: Backend serveert frontend build (aanbevolen voor productie/testing)**

1. Build de frontend eerst:
   ```bash
   cd frontend
   npm run build
   ```

2. Start alleen de backend:
   ```bash
   cd backend
   python main.py
   ```

3. Open je browser en ga naar `http://localhost:8000`

   De backend serveert automatisch de frontend build - geen aparte frontend server nodig!

### Production Build

Voor productie deployment:

```bash
# Frontend build
cd frontend
npm run build

# De build output staat in frontend/dist/
```

**Serveren van de build:**

De backend serveert automatisch de frontend build als `frontend/dist/` bestaat:

```bash
# Start alleen de backend (serveert automatisch frontend build)
cd backend
python main.py
```

Open `http://localhost:8000` in je browser - de frontend build wordt automatisch geserveerd!

**Alternatief: Preview server**

Je kunt ook de Vite preview server gebruiken:

```bash
cd frontend
npm run preview
```

Dit start een preview server op `http://localhost:4173` (of een andere vrije poort).

### Aantal Laadpalen Aanpassen

Het aantal laadpalen kan worden aangepast in de backend (`backend/main.py`):

```python
return {
    "timestamp": datetime.now().isoformat(),
    "amountOfPoles": 6,  # Pas dit aan (1-14)
    "poles": poles
}
```

Het dashboard past automatisch de layout aan:
- 1-7 laadpalen: 1 rij
- 8-14 laadpalen: 2 rijen (max 7 per rij)

## 📡 API Documentatie

### GET /api/monitoring

Retourneert de status van alle laadpalen.

**URL:** `http://localhost:8000/api/monitoring`

**Method:** `GET`

**Query Parameters:**

| Parameter | Type | Default | Beschrijving |
|-----------|------|---------|--------------|
| `source` | string | `"skyspark"` | Data source: `"skyspark"`, `"dummy6"`, `"dummy8"`, of `"dummy14"` |

**Voorbeelden:**
- `GET /api/monitoring` - SkySpark data (default)
- `GET /api/monitoring?source=skyspark` - SkySpark data (expliciet)
- `GET /api/monitoring?source=dummy6` - Dummy data voor 6 palen
- `GET /api/monitoring?source=dummy8` - Dummy data voor 8 palen
- `GET /api/monitoring?source=dummy14` - Dummy data voor 14 palen

**Response:**

```json
{
  "timestamp": "2024-01-01T12:00:00.000000",
  "amountOfPoles": 6,
  "dataSource": "skyspark",
  "error": null,
  "poles": [
    {
      "id": 1,
      "poleName": "Paal 1 - Socket 1",
      "status": "Laden",
      "power": 11.2,
      "energy_delivered": 18.5,
      "connected_duration": 95,
      "max_power": 22
    },
    {
      "id": 2,
      "poleName": "Paal 2 - Socket 1",
      "status": "Beschikbaar",
      "power": null,
      "energy_delivered": null,
      "connected_duration": null,
      "max_power": null
    },
    {
      "id": 3,
      "poleName": "Paal 3 - Socket 1",
      "status": "Vol",
      "power": null,
      "energy_delivered": 52.8,
      "connected_duration": 145,
      "max_power": null,
      "message": "Auto aangesloten"
    }
  ]
}
```

### Data Model

#### ChargingPoleData

| Veld | Type | Beschrijving |
|------|------|--------------|
| `id` | integer | Unieke identifier voor de laadpaal |
| `poleName` | string | Naam van de laadpaal (bijv. "Paal 1 - Socket 1") |
| `status` | string | Status: "Laden", "Beschikbaar", of "Vol" |
| `power` | float \| null | Huidig vermogen in kW (alleen bij "Laden") |
| `energy_delivered` | float \| null | Totaal geleverde energie in kWh |
| `connected_duration` | integer \| null | Aangesloten tijd in minuten |
| `max_power` | integer \| null | Maximaal vermogen in kW |
| `message` | string \| null | Optionele statusmelding |

#### Status Types

- **"Laden"**: Laadpaal is actief aan het laden
  - Vereist: `power`, `energy_delivered`, `connected_duration`, `max_power`
- **"Beschikbaar"**: Laadpaal is beschikbaar voor gebruik
  - Alle velden zijn `null`
- **"Vol"**: Auto is aangesloten maar niet meer aan het laden
  - Vereist: `energy_delivered`, `connected_duration`
  - `power` is altijd `null` (wordt weergegeven als 0 kW)

## ⚙️ Configuratie

### Backend Configuratie

De backend kan worden geconfigureerd in `backend/main.py`:

- **CORS origins**: Pas aan in `allow_origins` voor productie
- **Port**: Standaard 8000, kan worden aangepast in `uvicorn.run()`

### Frontend Configuratie

De frontend kan worden geconfigureerd in:

- **API URL**: `frontend/src/App.jsx` - `fetchMonitoringData` functie
- **Poll interval**: Standaard 20 seconden, aanpasbaar in `useEffect`
- **Port**: `frontend/vite.config.js` - `server.port`

### SkySpark Configuratie

De SkySpark API integratie vereist een `.env` bestand in de `backend/` directory:

1. **Kopieer het voorbeeld bestand:**
   ```bash
   cd backend
   cp env.example .env
   ```

2. **Vul je credentials in:**
   Open `backend/.env` en vul de volgende waarden in:
   ```
   SKYSPARK_URI=https://infinity.skyspark.nl/api/edge_scheffer_en_sminia
   SKYSPARK_USERNAME=je_gebruikersnaam
   SKYSPARK_PASSWORD=je_wachtwoord
   SKYSPARK_AXON_EXPR=infChargingPolesNarrowCasting()
   ```

3. **Het `.env` bestand wordt automatisch geladen** bij het starten van de backend.

> **Beveiliging**: Het `.env` bestand staat in `.gitignore` en wordt niet naar git gecommit. Zie `backend/README_CONFIG.md` voor meer details.

### Caching

De backend gebruikt caching om het aantal SkySpark API calls te beperken:

- **Cache duration**: 20 seconden (synchroniseert met frontend polling)
- **Werking**: Eerste request haalt data op van SkySpark, volgende requests binnen 20 seconden gebruiken de cache
- **Voordeel**: 
  - Minder belasting op SkySpark API
  - Snellere response tijden
  - Meerdere browsers/tabs delen dezelfde cache

De cache duration kan worden aangepast in `backend/main.py`:
```python
"cache_duration_seconds": 20  # Pas aan naar gewenste waarde
```

### LocalStorage

Het dashboard slaat het aantal laadpalen op in LocalStorage onder de key:
```
laadpaal_amountOfPoles
```

Dit zorgt voor consistentie bij het herladen van de pagina.

## 🔧 Ontwikkeling

### Data Sources

Het project ondersteunt meerdere data sources:

- **SkySpark API** (default): Haalt live data op van SkySpark
  - Vereist `.env` configuratie
  - Automatische fallback naar dummy data bij fouten
  - Caching voor optimale performance

- **Dummy Data**: Voor ontwikkeling en testing
  - `?source=dummy6` - 6 laadpalen (1 rij)
  - `?source=dummy8` - 8 laadpalen (2 rijen)
  - `?source=dummy14` - 14 laadpalen (2 rijen)
  - `?source=skyspark` - Live SkySpark data (default)

- **Fallback**: Automatisch bij SkySpark API fouten
  - Toont error banner in frontend
  - Gebruikt dummy6 data als fallback

### Styling

- Alle styling is custom CSS
- Kleuren zijn gedefinieerd in de componenten:
  - Status kleuren: `#111111` (achtergrond), `#ffffff` (tekst)
  - Laden: `#00E886` (groen)
  - Beschikbaar: `#888888` (grijs)
  - Vol: `#FF8C00` (oranje)

### Componenten

#### Dashboard
- Hoofd container voor alle laadpaal kaarten
- Berekent grid layout op basis van aantal laadpalen
- Bevat header met titel en logo footer

#### ChargingPoleCard
- Individuele kaart voor elke laadpaal
- Toont status, visuele elementen en informatie
- Ondersteunt compacte modus voor 2-rij layout

## 🚢 Deployment

### Backend Deployment

Voor productie deployment van de backend:

**Optie 1: Direct met Python (development/simple production)**
```bash
cd backend
python main.py
```

Dit start de server op `http://localhost:8000` en serveert automatisch de frontend build als deze beschikbaar is.

**Optie 2: Met uvicorn (aanbevolen voor productie)**
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

**Optie 3: Met gunicorn (voor hoge belasting)**
```bash
cd backend
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

> **Belangrijk**: Zorg dat de frontend build bestaat (`frontend/dist/`) voordat je de backend start. De backend detecteert automatisch de build en serveert deze op de root URL (`/`).

### Frontend Deployment

1. Build de frontend:
```bash
cd frontend
npm run build
```

2. Deploy de `dist/` folder naar een static hosting service:
   - Netlify
   - Vercel
   - AWS S3 + CloudFront
   - Nginx

3. Update de API URL in de build naar je productie backend URL

### Environment Variables

Voor productie, gebruik environment variables:

**Backend (vereist voor SkySpark):**
```bash
export SKYSPARK_URI=https://infinity.skyspark.nl/api/edge_scheffer_en_sminia
export SKYSPARK_USERNAME=je_gebruikersnaam
export SKYSPARK_PASSWORD=je_wachtwoord
export SKYSPARK_AXON_EXPR=infChargingPolesNarrowCasting()
```

**Optioneel:**
```bash
# Backend
export API_HOST=0.0.0.0
export API_PORT=8000

# Frontend
export VITE_API_URL=https://api.example.com
```

> **Tip**: In productie, gebruik een `.env` bestand of environment variables in plaats van hardcoded waarden. Zie `backend/README_CONFIG.md` voor meer informatie.

## 📝 Licentie

Dit project is ontwikkeld voor Viteco-WV.

## 🤝 Contributing

Voor vragen of suggesties, maak een issue aan in de repository.

## 📞 Contact

Voor vragen over dit project, neem contact op via de repository issues.

---

**Gemaakt met ❤️ voor narrowcasting dashboards**
