"""
Sistema de Gestión de Calificaciones Escolares - Consola de Operaciones y CLI
Módulo profesional para administración manual de datos en la BD.
Compatible con Flask 3.0 y SQLAlchemy 2.0.
"""

import argparse
import sys
import random
from sqlalchemy import select, func
# Se asume que tu archivo principal se llama app.py
from app import app, db, Grado, Alumno, Calificacion

# ==================== OPERACIONES CRUD / SERVICIOS ====================

def cargar_demo_completo():
    """Genera datos de prueba realistas para TODOS los grados registrados en la BD."""
    with app.app_context():
        # Obtener todos los grados usando sintaxis SQLAlchemy 2.0
        stmt_grados = select(Grado)
        grados = db.session.execute(stmt_grados).scalars().all()

        if not grados:
            print("⚠️ No se encontraron grados registrados en la base de datos.")
            print("Por favor, inicia tu servidor app.py primero para inicializar el catálogo de grados.")
            return

        materias_por_nivel = {
            "Primaria": ["Matemáticas", "Español", "Ciencias Naturales", "Historia", "Geografía"],
            "Secundaria": ["Álgebra", "Física", "Química", "Historia Universal", "Biología"],
            "Bachillerato": ["Cálculo Infinitesimal", "Física Cuántica", "Química Orgánica", "Literatura", "Filosofía"]
        }

        # Nombres temáticos interactivos para poblar los salones
        banco_nombres = [
            "Goku Son", "Vegeta Prince", "Bulma Briefs", "Peter Parker", "Bruce Wayne",
            "Tony Stark", "Hermione Granger", "Harry Potter", "Ron Weasley", "Clark Kent",
            "Diana Prince", "Barry Allen", "Selina Kyle", "Arthur Curry", "Hal Jordan",
            "Wanda Maximoff", "Natasha Romanoff", "Steve Rogers", "Thor Odinson", "Loki Laufeyson"
        ]

        print("\n🚀 Iniciando siembra masiva de datos académicos...")
        print("=" * 60)

        total_alumnos_creados = 0
        total_notas_creadas = 0

        for grado in grados:
            # Validar si este grado ya tiene alumnos inscritos
            stmt_count = select(func.count(Alumno.id)).where(Alumno.grado_id == grado.id)
            tiene_alumnos = db.session.execute(stmt_count).scalar() or 0

            if tiene_alumnos > 0:
                print(f"⚠️ El grado [{grado.id}] {grado.nivel} {grado.anio}° '{grado.grupo}' ya cuenta con alumnos. Saltando...")
                continue

            # Tomar un set aleatorio de nombres para este salón
            random.shuffle(banco_nombres)
            alumnos_salon = banco_nombres[:random.randint(4, 6)]  # Entre 4 y 6 alumnos por grupo
            materias = materias_por_nivel.get(grado.nivel, ["Materias Generales"])

            print(f"📦 Poblando: {grado.nivel} {grado.anio}° '{grado.grupo}'")

            for i, nombre in enumerate(alumnos_salon):
                # Crear clave única de matrícula según su nivel y ID
                prefijo = grado.nivel[:3].upper()
                matricula = f"{prefijo}-{grado.anio}{grado.grupo}-{grado.id:02d}{i+1}"

                nuevo_alumno = Alumno(nombre=nombre, matricula=matricula, grado_id=grado.id)
                db.session.add(nuevo_alumno)
                db.session.flush()  # Obtener ID del alumno inmediatamente
                total_alumnos_creados += 1

                for materia in materias:
                    # Distribución aleatoria balanceada para generar alertas rojas, amarillas y verdes
                    nota = round(random.choice([
                        random.uniform(3.5, 5.0),  # Críticos
                        random.uniform(6.0, 8.0),  # Regulares
                        random.uniform(8.5, 10.0)  # Excelentes
                    ]), 2)

                    nueva_cal = Calificacion(alumno_id=nuevo_alumno.id, materia=materia, nota=nota)
                    db.session.add(nueva_cal)
                    total_notas_creadas += 1

        db.session.commit()
        print("=" * 60)
        print(f"🎉 ¡Inyección Masiva Finalizada!")
        print(f"🔹 Total de Alumnos Nuevos: {total_alumnos_creados}")
        print(f"🔹 Total de Calificaciones Asignadas: {total_notas_creadas}")


