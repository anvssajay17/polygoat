import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Hero from './components/Hero'
import LanguagePage from './components/LanguagePage'
import Result from './components/Result'
import LanguageLearning from './pages/LanguageLearning'
import './App.css'

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Hero />} />
        <Route path="/learn/:language" element={<LanguagePage />} />
        <Route path="/learn/:language/:category" element={<Result />} />
        <Route path="/learn-old/:language" element={<LanguageLearning />} />
      </Routes>
    </Router>
  )
}

export default App
