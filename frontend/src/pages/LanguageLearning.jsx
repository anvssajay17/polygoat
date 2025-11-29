import { useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import Vocabulary from '../components/Vocabulary'
import FunctionalLanguageSkills from '../components/FunctionalLanguageSkills'
import './LanguageLearning.css'

function LanguageLearning() {
  const { language } = useParams()
  const [activeTab, setActiveTab] = useState('vocabulary')

  // Format language name for display
  const formatLanguageName = (lang) => {
    if (!lang) return 'Language Learning'
    const langLower = lang.toLowerCase()
    if (langLower === 'js') return 'JavaScript'
    // Convert URL slug (e.g., "spanish" or "old-english") to proper case
    return lang
      .split('-')
      .map(word => word.charAt(0).toUpperCase() + word.slice(1).toLowerCase())
      .join(' ')
  }

  return (
    <div className="language-learning-page">
      <Link to="/" className="back-button">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M19 12H5M12 19l-7-7 7-7"/>
        </svg>
        <span>Back to Home</span>
      </Link>
      <div className="language-learning-container">
        <h1 className="language-heading">{formatLanguageName(language)}</h1>
        
        <div className="tabs-container">
          <button
            className={`tab-button ${activeTab === 'vocabulary' ? 'active' : ''}`}
            onClick={() => setActiveTab('vocabulary')}
          >
            Vocabulary
          </button>
          <button
            className={`tab-button ${activeTab === 'functional' ? 'active' : ''}`}
            onClick={() => setActiveTab('functional')}
          >
            Functional Language Skills
          </button>
        </div>

        <div className="content-container">
          {activeTab === 'vocabulary' ? (
            <Vocabulary language={language} />
          ) : (
            <FunctionalLanguageSkills language={language} />
          )}
        </div>
      </div>
    </div>
  )
}

export default LanguageLearning

