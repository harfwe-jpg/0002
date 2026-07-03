# 🎓 Sistema de Gestión de Calificaciones Escolares

## 📋 Descripción General

Sistema profesional de calificaciones escolares con:
- ✅ Backend Flask con SQLAlchemy (BD relacional)
- ✅ Frontend React moderno e interactivo
- ✅ Exportación a PDF y Excel
- ✅ Semáforo automático (ROJO/AMARILLO/VERDE)
- ✅ Filtros por grado y búsqueda de alumnos
- ✅ Modal de detalles con calificaciones por materia
- ✅ Estadísticas visuales en tiempo real

---

## 🚀 Instalación Rápida (5 minutos)

### 1️⃣ Requisitos Previos

- Python 3.9+
- Node.js 16+
- npm o yarn

Verifica que los tengas instalados:
```bash
python --version
node --version
npm --version
```

### 2️⃣ Clonar/Descargar el Proyecto

```bash
# Crea una carpeta para el proyecto
mkdir sistema-calificaciones
cd sistema-calificaciones
```

### 3️⃣ Backend Setup (Flask)

```bash
# Crear ambiente virtual
python -m venv venv

# Activar (Linux/Mac)
source venv/bin/activate

# Activar (Windows)
venv\Scripts\activate

# Instalar dependencias
pip install flask flask-cors flask-sqlalchemy reportlab openpyxl

# Ejecutar el servidor
python app.py
```

**Debería ver:**
```
✅ Base de datos inicializada con datos de prueba
🚀 Servidor Flask ejecutándose en http://localhost:5000
📡 Frontend React debería estar en http://localhost:3000
```

### 4️⃣ Frontend Setup (React)

**En otra terminal (mantén el Flask activo):**

```bash
# Crear proyecto React
npx create-react-app frontend
cd frontend

# Reemplazar archivos
# - Copia SchoolDashboard.jsx a: src/components/SchoolDashboard.jsx
# - Copia SchoolDashboard.css a: src/components/SchoolDashboard.css

# Actualizar App.js
```

**Edita `src/App.js`:**
```jsx
import React from 'react';
import SchoolDashboard from './components/SchoolDashboard';
import './App.css';

function App() {
  return (
    <div className="App">
      <SchoolDashboard />
    </div>
  );
}

export default App;
```

**Edita `src/App.css`:**
```css
* {
  margin: 0;
  padding: 0;
}

#root {
  width: 100%;
}
```

Instala dependencia de CORS:
```bash
npm install axios
```

Ejecuta:
```bash
npm start
```

El dashboard debería abrirse en `http://localhost:3000` 🎉

---

## 📁 Estructura de Carpetas

```
sistema-calificaciones/
│
├── app.py                          # Backend Flask (MAIN)
│   ├── Modelos (Grado, Alumno, Calificación)
│   ├── Servicios (ReporteService)
│   └── Rutas API REST
│
├── calificaciones.db              # Base de datos SQLite (auto-generada)
│
└── frontend/                       # Proyecto React
    ├── src/
    │   ├── components/
    │   │   ├── SchoolDashboard.jsx
    │   │   └── SchoolDashboard.css
    │   ├── App.js
    │   ├── App.css
    │   └── index.js
    ├── package.json
    └── ...
```

---

## 🔌 Endpoints de la API

### **GET /api/health**
Verifica que el servidor esté activo
```bash
curl http://localhost:5000/api/health
```

### **GET /api/grados**
Obtiene lista de todos los grados
```bash
curl http://localhost:5000/api/grados
```
**Respuesta:**
```json
{
  "grados": [
    {
      "id": 1,
      "nivel": "Primaria",
      "anio": 6,
      "grupo": "A",
      "label": "Primaria 6° - Grupo A"
    }
  ]
}
```

### **GET /api/boleta/<grado_id>**
Obtiene la boleta de calificaciones de un grado
```bash
curl http://localhost:5000/api/boleta/3
```
**Respuesta:**
```json
{
  "grado": {
    "nivel": "Secundaria",
    "anio": 1,
    "grupo": "A"
  },
  "alumnos": [
    {
      "id": 1,
      "alumno": "Gohan Son",
      "matricula": "SEC-001",
      "promedio": 9.75,
      "alerta": {
        "color": "#10B981",
        "texto": "🟢 EXCELENTE",
        "estado": "VERDE",
        "mensaje": "Desempeño satisfactorio"
      },
      "materias": [
        {"nombre": "Matemáticas", "nota": 10.0}
      ]
    }
  ],
  "total_alumnos": 5
}
```

### **GET /api/alumno/<alumno_id>**
Obtiene detalles de un alumno específico
```bash
curl http://localhost:5000/api/alumno/1
```

