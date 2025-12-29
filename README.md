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
- **Real-time updates**: Automatische data refresh elke 5 seconden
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
│   └── requirements.txt     # Python dependencies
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

5. Start de server:
```bash
python main.py
```

De backend draait nu op `http://localhost:8000`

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

1. Start eerst de backend server (zie boven)
2. Start daarna de frontend development server (zie boven)
3. Open je browser en ga naar `http://localhost:5173`

### Production Build

Voor productie deployment:

```bash
# Frontend build
cd frontend
npm run build

# De build output staat in frontend/dist/
```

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

**Response:**

```json
{
  "timestamp": "2024-01-01T12:00:00.000000",
  "amountOfPoles": 6,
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
- **Poll interval**: Standaard 5 seconden, aanpasbaar in `useEffect`
- **Port**: `frontend/vite.config.js` - `server.port`

### LocalStorage

Het dashboard slaat het aantal laadpalen op in LocalStorage onder de key:
```
laadpaal_amountOfPoles
```

Dit zorgt voor consistentie bij het herladen van de pagina.

## 🔧 Ontwikkeling

### Dummy Data

Het project bevat dummy data voor ontwikkeling:

- **Backend**: `backend/main.py` bevat dummy laadpaal data
- **Frontend**: `frontend/src/App.jsx` bevat fallback dummy data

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

```bash
# Met uvicorn
uvicorn main:app --host 0.0.0.0 --port 8000

# Met gunicorn (aanbevolen voor productie)
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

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

Voor productie, overweeg environment variables te gebruiken:

```bash
# Backend
export API_HOST=0.0.0.0
export API_PORT=8000

# Frontend
export VITE_API_URL=https://api.example.com
```

## 📝 Licentie

Dit project is ontwikkeld voor Viteco-WV.

## 🤝 Contributing

Voor vragen of suggesties, maak een issue aan in de repository.

## 📞 Contact

Voor vragen over dit project, neem contact op via de repository issues.

---

**Gemaakt met ❤️ voor narrowcasting dashboards**
