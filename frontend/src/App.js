
import { useEffect, useState } from 'react';

function App() {
  const [resultados, setResultados] = useState([]);

  useEffect(() => {
    fetch('http://localhost:8000/juegos/1/resultados')
      .then(res => res.json())
      .then(data => setResultados(data));
  }, []);

  return (
    <div>
      <h1>Resultados</h1>
      {resultados.map((resultado, index) => (
        <div key={index}>
          {resultado.Nombre} - {resultado["Score Principal"]}
        </div>
      ))}
    </div>
  );
}

export default App;