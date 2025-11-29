import { useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import Vocabulary from './Vocabulary'
import FunctionalLanguageSkills from './FunctionalLanguageSkills'
import './LanguagePage.css'
import Footer from './Footer'

function LanguagePage() {
  const { language } = useParams()

  // Format language name for display
  const formatLanguageName = (lang) => {
    if (!lang) return 'Language Learning'
    const langLower = lang.toLowerCase()
    if (langLower === 'js') return 'JavaScript'
    return lang
      .split('-')
      .map(word => word.charAt(0).toUpperCase() + word.slice(1).toLowerCase())
      .join(' ')
  }

  return (
    <div className="language-page">
      <Link to="/" className="back-button">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M19 12H5M12 19l-7-7 7-7"/>
        </svg>
        <span>Back to Home</span>
      </Link>
      <div className="language-page-container">
        <h1 className="language-heading">{formatLanguageName(language)}</h1>
        
        {/* Vocabulary Section */}
        <div className="section-container">
          <h2 className="section-title">Vocabulary</h2>
          <Vocabulary />
        </div>

        {/* Functional Language Skills Section */}
        <div className="section-container functional-section">
          <h2 className="section-title">Functional Language Skills</h2>
          <FunctionalLanguageSkills />
          <Footer/>
        </div>
      </div>
    
    </div>
  )
}

export default LanguagePage

