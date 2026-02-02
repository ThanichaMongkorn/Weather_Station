import { useEffect, useState } from "react"
import axios from "axios"
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  Legend,
  ResponsiveContainer,
  CartesianGrid,
} from "recharts"

/* ---------------- types ---------------- */
type PeakValue = {
  value: number | null
  time: string | null
}

type Props = {
  stationId: number
  date: string
  onStatsCalculated?: (stats: {
    peak: {
      actual: PeakValue
      prediction: PeakValue
    }
    total: {
      actual: number | null
      prediction: number | null
    }
    mae: number | null
    errorRate: number | null
    data: Point[]
  }) => void
}

type Point = {
  time: string
  actual?: number | null
  prediction?: number | null
}

/* ---------------- component ---------------- */
const ElectricCurrentGraph = ({
  stationId,
  date,
  onStatsCalculated,
}: Props) => {
  const [data, setData] = useState<Point[]>([])
  const [loading, setLoading] = useState(false)

  /* ---------------- fetch ---------------- */
  useEffect(() => {
    const fetchData = async () => {
      setLoading(true)
      try {
        const res = await axios.get(
          "http://localhost:8000/graph/electric-current",
          {
            params: { station_id: stationId, target_date: date },
          }
        )

        console.log("⚡ Electric API response:", res.data)

        // Validate response structure
        if (!res.data || !Array.isArray(res.data.series)) {
          console.warn("⚠️ Unexpected data structure:", res.data)
          setData([])
          return
        }

        // series[0] = "Actual (Raw Diff)"
        // series[1] = "Actual (Smoothed Hourly)"
        // series[2] = "Prediction"
        // series[3] = "Prediction (Aggregated)"
        const smoothedActual = res.data.series[1]?.data ?? []
        const prediction = res.data.series[2]?.data ?? []

        const map = new Map<string, Point>()

        smoothedActual.forEach((p: any) => {
          map.set(p.time, { time: p.time, actual: p.value })
        })

        prediction.forEach((p: any) => {
          if (!map.has(p.time)) {
            map.set(p.time, { time: p.time })
          }
          map.get(p.time)!.prediction = p.value
        })

        const merged = Array.from(map.values()).sort((a, b) =>
          a.time.localeCompare(b.time)
        )

        setData(merged)
      } catch (err) {
        console.error("❌ Electric graph error:", err)
        setData([])
      } finally {
        setLoading(false)
      }
    }

    fetchData()
  }, [stationId, date])

  /* ---------------- stats ---------------- */
  useEffect(() => {
    if (!data.length || !onStatsCalculated) return

    // Calculate Peaks
    const actualPeak = data.reduce<Point>(
      (max, p) =>
        p.actual != null && (max.actual == null || p.actual > max.actual)
          ? p
          : max,
      { time: "", actual: null }
    )

    const predictionPeak = data.reduce<Point>(
      (max, p) =>
        p.prediction != null &&
          (max.prediction == null || p.prediction > max.prediction)
          ? p
          : max,
      { time: "", prediction: null }
    )

    // Calculate Totals
    let actualTotal = 0
    let predictionTotal = 0
    let actualCount = 0
    let predictionCount = 0

    // Calculate MAE
    let sumAbsoluteError = 0
    let maeCount = 0

    data.forEach((p) => {
      if (typeof p.actual === "number") {
        actualTotal += p.actual
        actualCount++
      }
      if (typeof p.prediction === "number") {
        predictionTotal += p.prediction
        predictionCount++
      }
      if (typeof p.actual === "number" && typeof p.prediction === "number") {
        sumAbsoluteError += Math.abs(p.actual - p.prediction)
        maeCount++
      }
    })

    const mae = maeCount > 0 ? sumAbsoluteError / maeCount : null

    // Simple Error Rate based on totals difference (or could be MAPE, but let's use total diff % for now as per previous logic possibility, 
    // OR we can use the "avg error today" text from the design which implies a percentage)
    // The design says "~7.6% avg error today". This usually means MAPE or MAE/Capacity.
    // Let's use (MAE / Average Actual) * 100 or simply (Total Diff / Total Actual).
    // Let's stick to MAPE: sum(|(A-P)/A|)/N * 100.

    let sumMape = 0
    let mapeCount = 0
    data.forEach(p => {
      if (typeof p.actual === "number" && typeof p.prediction === "number" && p.actual !== 0) {
        sumMape += Math.abs((p.actual - p.prediction) / p.actual)
        mapeCount++
      }
    })
    const errorRate = mapeCount > 0 ? (sumMape / mapeCount) * 100 : 0

    onStatsCalculated({
      peak: {
        actual: {
          value: actualPeak.actual ?? null,
          time: actualPeak.actual ? actualPeak.time : null,
        },
        prediction: {
          value: predictionPeak.prediction ?? null,
          time: predictionPeak.prediction ? predictionPeak.time : null,
        },
      },
      total: {
        actual: actualCount > 0 ? actualTotal : null,
        prediction: predictionCount > 0 ? predictionTotal : null,
      },
      mae: mae,
      errorRate: errorRate,
      data: data // Pass full data for sparkline
    })
  }, [data, onStatsCalculated])

  /* ---------------- UI ---------------- */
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
      <LineChart data={data}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="time" />
        <YAxis />
        <Tooltip />
        <Legend />

        <Line
          connectNulls
          type="monotone"
          dataKey="actual"
          name="Actual (PV Hourly)"
          stroke="#16a34a"
          strokeWidth={2}
          dot={false}
        />

        <Line
          connectNulls
          type="monotone"
          dataKey="prediction"
          name="Prediction"
          stroke="#2563eb"
          strokeWidth={2}
          dot={false}
        />
      </LineChart>
    </ResponsiveContainer>
  )
}

export default ElectricCurrentGraph
