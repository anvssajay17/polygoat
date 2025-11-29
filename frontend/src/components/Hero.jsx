import SearchBar from './SearchBar'
import './Hero.css'

function Hero() {
  return (
    <div className="hero">
      <div className="logo-container">
        <img src="/logo.svg" alt="Polygoat AI" className="logo" />
      </div>
      <SearchBar />
    </div>
  )
}

export default Hero