### **GET /api/exportar/pdf/<grado_id>**
Descarga la boleta en PDF
```bash
curl http://localhost:5000/api/exportar/pdf/3 --output boleta.pdf
```

### **GET /api/exportar/excel/<grado_id>**
Descarga la boleta en Excel
```bash
curl http://localhost:5000/api/exportar/excel/3 --output boleta.xlsx
```

---

## 📊 Datos de Prueba

El sistema viene precargado con:

**1º Secundaria - Grupo A:**
| Alumno | Matrícula | Promedio | Estado |
|--------|-----------|----------|--------|
| Gohan Son | SEC-001 | 9.75 | 🟢 VERDE |
| Trunks Briefs | SEC-002 | 7.5 | 🟡 AMARILLO |
| Goten Son | SEC-003 | 4.5 | 🔴 ROJO |
| Vegeta Jr | SEC-004 | 9.0 | 🟢 VERDE |
| Videl Satan | SEC-005 | 9.65 | 🟢 VERDE |

**Materias:**
- Matemáticas
- Historia
- Español
- Ciencias

---

## 🎨 Paleta de Colores

```
Primary (Fondo):     #0F172A
Secondary:          #1E293B
Accent (Botones):   #06B6D4
Verde (Excelente):  #10B981
Amarillo (Regular): #F59E0B
Rojo (Crítico):     #EF4444
Texto Primario:     #F8FAFC
```

---

## 🔧 Personalización

### Cambiar Rangos del Semáforo

En `app.py`, edita la función `obtener_color_alerta()`:

```python
@staticmethod
def obtener_color_alerta(promedio: float) -> dict:
    if promedio <= 4.0:  # Cambiar este valor
        return {"color": "#EF4444", "estado": "ROJO", ...}
    elif promedio <= 7.0:  # Cambiar este valor
        return {"color": "#F59E0B", "estado": "AMARILLO", ...}
    else:
        return {"color": "#10B981", "estado": "VERDE", ...}
```

### Agregar Más Materias

En `app.py`, en la función `inicializar_datos()`:

```python
alumnos_data = [
    ("Gohan Son", "SEC-001", [
        ("Matemáticas", 10.0),
        ("Historia", 9.5),
        ("Educación Física", 9.2),  # Agregar materia aquí
    ]),
]
```

### Agregar Grados Nuevos

En `app.py`:

```python
grados_data = [
    ("Primaria", 6, "A"),
    ("Primaria", 6, "B"),
    ("Secundaria", 1, "A"),
    ("Bachillerato", 2, "C"),  # Nuevo grado
]
```

---

## 🐛 Troubleshooting

### Error: "Port 5000 already in use"
```bash
# Cambiar puerto en app.py
app.run(debug=True, port=5001)  # Usar otro puerto
```

### Error: "CORS issues"
Asegúrate de que `flask-cors` esté instalado:
```bash
pip install flask-cors
```

### Error: "Module not found"
Reinstala todas las dependencias:
```bash
pip install --upgrade flask flask-cors flask-sqlalchemy reportlab openpyxl
```

### React no se conecta al backend
Verifica que:
1. Flask esté corriendo en `http://localhost:5000`
2. El proxy en `package.json` esté configurado (si lo necesitas)
3. No haya bloqueadores de CORS

### Base de datos con datos viejos
Elimina `calificaciones.db` y ejecuta `app.py` nuevamente para regenerarla.

---

## 📈 Ampliaciones Futuras

- [ ] Agregar login de profesores y alumnos
- [ ] Historial de cambios y auditoría
- [ ] Gráficos de evolución de notas
- [ ] Notificaciones por email a padres
- [ ] Integración con Google Classroom
- [ ] Aplicación móvil con React Native
- [ ] Dashboard administrativo avanzado
- [ ] Sistema de multas/premios por desempeño
- [ ] Asistencia automática
- [ ] Generación de reportes semanales

---

## 🎓 Presentación al Profesor

**Puntos clave para mencionar:**

1. **Arquitectura Limpia**: Separación clara entre modelos, servicios y rutas
2. **Base de Datos Relacional**: Integridad referencial (Grados → Alumnos → Calificaciones)
3. **Funciones Agregadas**: Uso de `func.avg()` de SQLAlchemy para optimizar BD
4. **Frontend Moderno**: React con hooks, estado, efectos
5. **Exportación Profesional**: PDF y Excel con estilos automáticos
6. **API REST**: Endpoints documentados y escalables
7. **Estética**: Diseño responsivo con paleta educativa

---

## 📞 Soporte

Si encuentras algún problema, verifica:
1. Versiones de Python y Node.js
2. Que ambos servidores (Flask y React) estén corriendo
3. Que la BD se haya creado en la carpeta correcta
4. Los logs en la consola para mensajes de error

---

**¡A romper ese examen! 🚀🎓**
