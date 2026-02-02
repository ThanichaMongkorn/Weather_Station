import { Link, useParams, useNavigate } from "react-router-dom"
import { useState, useRef, useEffect, useCallback } from "react"

import WeatherGraph from "../components/WeatherGraph"
import ElectricCurrentGraph from "../components/ElectricCurrentGraph"
import DashboardDatePicker from "../components/DashboardDatePicker"
import PeakCurrentCard from "../components/PeakCurrentCard"
import PredictionErrorCard from "../components/PredictionErrorCard"

import logo from "../assets/logo1.png"

/* ------------------ menu ------------------ */
const menu = [
  { key: "electric", label: "⚡ Electric Current" },
  { key: "sunlight", label: "☀️ Sunlight" },
  { key: "temperature", label: "🌡️ Temperature" },
  { key: "humidity", label: "💧 Humidity" },
  { key: "pressure", label: "📊 Pressure" },
  { key: "rainfall", label: "🌧️ Rainfall" },
  { key: "windSpeed", label: "💨 Wind Speed" },
  { key: "windDirection", label: "🧭 Wind Direction" },
]

/* ------------------ station mapping ------------------ */
const stations = ["30 years building", "Station A", "Station B"]

const stationMap: Record<string, number> = {
  "30 years building": 1,
  "Station A": 2,
  "Station B": 3,
}

const metricMap: Record<string, string> = {
  electric: "electric",
  sunlight: "sunlight",
  temperature: "temperature",
  humidity: "humidity",
  pressure: "pressure",
  rainfall: "rainfall",
  windSpeed: "wind_speed",
  windDirection: "wind_direction",
}

type PeakValue = {
  value: number | null
  time: string | null
}

type DashboardProps = {
  date?: Date
}

