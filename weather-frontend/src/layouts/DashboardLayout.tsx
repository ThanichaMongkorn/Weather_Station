import { Outlet } from "react-router-dom"
import Navbar from "../components/Navbar"

type MainLayoutProps = {
  station: string
  setStation: (station: string) => void
}

const MainLayout = ({ station, setStation }: MainLayoutProps) => {
  return (
    <div className="min-h-screen bg-slate-100">
      {/* Navbar แสดงทุกหน้าที่อยู่ใน MainLayout */}
      <Navbar station={station} setStation={setStation} />

      {/* Content ของแต่ละ page */}
      <main>
        <Outlet />
      </main>
    </div>
  )
}

export default MainLayout
