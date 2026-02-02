import Navbar from "../components/Navbar"
import Hero from "../components/Hero"
import InfoSection from "../components/InfoSection"

const Home = () => {
  return (
    <div className="bg-slate-100 min-h-screen">
      <Hero />
      <main className="max-w-6xl mx-auto px-6">
        <InfoSection />
      </main>
    </div>
  )
}

export default Home