def agregar_grado_con_alumnos():
    """Crea un grado estático específico de prueba (Bachillerato)."""
    with app.app_context():
        stmt = select(Grado).filter_by(nivel="Bachillerato", anio=1, grupo="A")
        existente = db.session.execute(stmt).scalars().first()
        if existente:
            print("⚠️ El grado Bachillerato 1° A ya se encuentra registrado.")
            return

        bachillerato_1a = Grado(nivel="Bachillerato", anio=1, grupo="A")
        db.session.add(bachillerato_1a)
        db.session.commit()

        alumnos = [
            {
                "nombre": "María García López", "matricula": "BACH-001",
                "calificaciones": {"Cálculo": 9.2, "Física": 8.8, "Química": 9.5, "Literatura": 9.0, "Historia": 8.5}
            },
            {
                "nombre": "Juan Pérez Martínez", "matricula": "BACH-002",
                "calificaciones": {"Cálculo": 4.5, "Física": 5.2, "Química": 4.8, "Literatura": 5.0, "Historia": 4.3}
            },
            {
                "nombre": "Laura Rodríguez García", "matricula": "BACH-003",
                "calificaciones": {"Cálculo": 10.0, "Física": 9.8, "Química": 9.9, "Literatura": 10.0, "Historia": 9.5}
            }
        ]

        for datos_alumno in alumnos:
            alumno = Alumno(nombre=datos_alumno["nombre"], matricula=datos_alumno["matricula"], grado_id=bachillerato_1a.id)
            db.session.add(alumno)
            db.session.flush()

            for materia, nota in datos_alumno["calificaciones"].items():
                calificacion = Calificacion(alumno_id=alumno.id, materia=materia, nota=nota)
                db.session.add(calificacion)

        db.session.commit()
        print(f"✅ Grado de Bachillerato 1° A creado exitosamente (ID asignado: {bachillerato_1a.id})")


def actualizar_nota_alumno(matricula: str, materia: str, nueva_nota: float):
    """Actualiza la nota de una materia específica usando la matrícula."""
    with app.app_context():
        stmt_alumno = select(Alumno).filter_by(matricula=matricula)
        alumno = db.session.execute(stmt_alumno).scalars().first()
        if not alumno:
            print(f"❌ Alumno con matrícula '{matricula}' no encontrado.")
            return

        stmt_cal = select(Calificacion).where(
            Calificacion.alumno_id == alumno.id,
            Calificacion.materia.ilike(materia)
        )
        calificacion = db.session.execute(stmt_cal).scalars().first()

        if not calificacion:
            print(f"❌ Materia '{materia}' no encontrada para {alumno.nombre}.")
            return

        nota_anterior = calificacion.nota
        calificacion.nota = nueva_nota
        db.session.commit()

        print(f"✅ Calificación actualizada para: {alumno.nombre}")
        print(f"   Materia: {calificacion.materia} | Nota anterior: {nota_anterior} ➡️ Nueva nota: {nueva_nota}")


def listar_alumnos_por_grado(grado_id: int):
    """Despliega los alumnos pertenecientes a un ID de grado."""
    with app.app_context():
        grado = db.session.get(Grado, grado_id)
        if not grado:
            print(f"❌ El Grado con ID {grado_id} no existe en la base de datos.")
            return

        print(f"\n📊 ALUMNOS DE {grado.nivel.upper()} {grado.anio}° GRUPO '{grado.grupo}'")
        print("=" * 65)

        query = (
            select(Alumno.nombre, Alumno.matricula, func.avg(Calificacion.nota).label("promedio"))
            .outerjoin(Calificacion)
            .where(Alumno.grado_id == grado_id)
            .group_by(Alumno.id)
            .order_by(Alumno.nombre)
        )
        resultados = db.session.execute(query).all()

        if not resultados:
            print("   No hay alumnos registrados en este grado.")
            return

        print(f"{'ALUMNO':<30} | {'MATRÍCULA':<15} | {'PROMEDIO':<10}")
        print("-" * 65)
        for fila in resultados:
            promedio = round(fila.promedio, 2) if fila.promedio else 0.0
            print(f"{fila.nombre:<30} | {fila.matricula:<15} | {promedio:<10.2f}")


def eliminar_alumno(matricula: str):
    """Remueve un alumno y limpia en cascada sus calificaciones."""
    with app.app_context():
        stmt = select(Alumno).filter_by(matricula=matricula)
        alumno = db.session.execute(stmt).scalars().first()
        if not alumno:
            print(f"❌ Alumno con matrícula '{matricula}' no encontrado.")
            return

        nombre_completo = alumno.nombre
        db.session.delete(alumno)
        db.session.commit()
        print(f"✅ Alumno '{nombre_completo}' [{matricula}] eliminado correctamente.")


