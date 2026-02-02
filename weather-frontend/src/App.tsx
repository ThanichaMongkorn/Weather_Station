import { Routes, Route } from "react-router-dom"
import { useState } from "react"

import MainLayout from "./layouts/MainLayout"
import Home from "./pages/Home"
import Login from "./pages/Login"
import HealthChecks from "./pages/HealthChecks"
import Dashboard from "./pages/Dashboard"

function App() {
  const [station, setStation] = useState("30 years building")
  const [date, setDate] = useState(new Date())

  return (
    <Routes>
      {/* ✅ Layout ที่มี Navbar */}
      <Route
        element={
          <MainLayout
            station={station}
            setStation={setStation}
          />
        }
      >
        <Route path="/" element={<Home />} />
        <Route path="/healthchecks" element={<HealthChecks />} />
      </Route>

      {/* ❌ ไม่มี Navbar */}
      <Route path="/login" element={<Login />} />

      {/* ❌ Dashboard ไม่มี Navbar (มี Sidebar ของตัวเอง) */}
      <Route
        path="/dashboard/:station"
        element={<Dashboard date={date} />}
      />
    </Routes>
  )
}

export default App
