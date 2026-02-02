import { LineChart, Line, ResponsiveContainer, XAxis, YAxis } from "recharts"
import graphIcon from "../assets/graph.png"

type Props = {
    actual: number | null
    prediction: number | null
    mae: number | null
    errorRate: number | null
    data: any[]
}

const PredictionErrorCard = ({ actual, prediction, mae, errorRate, data }: Props) => {
    const displayMae = mae ?? 0
    const displayErrorRate = errorRate ?? 0

    return (
        <div className="bg-white rounded-xl shadow p-4 min-w-[240px] border border-green-200 h-full flex flex-col justify-between">
            <div className="flex items-center gap-2 mb-2">
                <div className="w-8 h-8 flex items-center justify-center">
                    <img src={graphIcon} alt="Actual vs Prediction" className="w-full h-full object-contain" />
                </div>
                <div className="font-semibold text-slate-800">Actual vs Prediction</div>
            </div>

            <div className="flex justify-between items-end mt-2">
                <div>
                    <div className="text-xs text-slate-500 uppercase tracking-wide">MAE:</div>
                    <div className="text-2xl font-bold text-slate-800">
                        {displayMae.toFixed(1)} <span className="text-sm font-normal text-slate-500">A/hr</span>
                    </div>
                    <div className="text-xs text-slate-400 mt-1">
                        ~{displayErrorRate.toFixed(1)}% avg error today
                    </div>
                </div>

                <div className="h-12 w-24">
                    {/* Tiny Sparkline */}
                    <ResponsiveContainer width="100%" height="100%">
                        <LineChart data={data}>
                            <Line
                                type="monotone"
                                dataKey="actual"
                                stroke="#3b82f6"
                                strokeWidth={2}
                                dot={false}
                                isAnimationActive={false}
                            />
                            <Line
                                type="monotone"
                                dataKey="prediction"
                                stroke="#cbd5e1"
                                strokeWidth={2}
                                dot={false}
                                isAnimationActive={false}
                            />
                        </LineChart>
                    </ResponsiveContainer>
                </div>
            </div>
        </div>
    )
}

export default PredictionErrorCard
