import { useState, useEffect } from 'react'
import Dashboard from './components/Dashboard'
import './App.css'

// Dummy data als fallback
const dummyData = {
  timestamp: new Date().toISOString(),
  amountOfPoles: 6,  // 1 row
  poles: [
    {
      id: 1,
      poleName: "Paal 1 - Socket 1",
      status: "Laden",
      power: 11.2,
      energy_delivered: 18.5,
      connected_duration: 95,
      max_power: 22
    },
    {
      id: 2,
      poleName: "Paal 2 - Socket 1",
      status: "Laden",
      power: 7.4,
      energy_delivered: 12.3,
      connected_duration: 100,
      max_power: 11
    },
    {
      id: 3,
      poleName: "Paal 3 - Socket 1",
      status: "Beschikbaar",
      power: null,
      energy_delivered: null,
      connected_duration: null,
      max_power: null
    },
    {
      id: 4,
      poleName: "Paal 4 - Socket 1",
      status: "Laden",
      power: 22.0,
      energy_delivered: 45.2,
      connected_duration: 123,
      max_power: 22
    },
    {
      id: 5,
      poleName: "Paal 5 - Socket 1",
      status: "Vol",
      power: null,
      energy_delivered: 52.8,
      connected_duration: 145,
      max_power: null,
      message: "Auto aangesloten"
    },
    {
      id: 6,
      poleName: "Paal 6 - Socket 1",
      status: "Beschikbaar",
      power: null,
      energy_delivered: null,
      connected_duration: null,
      max_power: null
    }
  ]
}

const STORAGE_KEY_AMOUNT_OF_POLES = 'laadpaal_amountOfPoles'

function App() {
  const [monitoringData, setMonitoringData] = useState(dummyData)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchMonitoringData()
    // Poll every 5 seconds for updates
    const interval = setInterval(fetchMonitoringData, 5000)
    return () => clearInterval(interval)
  }, [])

  const fetchMonitoringData = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/monitoring')
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }
      const data = await response.json()
      
      // Sla amountOfPoles op in localStorage bij eerste laad of als het verandert
      const storedAmount = localStorage.getItem(STORAGE_KEY_AMOUNT_OF_POLES)
      if (!storedAmount || parseInt(storedAmount) !== data.amountOfPoles) {
        localStorage.setItem(STORAGE_KEY_AMOUNT_OF_POLES, data.amountOfPoles.toString())
      }
      
      setMonitoringData(data)
      setError(null)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching monitoring data:', error)
      setError('Backend niet bereikbaar. Dummy data wordt getoond.')
      
      // Gebruik opgeslagen amountOfPoles als beschikbaar, anders dummy data
      const storedAmount = localStorage.getItem(STORAGE_KEY_AMOUNT_OF_POLES)
      const fallbackData = storedAmount 
        ? { ...dummyData, amountOfPoles: parseInt(storedAmount) }
        : dummyData
      
      setMonitoringData(fallbackData)
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="loading-container">
        <div>Laden...</div>
      </div>
    )
  }

  return (
    <div className="App">
      {error && (
        <div className="error-banner">
          {error}
        </div>
      )}
      <Dashboard data={monitoringData} />
    </div>
  )
}

export default App

