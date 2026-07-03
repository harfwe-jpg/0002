# ⚡ Quick Start - Sistema de Calificaciones

## 🎯 En 5 minutos: Proyecto funcionando

### **Paso 1: Preparar Ambiente Python** (1 min)

```bash
# Crear carpeta
mkdir calificaciones
cd calificaciones

# Crear ambiente virtual
python -m venv venv

# Activar (elige tu SO)
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### **Paso 2: Ejecutar Backend** (1 min)

```bash
python app.py
```

**Verás:**
```
✅ Base de datos inicializada con datos de prueba
🚀 Servidor Flask ejecutándose en http://localhost:5000
📡 Frontend React debería estar en http://localhost:3000
```

✅ Deja corriendo esta terminal

### **Paso 3: Ejecutar Frontend** (3 min)

**Abre OTRA terminal nueva:**

```bash
# Crear proyecto React
npx create-react-app frontend
cd frontend
```

**Edita `src/App.js`:**
```jsx
import React from 'react';
import SchoolDashboard from './components/SchoolDashboard';
import './App.css';

function App() {
  return <div className="App"><SchoolDashboard /></div>;
}

export default App;
```

**Edita `src/App.css`:**
```css
* { margin: 0; padding: 0; }
#root { width: 100%; }
```

**Crea carpeta y archivos:**
```bash
mkdir src/components
# Copiar SchoolDashboard.jsx y SchoolDashboard.css aquí
```

**Ejecuta:**
```bash
npm start
```

🎉 **Frontend abre en `http://localhost:3000`**

---

## 🎮 Lo que ves en pantalla

### 1. **Selector de Grados** (arriba)
Botones para elegir: "Primaria 6° A", "Secundaria 1° A", etc.

### 2. **Tabla de Alumnos**
| Alumno | Matrícula | Promedio | Estado | Acción |
|--------|-----------|----------|--------|--------|
| Gohan Son | SEC-001 | 9.75 | 🟢 VERDE | Ver |
| Trunks Briefs | SEC-002 | 7.5 | 🟡 AMARILLO | Ver |
| Goten Son | SEC-003 | 4.5 | 🔴 ROJO | Ver |

### 3. **Controles**
- 🔍 Buscar por nombre
- 📄 Descargar PDF
- 📊 Descargar Excel

### 4. **Estadísticas** (abajo)
```
🟢 Excelentes: 3
🟡 Regular: 1
🔴 Críticos: 1
```

### 5. **Modal de Detalles** (al hacer click "Ver")
Muestra:
- Promedio general (grande)
- Estado con mensaje
- Tabla de todas las materias con notas individuales

---

## 📡 Verificar que funciona

### Test 1: API Health
```bash
curl http://localhost:5000/api/health
# Respuesta: {"status":"ok","mensaje":"Backend funcionando ✅"}
```

### Test 2: Obtener Grados
```bash
curl http://localhost:5000/api/grados
```

### Test 3: Obtener Boleta
```bash
curl http://localhost:5000/api/boleta/3
```

### Test 4: Descargar PDF
```bash
curl http://localhost:5000/api/exportar/pdf/3 --output boleta.pdf
```

---

## 🎨 Arquitectura (Lo que tu profesor quiere ver)

```
FRONTEND (React)
    ↓ HTTP/JSON
    ↓
BACKEND (Flask)
    ↓ SQLAlchemy ORM
    ↓
DATABASE (SQLite)
    ├── Grados (Primaria 1-6, Secundaria 1-3, Bachillerato 1-3)
    ├── Alumnos (FK a Grados)
    └── Calificaciones (FK a Alumnos)

SERVICIOS:
    ├── ReporteService.obtener_color_alerta()  ← Semáforo automático
    └── ReporteService.generar_boleta_por_grado()  ← Cálculos de promedio

EXPORTADORES:
    ├── PDF (ReportLab)
    └── Excel (OpenPyXL)
```

---

## 🚨 Si algo no funciona

### "Connection refused" en 5000
```bash
# El puerto está ocupado, cambia en app.py:
app.run(debug=True, port=5001)
```

