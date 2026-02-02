import React, { useState } from "react";
import DatePicker from "react-datepicker";
import "react-datepicker/dist/react-datepicker.min.css";

const Station_30years: React.FC = () => {
  const [selectedDate, setSelectedDate] = useState<Date | null>(new Date());

  return (
    <div className="min-h-screen flex bg-pink-100">
      {/* Sidebar */}
      <aside className="w-64 bg-pink-50 p-4 shadow-md">
        {/* Logo */}
        <div className="flex items-center gap-2 mb-6">
          <img src="/logo.png" alt="logo" className="w-10 h-10" />
          <h1 className="text-xl font-bold">Smart Energy</h1>
        </div>

        {/* Building selector */}
        <button className="w-full bg-black text-white py-2 rounded-full mb-3">
          30 years Building ▾
        </button>

        {/* Date Picker */}
        <div className="mb-4">
          <label className="block text-sm font-medium mb-1">Select Date</label>
          <DatePicker
            selected={selectedDate}
            onChange={(date) => setSelectedDate(date)}
            dateFormat="dd-MMM-yyyy"
            className="w-full bg-gray-300 rounded-lg px-3 py-2 cursor-pointer focus:outline-none"
            calendarClassName="rounded-xl shadow-lg"
            popperPlacement="bottom-start"
          />
        </div>

        {/* Menu */}
        <ul className="space-y-2 text-sm">
          <li className="p-2 rounded-lg bg-gray-200 font-semibold">⚡ Electric Current</li>
          <li className="p-2 rounded-lg text-gray-400">☀️ Sunlight</li>
          <li className="p-2 rounded-lg text-gray-400">🌡️ Temperature</li>
          <li className="p-2 rounded-lg text-gray-400">💧 Humidity</li>
          <li className="p-2 rounded-lg text-gray-400">⚙️ Pressure</li>
          <li className="p-2 rounded-lg text-gray-400">🌧️ Rainfall</li>
          <li className="p-2 rounded-lg text-gray-400">🌬️ Wind Speed</li>
          <li className="p-2 rounded-lg text-gray-400">🧭 Wind Direction</li>
        </ul>
      </aside>

      {/* Main content */}
      <main className="flex-1 p-6 bg-white relative">
        {/* Today card */}
        <div className="absolute top-6 right-6 bg-gray-100 rounded-xl p-4 shadow w-56">
          <h3 className="font-semibold mb-3">Today</h3>
          <div className="space-y-2 text-sm">
            <p>☀️ Sunlight <span className="text-green-600 float-right">↗ 10%</span></p>
            <p>🌡️ Temperature <span className="text-green-600 float-right">↗ 25%</span></p>
            <p>🌧️ Rainfall <span className="text-red-600 float-right">↘ -36%</span></p>
          </div>
        </div>

        {/* Placeholder for graph */}
        <div className="w-full h-[420px] mt-20 border-2 border-dashed border-gray-300 rounded-xl flex flex-col items-center justify-center text-gray-400">
          <p>Graph area (to be implemented)</p>
          <p className="text-sm mt-2">
            Selected date: {selectedDate?.toDateString()}
          </p>
        </div>
      </main>
    </div>
  );
};

export default Station_30years;
