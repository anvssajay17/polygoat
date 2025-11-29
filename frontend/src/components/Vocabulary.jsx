import { useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import './Vocabulary.css'

const vocabularyCategories = [
  'Pronouns',
  'Verbs',
  'Adjectives',
  'Adverbs',
  'Prepositions',
  'Articles & Determiners',
  'Conjunctions',
  'Interjections'
]

function Vocabulary() {
  const { language } = useParams()
  const navigate = useNavigate()
  const [hoveredCategory, setHoveredCategory] = useState(null)

  const handleCategoryClick = (categoryName) => {
    // Convert category name to URL-friendly slug
    // Handle special characters like "&" in "Articles & Determiners"
    const categorySlug = categoryName
      .toLowerCase()
      .replace(/\s+/g, '-')
      .replace(/&/g, '&-')
      .replace(/[^a-z0-9-&]/g, '')
    navigate(`/learn/${language}/${categorySlug}`)
  }

  return (
    <div className="vocabulary-container">
      <div className="vocabulary-grid">
        {vocabularyCategories.map((category, index) => (
          <button
            key={category}
            className={`vocabulary-button ${hoveredCategory === category ? 'hovered' : ''}`}
            onClick={() => handleCategoryClick(category)}
            onMouseEnter={() => setHoveredCategory(category)}
            onMouseLeave={() => setHoveredCategory(null)}
            style={{ animationDelay: `${index * 0.1}s` }}
          >
            <span className="button-text">{category}</span>
            {hoveredCategory === category && (
              <div className="rain-effect">
                {category.split('').map((char, i) => (
                  <span
                    key={i}
                    className="rain-char"
                    style={{
                      animationDelay: `${i * 0.05}s`,
                      left: `${(i / category.length) * 100}%`
                    }}
                  >
                    {char}
                  </span>
                ))}
              </div>
            )}
          </button>
        ))}
      </div>
    </div>
  )
}

export default Vocabulary
