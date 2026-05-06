import pandas as pd


bd = pd.read_csv('datos_rendimiento_universidad.csv')

minimo = 6.0

def materiasMasReprobadas(bd, minimo):
    reprobados = bd[bd['calificacion'] < minimo]
    total_materia = bd['materia'].value_counts()
    reprobadas_materia = reprobados['materia'].value_counts()
    return (reprobadas_materia / total_materia * 100).fillna(0).sort_values(ascending=False)


def carrerasMayorPromedio(bd):
    return bd.groupby('carrera')['calificacion'].mean().sort_values(ascending=False)

# semestres con mejores calificaciones
def tendenciasPorSemestre(bd):
    return bd.groupby('semestre')['calificacion'].mean().sort_values(ascending=False)

# materias con 
def riesgosAcademicos(bd):
    materias_bajas = bd[bd['calificacion'] <=8]
    estudiantes_riesgo = materias_bajas.groupby('id_estudiante').filter(lambda x: len(x) >= 2)
    return estudiantes_riesgo['id_estudiante'].unique()

# --- Ejemplos de uso ---
print("MATERIAS MÁS REPROBADAS: \n" , materiasMasReprobadas(bd, minimo).to_string())
print("CARRERAS MAYOR PROMEDIO: \n", carrerasMayorPromedio(bd).to_string())
print("TENDENCIAS POR SEMESTRE: \n", tendenciasPorSemestre(bd).values)
riesgos = riesgosAcademicos(bd)

if len(riesgos) > 0:

    print("RIESGOS ACADÉMICOS: \n")
    print(riesgos)
else:
    print("No se encontraron estudiantes en riesgo de reprobación.")