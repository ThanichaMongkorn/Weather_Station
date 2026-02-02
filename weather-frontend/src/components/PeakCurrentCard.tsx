type PeakValue = {
  value: number | null
  time: string | null
}

type Props = {
  actual: PeakValue
  prediction: PeakValue
}

const PeakCurrentCard = ({ actual, prediction }: Props) => {
  return (
    <div className="bg-white rounded-xl shadow p-4 border border-green-200 h-full flex flex-col justify-between">
      <div className="flex items-center gap-2 mb-4">
        <div className="w-8 h-8 rounded-full bg-yellow-100 flex items-center justify-center">
          <span className="text-yellow-500">⚡</span>
        </div>
        <div className="font-semibold text-slate-800">Peak Current <span className="text-slate-400 font-normal">(Today)</span></div>
      </div>

      <div className="grid grid-cols-2 gap-4">
        <div>
          <div className="text-xs text-slate-500 uppercase font-semibold">Actual</div>
          <div className="text-3xl font-bold text-slate-800">
            {actual.value != null ? actual.value : 0} <span className="text-sm font-normal text-slate-500">A</span>
          </div>
          <div className="text-xs text-slate-400 mt-1">
            {actual.time ? `at ${actual.time}` : "-"}
          </div>
        </div>

        <div className="border-l pl-4">
          <div className="text-xs text-slate-500 uppercase font-semibold">Predicted</div>
          <div className="text-3xl font-bold text-slate-600">
            {prediction.value != null ? prediction.value : 0} <span className="text-sm font-normal text-slate-500">A</span>
          </div>
          <div className="text-xs text-slate-400 mt-1">
            {prediction.time ? `at ${prediction.time}` : "-"}
          </div>
        </div>
      </div>
    </div>
  )
}

export default PeakCurrentCard