const Dashboard = ({ date }: DashboardProps) => {
  /* ------------------ params (SAFE) ------------------ */
  const { station: stationParam } = useParams<{ station?: string }>()
  const navigate = useNavigate()

  const station = stationParam
    ? decodeURIComponent(stationParam)
    : "30 years building"

  const stationId = stationMap[station] ?? 1

  /* ------------------ state ------------------ */
  const [selectedDate, setSelectedDate] = useState<Date>(date ?? new Date())
  const [selectedMetric, setSelectedMetric] = useState("electric")
  const [openCalendar, setOpenCalendar] = useState(false)
  const [openStation, setOpenStation] = useState(false)

  const [actualPeak, setActualPeak] = useState<PeakValue>({
    value: null,
    time: null,
  })

  const [predictionPeak, setPredictionPeak] = useState<PeakValue>({
    value: null,
    time: null,
  })

  const [actualTotal, setActualTotal] = useState<number | null>(null)
  const [predictionTotal, setPredictionTotal] = useState<number | null>(null)

  const stationRef = useRef<HTMLDivElement>(null)
  const calendarRef = useRef<HTMLDivElement>(null)

  const activeMenu = menu.find((m) => m.key === selectedMetric)

  const formatDate = (d: Date) =>
    d.toLocaleDateString("en-CA") // YYYY-MM-DD

  /* ------------------ click outside ------------------ */
  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      const target = event.target as Node

      if (
        openStation &&
        stationRef.current &&
        !stationRef.current.contains(target)
      ) {
        setOpenStation(false)
      }

      if (
        openCalendar &&
        calendarRef.current &&
        !calendarRef.current.contains(target)
      ) {
        setOpenCalendar(false)
      }
    }

    document.addEventListener("mousedown", handleClickOutside)
    return () =>
      document.removeEventListener("mousedown", handleClickOutside)
  }, [openStation, openCalendar])

  /* ------------------ debug (optional) ------------------ */
  useEffect(() => {
    console.log("📍 station:", station)
    console.log("🆔 stationId:", stationId)
    console.log("📊 metric:", selectedMetric)
  }, [station, stationId, selectedMetric])

  /* ------------------ peak callback ------------------ */
  const [mae, setMae] = useState<number | null>(null)
  const [errorRate, setErrorRate] = useState<number | null>(null)
  const [chartData, setChartData] = useState<any[]>([])

  /* ------------------ stats callback ------------------ */
  const handleStatsCalculated = useCallback(
    ({ peak, total, mae, errorRate, data }: any) => {
      setActualPeak(peak.actual)
      setPredictionPeak(peak.prediction)
      setActualTotal(total.actual)
      setPredictionTotal(total.prediction)
      setMae(mae)
      setErrorRate(errorRate)
      setChartData(data)
    },
    []
  )

  return (
    <div className="flex min-h-screen bg-slate-100">
      {/* ---------------- Sidebar ---------------- */}
      <aside className="w-64 bg-white border-r p-4">
        <div className="mb-4 flex justify-center">
          <Link to="/">
            <img src={logo} alt="Smart Energy" className="w-30 mb-2" />
          </Link>
        </div>

        {/* Station dropdown */}
        <div ref={stationRef} className="relative mb-4">
          <div
            onClick={() => setOpenStation((p) => !p)}
            className="bg-green-600 text-white rounded-xl px-4 py-2 text-sm cursor-pointer flex justify-between"
          >
            <span className="truncate">{station}</span>
            <span>▾</span>
          </div>

          {openStation && (
            <div className="absolute left-0 mt-2 w-full bg-white rounded-xl shadow z-50">
              {stations.map((s) => (
                <div
                  key={s}
                  onClick={() => {
                    setOpenStation(false)
                    navigate(`/dashboard/${encodeURIComponent(s)}`)
                  }}
                  className={`px-4 py-2 cursor-pointer hover:bg-slate-100 ${s === station ? "bg-green-50 font-semibold" : ""
                    }`}
                >
                  {s}
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Menu */}
        <ul className="space-y-2">
          {menu.map((item) => (
            <li
              key={item.key}
              onClick={() => setSelectedMetric(item.key)}
              className={`px-4 py-2 rounded-lg cursor-pointer ${selectedMetric === item.key
                ? "bg-blue-600 text-white font-semibold"
                : "hover:bg-slate-100"
                }`}
            >
              {item.label}
            </li>
          ))}
        </ul>
      </aside>

      {/* ---------------- Main ---------------- */}
      <main className="flex-1 p-6 flex flex-col gap-4 overflow-auto">
        <div className="flex justify-between items-center mb-2">
          <h1 className="text-xl font-bold">{activeMenu?.label}</h1>

          {/* Calendar */}
          <div ref={calendarRef} className="relative">
            <div
              onClick={() => setOpenCalendar((p) => !p)}
              className="bg-white rounded-xl shadow px-4 py-3 flex items-center gap-3 cursor-pointer hover:bg-slate-50 transition-colors"
            >
              <span className="text-lg">📅</span>
              <span className="text-base font-medium text-slate-700">
                {selectedDate.toLocaleDateString("en-GB")}
              </span>
            </div>

            {openCalendar && (
              <div className="absolute right-0 mt-2 z-50">
                <DashboardDatePicker
                  value={selectedDate}
                  onChange={(d: Date) => {
                    setSelectedDate(d)
                    setOpenCalendar(false)
                  }}
                />
              </div>
            )}
          </div>
        </div>

        {/* Stats Cards */}
        {selectedMetric === "electric" && (
          <div className="flex flex-wrap gap-4">
            <div className="flex-1 min-w-[300px]">
              <PeakCurrentCard
                actual={actualPeak}
                prediction={predictionPeak}
              />
            </div>
            <div className="flex-1 min-w-[300px]">
              <PredictionErrorCard
                actual={actualTotal}
                prediction={predictionTotal}
                mae={mae}
                errorRate={errorRate}
                data={chartData}
              />
            </div>
          </div>
        )}

        {/* Graph */}
        <div className="bg-white rounded-xl shadow p-4 flex-1 min-h-[400px]">
          {selectedMetric === "electric" ? (
            <ElectricCurrentGraph
              stationId={stationId}
              date={formatDate(selectedDate)}
              onStatsCalculated={handleStatsCalculated}
            />
          ) : metricMap[selectedMetric] ? (
            <WeatherGraph
              stationId={stationId}
              date={formatDate(selectedDate)}
              metric={metricMap[selectedMetric]}
            />
          ) : (
            <div className="text-slate-400">
              Invalid metric selected
            </div>
          )}
        </div>
      </main>
    </div>
  )
}

export default Dashboard
