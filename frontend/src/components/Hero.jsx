import SearchBar from './SearchBar'
import './Hero.css'
import Footer from './Footer'

function Hero() {
  return (
    <div className="hero">
      <div className="logo-container">
        <img src="/logo.svg" alt="Polygoat AI" className="logo" />
      </div>
      <SearchBar />
      <Footer/>
    </div>
  )
}

export default Hero