def estadisticas_grado(grado_id: int):
    """Obtiene métricas avanzadas agregadas del grupo escolar."""
    with app.app_context():
        grado = db.session.get(Grado, grado_id)
        if not grado:
            print(f"❌ El Grado con ID {grado_id} no existe.")
            return

        stmt_count = select(func.count(Alumno.id)).where(Alumno.grado_id == grado_id)
        total = db.session.execute(stmt_count).scalar() or 0

        stmt_avg = select(func.avg(Calificacion.nota)).join(Alumno).where(Alumno.grado_id == grado_id)
        promedio_general = db.session.execute(stmt_avg).scalar() or 0.0

        stmt_alumnos = select(Alumno).where(Alumno.grado_id == grado_id)
        alumnos = db.session.execute(stmt_alumnos).scalars().all()
        verde, amarillo, rojo = 0, 0, 0

        for al in alumnos:
            if not al.calificaciones: continue
            prom = sum(c.nota for c in al.calificaciones) / len(al.calificaciones)
            if prom <= 5.0: rojo += 1
            elif prom <= 8.0: amarillo += 1
            else: verde += 1

        print(f"\n📈 ESTADÍSTICAS DEL GRUPO: {grado.nivel} {grado.anio}° '{grado.grupo}'")
        print("=" * 50)
        print(f" Alumnos inscritos:     {total}")
        print(f" Promedio del grupo:    {promedio_general:.2f}")
        print(f"--------------------------------------------------")
        print(f" 🟢 Excelentes (>8.0):   {verde}")
        print(f" 🟡 Regulares (5-8.0):   {amarillo}")
        print(f" 🔴 Críticos (≤5.0):     {rojo}")
        print("=" * 50)


def agregar_calificacion_alumno(matricula: str, materia: str, nota: float):
    """Inserta una nueva materia con su respectiva nota a un alumno."""
    with app.app_context():
        stmt_al = select(Alumno).filter_by(matricula=matricula)
        alumno = db.session.execute(stmt_al).scalars().first()
        if not alumno:
            print(f"❌ Alumno con matrícula '{matricula}' no encontrado.")
            return

        stmt_cal = select(Calificacion).where(
            Calificacion.alumno_id == alumno.id,
            Calificacion.materia.ilike(materia)
        )
        existente = db.session.execute(stmt_cal).scalars().first()

        if existente:
            print(f"⚠️ El alumno {alumno.nombre} ya tiene una nota asignada en '{existente.materia}'.")
            return

        nueva_cal = Calificacion(alumno_id=alumno.id, materia=materia, nota=nota)
        db.session.add(nueva_cal)
        db.session.commit()
        print(f"✅ Calificación agregada con éxito a {alumno.nombre} en '{materia}': {nota}")


# ==================== INTERFAZ CLI (MAIN) ====================

def main():
    parser = argparse.ArgumentParser(
        description="🛠️ CLI de Control Escolar - Administración del Backend"
    )
    subparsers = parser.add_subparsers(dest="comando", help="Comandos disponibles")

    # Comando: demo-completo
    subparsers.add_parser("demo-completo", help="Pobla automáticamente TODOS los grados registrados con datos realistas")

    # Comando: demo-grado
    subparsers.add_parser("demo-grado", help="Carga masiva de un grado demo estático")

    # Comando: listar
    p_listar = subparsers.add_parser("listar", help="Muestra los alumnos inscritos en un grado")
    p_listar.add_argument("grado_id", type=int, help="ID numérico del grado a consultar")

    # Comando: actualizar-nota
    p_actualizar = subparsers.add_parser("actualizar-nota", help="Modifica la nota de una materia existente")
    p_actualizar.add_argument("matricula", type=str, help="Matrícula única del estudiante")
    p_actualizar.add_argument("materia", type=str, help="Nombre exacto de la materia")
    p_actualizar.add_argument("nota", type=float, help="Nueva nota numérica")

    # Comando: agregar-nota
    p_add_nota = subparsers.add_parser("agregar-nota", help="Inserta una nueva materia y calificación a un estudiante")
    p_add_nota.add_argument("matricula", type=str, help="Matrícula única del estudiante")
    p_add_nota.add_argument("materia", type=str, help="Nombre de la nueva materia")
    p_add_nota.add_argument("nota", type=float, help="Calificación a registrar")

    # Comando: metricas
    p_metricas = subparsers.add_parser("metricas", help="Calcula las estadísticas globales del grado")
    p_metricas.add_argument("grado_id", type=int, help="ID numérico del grado")

    # Comando: eliminar
    p_eliminar = subparsers.add_parser("eliminar", help="Elimina un alumno permanentemente del sistema")
    p_eliminar.add_argument("matricula", type=str, help="Matrícula del alumno a dar de baja")

    args = parser.parse_args()

    if args.comando == "demo-completo":
        cargar_demo_completo()
    elif args.comando == "demo-grado":
        agregar_grado_con_alumnos()
    elif args.comando == "listar":
        listar_alumnos_por_grado(args.grado_id)
    elif args.comando == "actualizar-nota":
        actualizar_nota_alumno(args.matricula, args.materia, args.nota)
    elif args.comando == "agregar-nota":
        agregar_calificacion_alumno(args.matricula, args.materia, args.nota)
    elif args.comando == "metricas":
        estadisticas_grado(args.grado_id)
    elif args.comando == "eliminar":
        confirmacion = input(f"⚠️ ¿Seguro que deseas eliminar la matrícula {args.matricula}? (s/n): ")
        if confirmacion.lower() == 's':
            eliminar_alumno(args.matricula)
        else:
            print("❌ Operación cancelada.")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
