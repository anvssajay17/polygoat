import { useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import Footer from './Footer'
import './FunctionalLanguageSkills.css'

const functionalCategories = [
  { name: 'Daily Life Communication', icon: '🏠' },
  { name: 'Travel & Transportation', icon: '✈️' },
  { name: 'Food & Dining', icon: '🍽️' },
  { name: 'Shopping & Payments', icon: '🛒' },
  { name: 'Workplace & Office Communication', icon: '💼' },
  { name: 'Education & Learning', icon: '📚' },
  { name: 'Health & Emergencies', icon: '🏥' },
  { name: 'Social & Relationship Conversations', icon: '💬' },
  { name: 'Home & Family Situations', icon: '👨‍👩‍👧‍👦' },
  { name: 'Technology & Online Communication', icon: '💻' }
]

function FunctionalLanguageSkills() {
  const { language } = useParams()
  const navigate = useNavigate()
  const [hoveredCategory, setHoveredCategory] = useState(null)

  const handleCategoryClick = (categoryName) => {
    const categorySlug = categoryName
      .toLowerCase()
      .replace(/\s*&\s*/g, '-and-')   // & -> -and-
      .replace(/\s+/g, '-')           // spaces -> hyphens
      .replace(/[^a-z0-9-]/g, '')     // cleanup
    navigate(`/learn/${language}/${categorySlug}`)
  }

  return (
    <div className="functional-container">
      <div className="functional-grid">
        {functionalCategories.map((category, index) => (
          <button
            key={category.name}
            className={`functional-button ${hoveredCategory === category.name ? 'hovered' : ''}`}
            onClick={() => handleCategoryClick(category.name)}
            onMouseEnter={() => setHoveredCategory(category.name)}
            onMouseLeave={() => setHoveredCategory(null)}
            style={{ animationDelay: `${index * 0.1}s` }}
          >
            <div className="icon-wrapper">
              <span className="category-icon">{category.icon}</span>
            </div>
            <span className="category-name">{category.name}</span>
          </button>
        ))}
      </div>
      
    </div>
  )
}

export default FunctionalLanguageSkills
