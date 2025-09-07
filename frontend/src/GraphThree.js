import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { useEffect, useState } from 'react';

function ChartThree() {
  const [resultados, setResultados] = useState([]);
  const [juegos, setJuegos] = useState([]);
  const [personas, setPersonas] = useState([]);
  const [selectedJuego, setSelectedJuego] = useState('');

useEffect(() => {
    if (selectedJuego) {
      fetch(`http://localhost:8000/juegos/${selectedJuego}/resultados`)
        .then(res => res.json())
        .then(data => setResultados(data));
    }
  }, [selectedJuego]);

useEffect(() => {
    fetch('http://localhost:8000/ObtenerJuegos')
      .then(res => res.json())
      .then(data => setJuegos(data));
  }, []);

  return (
    <div>
      <h2>Lista de Juegos</h2>
      {/* <ul>
        {juegos.map((juego) => (
          <li key={juego.id}>
            <strong>{juego.nombre}</strong>
          </li>
        ))}
      </ul> */}

    <div>
      <h2>Seleccionar Juego</h2>
      <select 
        value={selectedJuego} 
        onChange={(e) => setSelectedJuego(e.target.value)}
      >
        <option value="">-- Selecciona un juego --</option>
        {juegos.map((juego) => (
          <option key={juego.id} value={juego.id}>
            ID: {juego.id} - {juego.nombre}
          </option>
        ))}
      </select>

      {/* {selectedJuego && (
        <div>
          <h2>Personas del Juego {selectedJuego}</h2>
          <ul>
            {personas.map((persona, index) => (
              <li key={index}>
                {persona.Nombre} - Score: {persona["Score Principal"]}
              </li>
            ))}
          </ul>
        </div>
      )} */}
    </div>
      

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

export default ChartThree;