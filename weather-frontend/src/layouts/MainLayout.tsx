import { Outlet } from "react-router-dom"
import Navbar from "../components/Navbar" // ← เช็กตัวพิมพ์ใหญ่ B ด้วย

type MainLayoutProps = {
  station: string
  setStation: (station: string) => void
}

const MainLayout = ({ station, setStation }: MainLayoutProps) => {
  return (
    <div className="min-h-screen bg-slate-100">
      <Navbar station={station} setStation={setStation} />
      <Outlet />
    </div>
  )
}

export default MainLayout
