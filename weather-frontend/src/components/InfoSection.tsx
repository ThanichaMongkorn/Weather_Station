const InfoSection = () => {
  return (
    <div className="bg-white rounded-xl shadow-md p-6 mt-8">

      {/* Carbon Neutrality */}
      <div className="flex items-center gap-6">
        <div className="bg-lime-300 rounded-lg px-4 py-3 text-sm font-semibold">
          “Carbon neutrality”
          <p className="text-xs font-normal mt-1">
            ความเป็นกลางทางคาร์บอน
          </p>
        </div>

        <div className="flex items-center gap-3 text-lg">
          {/* 🏭 <span>➜</span> ☁️ */}
        </div>
      </div>

      <hr className="my-6 border-dashed" />

      {/* Net Zero */}
      <div className="flex items-center gap-6">
        <div className="bg-lime-300 rounded-lg px-4 py-3 text-sm font-semibold">
          “Net zero emissions”
          <p className="text-xs font-normal mt-1">
            การปล่อยก๊าซเรือนกระจกสุทธิเป็นศูนย์
          </p>
        </div>

        <div className="flex items-center gap-3 text-lg">
          {/* 🐄 🏭 <span>➜</span> ☀️ <span>+</span> 🌳 */}
        </div>
      </div>
    </div>
  )
}

export default InfoSection
