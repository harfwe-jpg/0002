import React, { useState, useEffect } from "react";
import "./SchoolDashboard.css"; // Asegúrate de que el nombre coincida en mayúsculas/minúsculas

const SchoolDashboard = () => {
  const [grados, setGrados] = useState([]);
  const [gradoSeleccionado, setGradoSeleccionado] = useState(null);
  const [boleta, setBoleta] = useState(null);
  const [loading, setLoading] = useState(false);
  const [filtroNombre, setFiltroNombre] = useState("");
  const [alumnoDetalle, setAlumnoDetalle] = useState(null);
  const [exportando, setExportando] = useState(false);

  const API_BASE = "http://localhost:5000/api";

  // Cargar grados disponibles
  useEffect(() => {
    const cargarGrados = async () => {
      try {
        const res = await fetch(`${API_BASE}/grados`);
        const data = await res.json();
        setGrados(data.grados);
      } catch (error) {
        console.error("Error cargando grados:", error);
      }
    };
    cargarGrados();
  }, []);

  // Cargar boleta cuando se selecciona un grado
  useEffect(() => {
    if (!gradoSeleccionado) return;

    const cargarBoleta = async () => {
      setLoading(true);
      try {
        const res = await fetch(`${API_BASE}/boleta/${gradoSeleccionado}`);
        const data = await res.json();
        setBoleta(data);
        setAlumnoDetalle(null);
        setFiltroNombre("");
      } catch (error) {
        console.error("Error cargando boleta:", error);
      } finally {
        setLoading(false);
      }
    };
    cargarBoleta();
  }, [gradoSeleccionado]);

  // Obtener detalle de alumno
  const verDetalleAlumno = async (alumnoId) => {
    try {
      const res = await fetch(`${API_BASE}/alumno/${alumnoId}`);
      const data = await res.json();
      setAlumnoDetalle(data);
    } catch (error) {
      console.error("Error cargando alumno:", error);
    }
  };

  // Exportar a PDF
  const exportarPDF = async () => {
    if (!gradoSeleccionado) return;
    setExportando(true);
    try {
      const res = await fetch(`${API_BASE}/exportar/pdf/${gradoSeleccionado}`);
      const blob = await res.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `boleta_${boleta?.grado.nivel}_${boleta?.grado.anio}_${boleta?.grado.grupo}.pdf`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (error) {
      console.error("Error exportando PDF:", error);
    } finally {
      setExportando(false);
    }
  };

  // Exportar a Excel
  const exportarExcel = async () => {
    if (!gradoSeleccionado) return;
    setExportando(true);
    try {
      const res = await fetch(
        `${API_BASE}/exportar/excel/${gradoSeleccionado}`,
      );
      const blob = await res.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `boleta_${boleta?.grado.nivel}_${boleta?.grado.anio}_${boleta?.grado.grupo}.xlsx`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (error) {
      console.error("Error exportando Excel:", error);
    } finally {
      setExportando(false);
    }
  };

  // Filtrar alumnos
  const alumnosFiltrados =
    boleta?.alumnos.filter((a) =>
      a.alumno.toLowerCase().includes(filtroNombre.toLowerCase()),
    ) || [];

  return (
    <div className="dashboard">
      {/* Header */}
      <header className="header">
        <div className="header-content">
          <h1>📊 Sistema de Calificaciones</h1>
          <p>Gestión académica profesional con reportes automáticos</p>
        </div>
      </header>

      <div className="container">
        {/* Selector de Grado */}
        <section className="selector-grado">
          <h2>Selecciona un Grado</h2>
          <div className="grados-grid">
            {grados.map((grado) => (
              <button
                key={grado.id}
                className={`grado-card ${
                  gradoSeleccionado === grado.id ? "activo" : ""
                }`}
                onClick={() => setGradoSeleccionado(grado.id)}
              >
                <div className="grado-nivel">{grado.nivel}</div>
                <div className="grado-anio">{grado.anio}°</div>
                <div className="grado-grupo">Grupo {grado.grupo}</div>
              </button>
            ))}
          </div>
        </section>

        {/* Contenido principal */}
        {gradoSeleccionado && (
          <section className="contenido-principal">
            <div className="grado-info">
              {boleta && (
                <>
                  <div className="info-texto">
                    <h2>
                      {boleta.grado.nivel} {boleta.grado.anio}° - Grupo{" "}
                      {boleta.grado.grupo}
                    </h2>
                    <p className="total-alumnos">
                      Total de alumnos: {boleta.total_alumnos}
                    </p>
                  </div>

                  <div className="controles">
                    <input
                      type="text"
                      placeholder="🔍 Buscar alumno..."
                      value={filtroNombre}
                      onChange={(e) => setFiltroNombre(e.target.value)}
                      className="input-busqueda"
                    />

                    <button
                      className="btn-exportar"
                      onClick={exportarPDF}
                      disabled={exportando}
                    >
                      📄 PDF
                    </button>

                    <button
                      className="btn-exportar"
                      onClick={exportarExcel}
                      disabled={exportando}
                    >
                      📊 Excel
                    </button>
                  </div>
                </>
              )}
            </div>

            {/* Estado de carga de la Tabla */}
            {loading ? (
              <div className="loading">
                <div className="spinner"></div>
                <p>Cargando boleta...</p>
              </div>
            ) : boleta ? (
              <div className="tabla-container">
                <table className="tabla-calificaciones">
                  <thead>
                    <tr>
                      <th>Alumno</th>
                      <th>Matrícula</th>
                      <th>Promedio</th>
                      <th>Estado</th>
                      <th>Acción</th>
                    </tr>
                  </thead>
                  <tbody>
                    {alumnosFiltrados.length > 0 ? (
                      alumnosFiltrados.map((alumno, idx) => (
                        <tr key={idx}>
                          <td className="nombre">{alumno.alumno}</td>
                          <td className="matricula">{alumno.matricula}</td>
                          <td className="promedio">
                            <strong>{alumno.promedio}</strong>
                          </td>
                          <td className="estado">
                            <span
                              className="badge-estado"
                              style={{
                                backgroundColor: `#${alumno.alerta.color}`,
                              }} // Agregado el '#' dinámico
                            >
                              {alumno.alerta.texto}
                            </span>
                          </td>
                          <td className="accion">
                            <button
                              className="btn-detalle"
                              onClick={() => verDetalleAlumno(alumno.id)}
                            >
                              Ver 👁️
                            </button>
                          </td>
                        </tr>
                      ))
                    ) : (
                      <tr>
                        <td
                          colSpan="5"
                          style={{ textAlign: "center", padding: "2rem" }}
                        >
                          No se encontraron alumnos con ese nombre
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>
              </div>
            ) : null}

            {/* Estadísticas */}
            {boleta && (
              <div className="estadisticas">
                <div className="stat-box verde">
                  <div className="stat-numero">
                    {
                      boleta.alumnos.filter((a) => a.alerta.estado === "VERDE")
                        .length
                    }
                  </div>
                  <div className="stat-label">Excelentes</div>
                </div>

                <div className="stat-box amarillo">
                  <div className="stat-numero">
                    {
                      boleta.alumnos.filter(
                        (a) => a.alerta.estado === "AMARILLO",
                      ).length
                    }
                  </div>
                  <div className="stat-label">Regular</div>
                </div>

                <div className="stat-box rojo">
                  <div className="stat-numero">
                    {
                      boleta.alumnos.filter((a) => a.alerta.estado === "ROJO")
                        .length
                    }
                  </div>
                  <div className="stat-label">Críticos</div>
                </div>
              </div>
            )}
          </section>
        )}
      </div>

      {/* RENDERIZADO DEL MODAL (Integrado en el árbol principal para respetar el overlay del CSS) */}
      {alumnoDetalle && (
        <div className="modal-overlay" onClick={() => setAlumnoDetalle(null)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <button
              className="btn-cerrar"
              onClick={() => setAlumnoDetalle(null)}
            >
              ✕
            </button>

            <div className="detalle-header">
              <h2>{alumnoDetalle.nombre}</h2>
              <p className="matricula">{alumnoDetalle.matricula}</p>
              <p className="grado">
                {alumnoDetalle.grado.nivel} {alumnoDetalle.grado.anio}° - Grupo{" "}
                {alumnoDetalle.grado.grupo}
              </p>
            </div>

            <div className="resumen-alumno">
              <div className="promedio-box">
                <div
                  className="promedio-valor"
                  style={{ color: `#${alumnoDetalle.alerta.color}` }} // Agregado el '#' dinámico
                >
                  {alumnoDetalle.promedio}
                </div>
                <div className="promedio-label">Promedio General</div>
              </div>

              <div className="estado-box">
                <div
                  className="estado-badge"
                  style={{ backgroundColor: `#${alumnoDetalle.alerta.color}` }} // Agregado el '#' dinámico
                >
                  {alumnoDetalle.alerta.texto}
                </div>
                <div className="estado-mensaje">
                  {alumnoDetalle.alerta.mensaje}
                </div>
              </div>
            </div>

            <div className="calificaciones-detalle">
              <h3>Calificaciones por Materia</h3>
              <table className="tabla-materias">
                <thead>
                  <tr>
                    <th>Materia</th>
                    <th>Nota</th>
                    <th>Estado</th>
                  </tr>
                </thead>
                <tbody>
                  {alumnoDetalle.calificaciones.map((cal, idx) => {
                    const notaAlerta =
                      cal.nota <= 5.0
                        ? "#EF4444"
                        : cal.nota <= 8.0
                          ? "#F59E0B"
                          : "#10B981";
                    return (
                      <tr key={idx}>
                        <td>{cal.materia}</td>
                        <td style={{ color: notaAlerta, fontWeight: "bold" }}>
                          {cal.nota}
                        </td>
                        <td>
                          <span
                            className="badge"
                            style={{ backgroundColor: notaAlerta }}
                          >
                            {cal.nota <= 5.0
                              ? "Crítico"
                              : cal.nota <= 8.0
                                ? "Regular"
                                : "Excelente"}
                          </span>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>

            <button
              className="btn-cerrar-detalle"
              onClick={() => setAlumnoDetalle(null)}
            >
              Volver
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

export default SchoolDashboard;
