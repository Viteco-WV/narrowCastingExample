import React from 'react'
import ChargingPoleCard from './ChargingPoleCard'
import './Dashboard.css'

const STORAGE_KEY_AMOUNT_OF_POLES = 'laadpaal_amountOfPoles'

const Dashboard = ({ data }) => {
  // Haal amountOfPoles op uit data of localStorage
  const getAmountOfPoles = () => {
    if (data?.amountOfPoles) {
      return data.amountOfPoles
    }
    const stored = localStorage.getItem(STORAGE_KEY_AMOUNT_OF_POLES)
    return stored ? parseInt(stored) : (data?.poles?.length || 0)
  }

  const amountOfPoles = getAmountOfPoles()

  if (!data || !data.poles) {
    return (
      <div className="dashboard">
        <div style={{ color: '#000000', padding: '40px', textAlign: 'center' }}>
          Geen data beschikbaar
        </div>
        <div className="logo-footer">
          <img src="/Infinity Logo RGB black.svg" alt="Infinity Logo" className="logo" />
        </div>
      </div>
    )
  }

  // Genereer array met alle laadpalen (vul aan met placeholder als nodig)
  const polesToDisplay = []
  for (let i = 1; i <= amountOfPoles; i++) {
    const poleData = data.poles.find(p => p.id === i)
    if (poleData) {
      polesToDisplay.push(poleData)
    } else {
      // Placeholder voor laadpaal zonder data
      polesToDisplay.push({
        id: i,
        poleName: `Paal ${i} - Socket 1`,
        status: 'Beschikbaar',
        power: null,
        energy_delivered: null,
        connected_duration: null,
        max_power: null
      })
    }
  }

  // Bereken optimale aantal kolommen (max 7, verdeel over max 2 rijen)
  const calculateColumns = (total) => {
    if (total <= 7) {
      return total // 1 rij
    } else if (total <= 14) {
      // Verdeel over 2 rijen, probeer zo gelijk mogelijk
      const perRow = Math.ceil(total / 2)
      return Math.min(perRow, 7) // Max 7 per rij
    }
    return 7 // Max 7 kolommen
  }

  const columns = calculateColumns(amountOfPoles)
  const hasTwoRows = amountOfPoles > 7
  const cardWidth = 240 // Card width in pixels
  const containerStyle = {
    gridTemplateColumns: `repeat(${columns}, ${cardWidth}px)`,
    maxWidth: `${columns * cardWidth + (columns - 1) * 30}px`
  }

  return (
    <div className={`dashboard ${hasTwoRows ? 'two-rows' : ''}`}>
      <header className="dashboard-header">
        <h1 className="dashboard-title">Live laadpaal monitoring</h1>
        <p className="dashboard-subtitle">Real-time status van alle laadpalen</p>
      </header>
      
      <main className="dashboard-main">
        <div className="poles-container" style={containerStyle}>
          {polesToDisplay.map((pole) => (
            <ChargingPoleCard key={pole.id} pole={pole} isCompact={hasTwoRows} />
          ))}
        </div>
      </main>
      
      <div className="logo-footer">
        <img src="/Infinity Logo RGB black.svg" alt="Infinity Logo" className="logo" />
      </div>
    </div>
  )
}

export default Dashboard

