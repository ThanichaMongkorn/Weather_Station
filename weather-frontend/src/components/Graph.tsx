import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Tooltip,
  Legend,
} from "chart.js";
import { Line } from "react-chartjs-2";

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Tooltip,
  Legend
);

type GraphProps = {
  data: any;
};

const Graph = ({ data }: GraphProps) => {
  if (!data) return <p>Loading...</p>;

  const chartData = {
    labels: data.x,
    datasets: data.series.map((s: any) => ({
      label: s.name,
      data: s.data,
      tension: 0.3,
    })),
  };

  return <Line data={chartData} />;
};

export default Graph;
