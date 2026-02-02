import { useState } from "react"

type Sensor = {
  id: string
  type: string
  status: "Online" | "Offline"
  lastSeen: string
}

const mockData: Record<string, Sensor[]> = {
  "Station 30 years building": [
    {
      id: "NUCLEO-L476RG",
      type: "MCU",
      status: "Online",
      lastSeen: "23:41",
    },
    {
      id: "XY-MD02 SHT20 Temp+Hum+Pressure",
      type: "Temperature & Humidity & Pressure",
      status: "Online",
      lastSeen: "22:10",
    },
    {
      id: "Wind Speed Sensor",
      type: "Wind Speed Sensor",
      status: "Online",
      lastSeen: "22:10",
    },
    {
      id: "Wind Direction Sensor",
      type: "Wind Direction Sensor",
      status: "Offline", // ✅ แก้แล้ว
      lastSeen: "22:10",
    },
    {
      id: "Ambient Light Sensor",
      type: "Lux Meter",
      status: "Online",
      lastSeen: "22:10",
    },
    {
      id: "VMS-YL-3006",
      type: "Rainfall",
      status: "Online",
      lastSeen: "22:10",
    },
    {
      id: "RTD PT100 3M",
      type: "PV - Temp",
      status: "Online",
      lastSeen: "22:10",
    },
  ],
  "Station B": [
    {
      id: "S-101",
      type: "Solar Irradiance",
      status: "Online",
      lastSeen: "23:45",
    },
  ],
}

const HealthChecks = () => {
  // ✅ default เป็น station ที่มีอยู่จริง
  const stationKeys = Object.keys(mockData)
  const [station, setStation] = useState(stationKeys[0])

  const sensors = mockData[station] ?? []

  return (
    <div className="min-h-screen bg-slate-100">
      <main className="max-w-6xl mx-auto px-6 py-10">
        {/* Header */}
        <div className="flex items-center justify-between mb-6">
          <h1 className="text-2xl font-bold text-slate-800">
            Sensor Health Checks
          </h1>

          {/* Station Dropdown */}
          <select
            value={station}
            onChange={(e) => setStation(e.target.value)}
            className="
              px-4 py-2 rounded-lg border
              bg-white shadow-sm
              focus:outline-none focus:ring-2 focus:ring-green-500
            "
          >
            {stationKeys.map((s) => (
              <option key={s} value={s}>
                {s}
              </option>
            ))}
          </select>
        </div>

        {/* Table */}
        <div className="bg-white rounded-xl shadow overflow-hidden">
          <table className="w-full text-left">
            <thead className="bg-slate-100 text-slate-600 text-sm">
              <tr>
                <th className="px-6 py-3">Sensor ID</th>
                <th className="px-6 py-3">Type</th>
                <th className="px-6 py-3">Status</th>
                <th className="px-6 py-3">Last Seen</th>
              </tr>
            </thead>

            <tbody>
              {sensors.length === 0 ? (
                <tr>
                  <td
                    colSpan={4}
                    className="px-6 py-10 text-center text-slate-500"
                  >
                    No sensor data available
                  </td>
                </tr>
              ) : (
                sensors.map((sensor) => (
                  <tr key={sensor.id} className="border-t">
                    <td className="px-6 py-4">{sensor.id}</td>
                    <td className="px-6 py-4">{sensor.type}</td>

                    {/* Status */}
                    <td className="px-6 py-4">
                      <span
                        className={`px-3 py-1 rounded-full text-sm font-semibold
                          ${
                            sensor.status === "Online"
                              ? "bg-green-100 text-green-700"
                              : "bg-red-100 text-red-700"
                          }
                        `}
                      >
                        {sensor.status}
                      </span>
                    </td>

                    {/* Last Seen */}
                    <td className="px-6 py-4 text-slate-600">
                      {sensor.lastSeen}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </main>
    </div>
  )
}

export default HealthChecks
