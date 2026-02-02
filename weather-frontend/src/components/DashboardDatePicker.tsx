import { useState } from "react"

type Props = {
  value: Date
  onChange: (date: Date) => void
}

const months = [
  "Jan","Feb","Mar","Apr","May","Jun",
  "Jul","Aug","Sep","Oct","Nov","Dec"
]

const weekdays = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

const DashboardDatePicker = ({ value, onChange }: Props) => {
  const [viewDate, setViewDate] = useState(new Date(value))
  const [mode, setMode] = useState<"date" | "month" | "year">("date")

  const year = viewDate.getFullYear()
  const month = viewDate.getMonth()

  /* ---------------- NAVIGATION ---------------- */

  const prev = () => {
    if (mode === "date")
      setViewDate(new Date(year, month - 1, 1))
    if (mode === "year")
      setViewDate(new Date(year - 12, 0, 1))
  }

  const next = () => {
    if (mode === "date")
      setViewDate(new Date(year, month + 1, 1))
    if (mode === "year")
      setViewDate(new Date(year + 12, 0, 1))
  }

  /* ---------------- YEAR GRID ---------------- */

  const renderYears = () => {
    const start = Math.floor(year / 12) * 12
    return (
      <div className="grid grid-cols-4 gap-2 p-3">
        {Array.from({ length: 12 }).map((_, i) => {
          const y = start + i
          return (
            <button
              key={y}
              onClick={() => {
                setViewDate(new Date(y, month, 1))
                setMode("month")
              }}
              className={`
                py-2 rounded-lg text-sm
                ${
                  y === value.getFullYear()
                    ? "bg-green-600 text-white"
                    : "hover:bg-slate-100"
                }
              `}
            >
              {y + 543 /* แสดง พ.ศ. */}
            </button>
          )
        })}
      </div>
    )
  }

  /* ---------------- MONTH GRID ---------------- */

  const renderMonths = () => (
    <div className="grid grid-cols-3 gap-2 p-3">
      {months.map((m, i) => (
        <button
          key={m}
          onClick={() => {
            setViewDate(new Date(year, i, 1))
            setMode("date")
          }}
          className={`
            py-2 rounded-lg text-sm
            ${
              i === value.getMonth()
                ? "bg-green-600 text-white"
                : "hover:bg-slate-100"
            }
          `}
        >
          {m}
        </button>
      ))}
    </div>
  )

  /* ---------------- DATE GRID ---------------- */

  const renderDates = () => {
    const firstDay = new Date(year, month, 1)
    const startDay = (firstDay.getDay() + 6) % 7
    const daysInMonth = new Date(year, month + 1, 0).getDate()

    return (
      <>
        <div className="grid grid-cols-7 text-xs text-slate-400 mb-2">
          {weekdays.map((d) => (
            <div key={d} className="text-center">{d}</div>
          ))}
        </div>

        <div className="grid grid-cols-7 gap-1">
          {Array.from({ length: startDay }).map((_, i) => (
            <div key={i} />
          ))}

          {Array.from({ length: daysInMonth }).map((_, i) => {
            const day = i + 1
            const isSelected =
              day === value.getDate() &&
              month === value.getMonth() &&
              year === value.getFullYear()

            return (
              <button
                key={day}
                onClick={() =>
                  onChange(new Date(year, month, day))
                }
                className={`
                  h-8 rounded-full text-sm
                  ${
                    isSelected
                      ? "bg-green-600 text-white"
                      : "hover:bg-slate-100"
                  }
                `}
              >
                {day}
              </button>
            )
          })}
        </div>
      </>
    )
  }

  /* ---------------- RENDER ---------------- */

  return (
    <div className="bg-white rounded-xl shadow-lg w-72 p-3">
      {/* Header */}
        <div className="flex items-center justify-between mb-3">
        {/* Prev */}
        <button
            onClick={prev}
            className="
            px-3 py-1 text-lg font-semibold
            rounded-lg cursor-pointer
            hover:bg-slate-100 transition
            "
        >
            &lt;
        </button>

        {/* Month + Year with background */}
        <div className="flex items-center gap-1 bg-green-500 rounded-lg px-8 py-1 shadow-sm">
            {/* Month */}
            <span
            onClick={() => setMode("month")}
            className={`
                px-2 py-1 rounded-md text-sm cursor-pointer transition
                ${
                mode === "month"
                    ? "bg-green-600 text-white"
                    : "hover:bg-white hover:text-green-600"
                }
            `}
            >
            {months[month]}
            </span>

            {/* Year */}
            <span
            onClick={() => setMode("year")}
            className={`
                px-2 py-1 rounded-md text-sm cursor-pointer transition
                ${
                mode === "year"
                    ? "bg-green-600 text-white"
                    : "hover:bg-white hover:text-green-600"
                }
            `}
            >
            {year}
            </span>
        </div>

        {/* Next */}
        <button
            onClick={next}
            className="
            px-3 py-1 text-lg font-semibold
            rounded-lg cursor-pointer
            hover:bg-slate-100 transition
            "
        >
            &gt;
        </button>
        </div>

      {mode === "year" && renderYears()}
      {mode === "month" && renderMonths()}
      {mode === "date" && renderDates()}
    </div>
  )
}

export default DashboardDatePicker
