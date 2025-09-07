import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer } from 'recharts';
import { useEffect, useState } from 'react';

function ChartTwo() {
  const [resultados, setResultados] = useState([]);

  useEffect(() => {
    fetch('http://localhost:8000/juegos/1/resultados')
      .then(res => res.json())
      .then(data => setResultados(data));
  }, []);

  const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884D8'];

  return (
    <div>
      <h2>Grafico 2</h2>
      <ResponsiveContainer width="100%" height={300}>
        <PieChart>
          <Pie
            data={resultados}
            dataKey="Score Principal"
            nameKey="Nombre"
            cx="50%"
            cy="50%"
            outerRadius={80}
            fill="#8884d8"
          >
            {resultados.map((entry, index) => (
              <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}

export default ChartTwo;