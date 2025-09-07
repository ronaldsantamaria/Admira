# Admira — Reto

**Objetivo:** Construir en **3 horas** un mini‑dashboard con **React** que:

1. Consuma **una API** (a tu elección),
2. Aplique **al menos 3 transformaciones** de datos,
3. Muestre **≥ 4 visualizaciones**,
4. Incluya **filtros** (rango de fechas + 1 dimensión),
5. Entregue **evidencia de ejecución real** (trazas y envío a webhook).

> Importante: Este reto involucra JavaScript con una llamada a API y elementos de backend (p. ej., manejo de datos o integraciones simples). Esperamos un cliente en React y un backend ligero (API routes o un pequeño servidor Node) que gestione las llamadas, cabeceras y registros.
> 

---

## 🧱 Alcance & Tiempo

- **Tiempo total:** 3 horas desde tu **primer commit** (verificaremos el historial).
- **Prioridad:** flujo end‑to‑end (API → transformaciones → gráficos → filtros → evidencia).
- **Stack sugerido:** React + TypeScript (Vite o Next.js), Recharts o Chart.js.
    
    Puedes usar fetch/axios, y un backend ligero con Node/Express o API routes (Next).
    

---

## 📡 Fuente de datos (elige libremente)

- Puedes usar **cualquier API** que exponga datos con **fechas/tiempos** y **métricas numéricas**.
- Si el proveedor ofrece **sandbox/test/dummy data**, puedes usarlo.
- Si no hay sandbox o te complica en el tiempo, **crea un JSON fixture** basado en su documentación y **sírvelo desde tu propio backend** (por ejemplo, en un endpoint `/mock`) para mantener la trazabilidad.

**Restricciones:**

- Evita flujos **OAuth** (por tiempo). Si necesitas API key, colócala en `.env.local` y **no la subas**.
- **No llames la API directamente desde el navegador**: todas las llamadas deben pasar por tu backend.

---

## ✅ Requisitos funcionales

### 1) Integración & Backend

- Implementa un **backend ligero** (Node/Express o API routes)
    
    

### 2) Transformaciones (al menos 3)

Elige tres o más:

- **Agregación temporal** (día/semana/mes).
- **Cálculos de tasa** (p. ej. ratio = a/b, % cambio).
- **Rolling window** (p. ej., media móvil de 7 días).
- **Top‑N** por una métrica.
- **Normalización/deduplicación** (si aplica).
- **Join** entre 2 endpoints de la misma fuente.

### 3) Visualizaciones (≥ 3)

- **Líneas** para tendencias temporales.
- **Barras** para comparativas/Top‑N.
    
    Opcional: **Donut/Pie** para distribuciones.
    

### 4) Interactividad

- **Filtros:** rango de fechas + 1 dimensión (ej.: categoría/país/label).
- **Tooltips** con valores exactos.
- **Drill‑down simple:** al hacer click, muestra detalle debajo (tabla o sección).

### 5) Experiencia & Errores

- Estados **cargando / error / vacío** claros.
- Mensajes amigables ante fallos de red o rate‑limit.
- **Responsive** básico (grid/flex) y diseño limpio.

---

## 🔐 Variables de entorno

Crea un `.env.local` (no subir) con, por ejemplo:

```
ADMIRA_TOKEN=YOUR_TOKEN_HERE
WEBHOOK_URL=YOUR_WEBHOOK_URL_HERE
API_KEY=<si tu API lo requiere>

```

Incluye un `.env.example` **sin** valores reales.

---

## 🧪 Backend de referencia (opcional)

> Puedes usar tu propia implementación. Este snippet es opcional y solo de apoyo.
> 

```tsx
// server/index.ts
import express from 'express';
import fs from 'fs';
import path from 'path';

// Usa fetch nativo en Node 18+ o instala node-fetch
const app = express();
const PORT = process.env.PORT || 3001;
const ADMIRA_TOKEN = process.env.ADMIRA_TOKEN || '';
const logDir = path.join(__dirname, 'logs');
fs.mkdirSync(logDir, { recursive: true });
const traceFile = path.join(logDir, 'http_trace.jsonl');

app.get('/proxy', async (req, res) => {
  const url = String(req.query.url || '');
  if (!url) return res.status(400).json({ error: 'Missing url param' });

  const start = Date.now();
  try {
    const r = await fetch(url, { headers: { 'X-Admira-Token': ADMIRA_TOKEN } });
    const data = await r.json();
    const entry = {
      ts: new Date().toISOString(),
      method: 'GET',
      url_base: url.split('?')[0],
      status: r.status,
      duration_ms: Date.now() - start,
      headers: { 'x-admira-token': ADMIRA_TOKEN ? 'set' : 'missing' }
    };
    fs.appendFileSync(traceFile, JSON.stringify(entry) + '\n');
    res.status(r.status).json(data);
  } catch (e: any) {
    fs.appendFileSync(traceFile, JSON.stringify({
      ts: new Date().toISOString(), error: e?.message || 'unknown'
    }) + '\n');
    res.status(500).json({ error: 'Proxy error' });
  }
});

// Ejemplo de fixture local servido desde el backend
app.get('/mock', (_req, res) => {
  res.json({
    items: [
      // coloca aquí tu JSON de ejemplo con fechas y métricas
    ]
  });
});

app.listen(PORT, () => console.log(`Backend listening on :${PORT}`));

```

---

## 📦 Entregables

Incluye en tu **README.md**:

- **Fuente/API** elegida y endpoints (o `/mock` si usas fixture).
- Cómo correr: `npm i && npm run dev` (o equivalente).
- Variables de entorno utilizadas.
- Transformaciones implementadas (con fórmulas/explicación).
- Decisiones de diseño y trade‑offs.
- **Declaración de uso de IA** (si la usaste, en qué parte).

Entrega:

1. **Repositorio GitHub** (público o privado con acceso).
2. **URL de la app** (Vercel/Netlify) — opcional pero suma puntos.
3. **Video corto (5–8 min)** o **GIF** mostrando:
    - App corriendo,
    - Cambio de filtros y drill‑down,
    - El archivo `server/logs/http_trace.jsonl` creciendo en vivo.
4. Archivo **`server/logs/http_trace.jsonl`** dentro del repo.

---

## 🙋‍♀️ FAQ

**¿Puedo elegir cualquier proveedor?**

Sí. Puedes usar endpoints públicos, sandbox/test/dummy del proveedor o un fixture local servido por tu backend si te ahorra tiempo.

**¿Puedo usar IA?**

Como apoyo puntual. Indica en el README dónde la usaste. Debes poder explicar tu código; podríamos pedir un mini‑cambio en vivo.

**¿Y si mi API necesita API key?**

Guárdala en `.env.local` y no la subas. Provee `.env.example`.

**¿Qué priorizo si se acaba el tiempo?**

Integración real + transformaciones + gráficos + filtros + evidencia (trazas y webhook).

---

> Reemplaza antes de publicar en Notion:
> 
> 
> `YOUR_TOKEN_HERE` → **token único para la persona**
> 
> `YOUR_WEBHOOK_URL_HERE` → **URL de tu webhook de verificación**
>