### "ModuleNotFoundError"
```bash
pip install --upgrade -r requirements.txt
```

### React no ve el backend
Verifica que:
1. Flask esté corriendo en `localhost:5000`
2. No haya bloqueadores CORS (ya incluido en app.py)
3. Abre `http://localhost:3000` (no `localhost:3001`)

### Base de datos corrupta
```bash
rm calificaciones.db
python app.py  # Se regenera automáticamente
```

---

## 📝 Datos Precargados

**Grados creados:**
- ✅ Primaria 6° A
- ✅ Primaria 6° B
- ✅ Secundaria 1° A (con alumnos de ejemplo)
- ✅ Secundaria 1° B
- ✅ Secundaria 2° A
- ✅ Bachillerato 1° A

**Alumnos en Secundaria 1° A:**
- Gohan Son (SEC-001) → Promedio 9.75 (VERDE)
- Trunks Briefs (SEC-002) → Promedio 7.5 (AMARILLO)
- Goten Son (SEC-003) → Promedio 4.5 (ROJO)
- Vegeta Jr (SEC-004) → Promedio 9.0 (VERDE)
- Videl Satan (SEC-005) → Promedio 9.65 (VERDE)

**Materias:**
- Matemáticas
- Historia
- Español
- Ciencias

---

## 🔧 Personalizar Datos

Ver archivo `ejemplos_datos.py` para:
- ✅ Agregar grados completos
- ✅ Actualizar notas
- ✅ Listar alumnos
- ✅ Ver estadísticas
- ✅ Eliminar alumnos

Uso:
```bash
python
from ejemplos_datos import *
agregar_grado_con_alumnos()
listar_alumnos_por_grado(3)
estadisticas_grado(3)
```

---

## 🎓 Qué Mencionar en la Presentación

**"Profesor, implementé:"**

1. ✅ **Base de datos relacional** con integridad referencial
2. ✅ **ORM moderno** (SQLAlchemy 2.0 con Mapped types)
3. ✅ **Funciones agregadas** de BD para optimizar (func.avg)
4. ✅ **API REST** con 7 endpoints documentados
5. ✅ **Lógica de semáforo** automática basada en rangos
6. ✅ **Exportación** a PDF y Excel con formato profesional
7. ✅ **Frontend reactivo** con búsqueda, filtros y modales
8. ✅ **Diseño responsivo** que funciona en móvil
9. ✅ **Arquitectura limpia** (modelos, servicios, rutas)
10. ✅ **Datos de prueba** predefinidos para demostración

---

## 📊 Estructura de Carpetas Final

```
calificaciones/
├── app.py                 ← Backend Flask (MAIN)
├── requirements.txt       ← Dependencias Python
├── ejemplos_datos.py      ← Herramientas para datos
├── calificaciones.db      ← Base de datos (auto-generada)
├── SETUP.md              ← Guía completa
├── QUICKSTART.md         ← Este archivo
│
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── SchoolDashboard.jsx
    │   │   └── SchoolDashboard.css
    │   ├── App.js
    │   ├── App.css
    │   └── index.js
    ├── package.json
    └── public/
```

---

## 🚀 Comandos Útiles

```bash
# Backend
python app.py                    # Ejecutar servidor
python -c "from app import *; app.app_context().push()" # CLI

# Frontend
npm start                        # Ejecutar dev server
npm run build                    # Compilar para producción
npm test                         # Tests

# Datos
python ejemplos_datos.py        # Ver ejemplos de uso
```

---

## ✨ Features Bonus

Si tienes tiempo después:

- [ ] Agregar tabla de "Asistencia" 
- [ ] Gráficos de evolución con Chart.js
- [ ] Email a padres con resumen
- [ ] Login de profesor
- [ ] Edición inline de notas
- [ ] Búsqueda avanzada y filtros
- [ ] Temas oscuro/claro
- [ ] Ordenamiento de columnas

---

**¡A presentar y romper ese examen! 🚀📊✅**

Tiempo total: **~5-10 minutos de setup**
Impresión en profesor: **∞** 💯
