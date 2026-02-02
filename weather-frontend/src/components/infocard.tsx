type InfoCardProps = {
  title: string
  description: string
}

const InfoCard = ({ title, description }: InfoCardProps) => {
  return (
    <div
      className="
        bg-white rounded-2xl p-8
        border border-slate-100
        shadow-sm hover:shadow-lg
        transition-all duration-300
      "
    >
      <h3 className="text-xl font-semibold text-green-700 mb-3">
        {title}
      </h3>

      <p className="text-slate-600 leading-relaxed">
        {description}
      </p>
    </div>
  )
}

export default InfoCard
