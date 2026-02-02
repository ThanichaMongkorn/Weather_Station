import { Link, useNavigate } from "react-router-dom";
import { useState } from "react";
import logo from "../assets/logo1.png";


type NavbarProps = {
  station: string;
  setStation: (station: string) => void;
};

const stations = [
  "30 years building"
  // "Station A",
  // "Station B"
];

const Navbar = ({ station, setStation }: NavbarProps) => {
  const [open, setOpen] = useState(false);
  const navigate = useNavigate();

  const handleSelect = (s: string) => {
    setStation(s);
    setOpen(false);

    // 👉 ไปหน้า Dashboard พร้อม station
    navigate(`/dashboard/${encodeURIComponent(s)}`);
  };

  return (
    <nav className="bg-white border-b shadow-sm">
      <div className="max-w-7xl mx-auto px-6 py-1 flex justify-between items-center">
        {/* Logo */}
        <Link
          to="/"
          className="flex items-center gap-2 font-bold text-green-700"
        >
          <img
                src={logo} 
                alt="Smart Energy"
                className="w-30 mb-2"
              /> 
              {/* Smart Energy */}
        </Link>

        {/* Menu */}
        <div className="relative flex items-center gap-6">
          {/* Dropdown */}
          <button
            onClick={() => setOpen(!open)}
            className="text-sm font-medium text-slate-700 hover:text-green-700"
          >
            Station ▾
          </button>

          {open && (
            <div className="absolute top-10 left-0 w-56 bg-white rounded-xl shadow-lg p-2 text-sm">
              {stations.map((s) => (
                <button
                  key={s}
                  onClick={() => handleSelect(s)}
                  className="block w-full text-left px-4 py-2 rounded-lg hover:bg-slate-100"
                >
                  {s}
                </button>
              ))}
            </div>
          )}

          <Link
            to="/login"
            className="px-5 py-2 rounded-xl text-sm font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition"
          >
            Setting Station
          </Link>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
