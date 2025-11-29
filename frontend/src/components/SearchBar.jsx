import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../config/axios'
import { isValidLanguage } from '../data/languages'
import GoatSpinner from './GoatSpinner'
import './SearchBar.css'

function SearchBar() {
  const navigate = useNavigate()
  const [searchQuery, setSearchQuery] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [errorMessage, setErrorMessage] = useState('')
  const [matchedLanguage, setMatchedLanguage] = useState('')

  const handleSearch = async () => {
    if (!searchQuery.trim()) {
      setErrorMessage('')
      setMatchedLanguage('')
      return
    }

    const normalizedQuery = searchQuery.trim().toLowerCase()
    
    // Validate if it's a valid language
    const validation = isValidLanguage(searchQuery)
    
    if (!validation.valid) {
      setErrorMessage('Please enter a valid language you want to learn or practice')
      setMatchedLanguage('')
      return
    }

    // Clear error and set matched language
    setErrorMessage('')
    setMatchedLanguage(validation.language)
    setIsLoading(true)
    
    // Convert language name to URL-friendly format
    const languageSlug = normalizedQuery === 'js' || normalizedQuery === 'javascript' 
      ? 'js' 
      : validation.language.toLowerCase().replace(/\s+/g, '-')
    
    // Small delay for UX, then navigate to language learning page
    setTimeout(() => {
      navigate(`/learn/${languageSlug}`)
      setIsLoading(false)
      setSearchQuery('')
      setMatchedLanguage('')
    }, 500)
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleSearch()
    }
  }

  const handleInputChange = (e) => {
    setSearchQuery(e.target.value)
    setErrorMessage('')
    setMatchedLanguage('')
  }

  return (
    <div className="search-container">
      <div className="search-bar">
        <input
          type="text"
          className="search-input"
          placeholder="What language do you want to learn?"
          value={searchQuery}
          onChange={handleInputChange}
          onKeyPress={handleKeyPress}
          disabled={isLoading}
        />
        <button
          className="search-button"
          onClick={handleSearch}
          disabled={isLoading || !searchQuery.trim()}
        >
          {isLoading ? (
            <svg className="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <circle cx="12" cy="12" r="10" strokeWidth="2" strokeDasharray="32" strokeDashoffset="32">
                <animate attributeName="stroke-dasharray" dur="2s" values="0 32;16 16;0 32;0 32" repeatCount="indefinite"/>
                <animate attributeName="stroke-dashoffset" dur="2s" values="0;-16;-32;-32" repeatCount="indefinite"/>
              </circle>
            </svg>
          ) : (
            <svg className="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="11" cy="11" r="8"/>
              <path d="m21 21-4.35-4.35"/>
            </svg>
          )}
        </button>
      </div>
      {isLoading && <GoatSpinner />}
      {errorMessage && !isLoading && (
        <div className="error-message">
          {errorMessage}
        </div>
      )}
      {matchedLanguage && !errorMessage && !isLoading && (
        <div className="matched-language">
          Learning {matchedLanguage}...
        </div>
      )}
    </div>
  )
}

export default SearchBar

