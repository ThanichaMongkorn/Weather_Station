import { useEffect, useState } from "react"
import axios from "axios"
import {
  AreaChart,
  Area,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
} from "recharts"

type Props = {
  stationId: number
  date: string
  metric: string
}

type Point = {
  time: string
  value: number | null
}

const WeatherGraph = ({ stationId, date, metric }: Props) => {
  const [data, setData] = useState<Point[]>([])
  const [label, setLabel] = useState("")
  const [unit, setUnit] = useState("")
  const [loading, setLoading] = useState(false)


  useEffect(() => {
    const fetchData = async () => {
      setLoading(true)
      try {
        const res = await axios.get("http://localhost:8000/graph/weather", {
          params: {
            station_id: stationId,
            target_date: date,
            metric,
          },
        })
        console.log("🌦 Weather API response:", res.data)

        // Ensure data is always an array
        if (res.data && Array.isArray(res.data.data)) {
          setData(res.data.data)
        } else {
          console.warn("⚠️ Unexpected data structure:", res.data)
          setData([])
        }
      } catch (err) {
        console.error("❌ Weather graph error", err)
        setData([])
      } finally {
        setLoading(false)
      }
    }

    fetchData()
  }, [stationId, date, metric])

  if (loading) {
    return (
      <div className="h-full flex flex-col items-center justify-center text-slate-500 gap-2">
        <div className="animate-spin rounded-full h-8 w-8 border-2 border-slate-300 border-t-slate-600" />
        <span>Loading...</span>
      </div>
    )
  }

  if (data.length === 0) {
    return (
      <div className="h-full flex items-center justify-center text-slate-400">
        No data available
      </div>
    )
  }

  return (
    <ResponsiveContainer width="100%" height="100%">
      <AreaChart data={data}>
        <defs>
          <linearGradient id="colorMetric" x1="0" y1="0" x2="0" y2="1">
            <stop offset="5%" stopColor="#2563eb" stopOpacity={0.4} />
            <stop offset="95%" stopColor="#2563eb" stopOpacity={0.05} />
          </linearGradient>
        </defs>

        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="time" />
        <YAxis />
        <Tooltip />

        <Area
          type="monotone"
          dataKey="value"
          fill="url(#colorMetric)"
          stroke="none"
          connectNulls
        />

        <Line
          type="monotone"
          dataKey="value"
          stroke="#2563eb"
          strokeWidth={2}
          dot={{ r: 3 }}
          activeDot={{ r: 6 }}
          connectNulls
        />
      </AreaChart>
    </ResponsiveContainer>
  )
}

export default WeatherGraph
