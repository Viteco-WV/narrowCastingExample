import React from 'react'
import { FaBolt, FaCar } from 'react-icons/fa'
import './ChargingPoleCard.css'

const ChargingPoleCard = ({ pole, isCompact = false }) => {
  const getStatusColor = () => {
    // All cards have dark grey background
    return '#111111' // Dark grey background
  }

  const getStatusDotColor = () => {
    switch (pole.status) {
      case 'Laden':
        return '#00E886' // Infinity green
      case 'Beschikbaar':
        return '#888888' // Grey
      case 'Vol':
        return '#FF8C00' // Light orange
      default:
        return '#888888'
    }
  }

  const getTextColor = () => {
    // All text is white on dark grey background
    return '#ffffff' // White
  }

  const isCharging = pole.status === 'Laden'
  const isAvailable = pole.status === 'Beschikbaar'
  const isFull = pole.status === 'Vol'

  // Format duration from minutes to readable format
  const formatDuration = (minutes) => {
    if (!minutes) return null
    const hours = Math.floor(minutes / 60)
    const mins = minutes % 60
    if (hours > 0) {
      return `${hours}u ${mins}m`
    }
    return `${mins}m`
  }

  return (
    <div className="pole-card-wrapper">
      <div 
        className={`pole-card ${isCompact ? 'compact' : ''}`}
        style={{ backgroundColor: getStatusColor() }}
      >
        {pole.poleName && (
          <div className="pole-name" style={{ color: '#ffffff' }}>
            {pole.poleName}
          </div>
        )}
        <div 
          className={`status-dot ${isCharging ? 'blinking' : ''}`}
          style={{ backgroundColor: getStatusDotColor() }}
        />
        
        <div className={`pole-visual ${isCharging ? 'charging-status' : ''}`}>
        {/* Horizontal bar - show for all statuses */}
        <div className="horizontal-bar-container">
          <div 
            className="horizontal-bar"
            style={{
              width: isFull ? '100%' : (isCharging && pole.statusCharging !== null && pole.statusCharging !== undefined 
                ? `${Math.min(Math.max(pole.statusCharging, 0), 100)}%` 
                : (isCharging && pole.energy_delivered ? `${Math.min((pole.energy_delivered / 100) * 100, 100)}%` : '0%')),
              backgroundColor: isFull ? '#FF8C00' : (isCharging ? '#00E886' : '#cccccc')
            }}
          />
        </div>

        {/* Lightning bolt */}
        <div 
          className="lightning-icon"
          style={{
            color: isCharging ? '#00E886' : (isFull ? '#FF8C00' : '#888888')
          }}
        >
          <FaBolt />
        </div>

        {/* Connection line - show for all statuses */}
        <div 
          className="connection-line" 
          style={{
            borderLeftColor: '#ffffff',
            opacity: 1
          }} 
        />

        {/* Car icon */}
        <div className="car-icon-container">
          <div 
            className="car-icon"
            style={{
              borderColor: isFull ? '#FF8C00' : (isCharging ? '#00E886' : '#ffffff'),
              color: isFull || isCharging ? '#ffffff' : '#888888',
              backgroundColor: isFull ? '#FF8C00' : (isCharging ? '#00E886' : '#ffffff')
            }}
          >
            <FaCar size={32} />
          </div>
        </div>
      </div>

      <div className="pole-info">
        {isCharging && (
          <>
            <div 
              className="charging-text"
              style={{ color: getTextColor() }}
            >
              Laden
            </div>
            <div className="info-row" style={{ marginTop: '12px' }}>
              <span className="info-label" style={{ color: getTextColor(), fontWeight: 400 }}>Vermogen</span>
              <span 
                className="info-value"
                style={{ color: getTextColor(), fontWeight: 400 }}
              >
                {pole.power} kW
              </span>
            </div>
            <div className="info-row">
              <span className="info-label" style={{ color: getTextColor(), fontWeight: 400 }}>Geladen</span>
              <span 
                className="info-value"
                style={{ color: getTextColor(), fontWeight: 400 }}
              >
                {Math.round(pole.energy_delivered || 0)} kWh
              </span>
            </div>
            <div className="info-row">
              <span className="info-label" style={{ color: getTextColor(), fontWeight: 400 }}>Aangesloten</span>
              <span 
                className="info-value"
                style={{ color: getTextColor(), fontWeight: 400 }}
              >
                {formatDuration(pole.connected_duration)}
              </span>
            </div>
          </>
        )}
        
        {isAvailable && (
          <>
            <div 
              className="available-text"
              style={{ color: getTextColor() }}
            >
              Beschikbaar
            </div>
            {/* Invisible placeholders to maintain same height as charging status */}
            <div className="info-row" style={{ marginTop: '12px', visibility: 'hidden' }}>
              <span className="info-label">Vermogen</span>
              <span className="info-value">0 kW</span>
            </div>
            <div className="info-row" style={{ visibility: 'hidden' }}>
              <span className="info-label">Geladen</span>
              <span className="info-value">0 kWh</span>
            </div>
            <div className="info-row" style={{ visibility: 'hidden' }}>
              <span className="info-label">Aangesloten</span>
              <span className="info-value">0m</span>
            </div>
          </>
        )}
        
        {isFull && (
          <>
            <div 
              className="full-text"
              style={{ color: getTextColor() }}
            >
              Vol
            </div>
            <div className="info-row" style={{ marginTop: '12px' }}>
              <span className="info-label" style={{ color: getTextColor(), fontWeight: 400 }}>Vermogen</span>
              <span 
                className="info-value"
                style={{ color: getTextColor(), fontWeight: 400 }}
              >
                0 kW
              </span>
            </div>
            <div className="info-row">
              <span className="info-label" style={{ color: getTextColor(), fontWeight: 400 }}>Geladen</span>
              <span 
                className="info-value"
                style={{ color: getTextColor(), fontWeight: 400 }}
              >
                {Math.round(pole.energy_delivered || 0)} kWh
              </span>
            </div>
            <div className="info-row">
              <span className="info-label" style={{ color: getTextColor(), fontWeight: 400 }}>Aangesloten</span>
              <span 
                className="info-value"
                style={{ color: getTextColor(), fontWeight: 400 }}
              >
                {formatDuration(pole.connected_duration)}
              </span>
            </div>
          </>
        )}
      </div>
      </div>
    </div>
  )
}

export default ChargingPoleCard

