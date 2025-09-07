import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { useEffect, useState } from 'react';

function ChartOne() {
  const [resultados, setResultados] = useState([]);

useEffect(() => {
    fetch('http://localhost:8000/juegos/1/resultados')
      .then(res => res.json())
      .then(data => setResultados(data));
  }, []);

  return (
    <div>
      <h2>Resultados del Juego</h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={resultados}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="Nombre" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="Score Principal" fill="#8884d8" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}

export default ChartOne;