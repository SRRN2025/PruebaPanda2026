import pandas as pd

import random

random.seed(42)

n = 100
nombres_pool = ['Ana', 'Luis', 'María', 'Carlos', 'Sofía', 'Pedro', 'Lucía', 'Jorge',
                'Elena', 'Miguel', 'Andrea', 'Diego', 'Valentina', 'Fernando', 'Camila',
                'Javier', 'Gabriela', 'Alejandro', 'Paula', 'Daniel']
carreras = ['Informática', 'Matemáticas', 'Física', 'Biología', 'Literatura']

df = pd.DataFrame({
    'id': range(1, n+1),
    'nombre': [random.choice(nombres_pool) for _ in range(n)],
    'edad': [random.randint(18, 25) for _ in range(n)],
    'carrera': [random.choice(carreras) for _ in range(n)],
    'semestre': [random.randint(1, 10) for _ in range(n)],
    'promedio': [round(random.uniform(5.0, 10.0), 2) for _ in range(n)],
    'asistencia': [round(random.uniform(0.5, 1.0), 2) for _ in range(n)],
    'creditos_aprobados': [random.randint(10, 180) for _ in range(n)],
    'materias_reprobadas': [random.randint(0, 3) for _ in range(n)],
    'tiene_beca': [random.choice([True, False]) for _ in range(n)],
    'horas_estudio_semana': [random.randint(0, 20) for _ in range(n)],
    'participacion_clase': [random.randint(1, 5) for _ in range(n)]
})

df = pd.DataFrame(df)
print("Dataset completo de estudiantes:")
print(df)

print("=== INFORMACIÓN ESTRUCTURAL ===")
print(f"Dimensiones: {df.shape}")
print(f"Columnas: {list(df.columns)}")
print(f"Tipos de datos:")
print(df.dtypes)

print("=== SELECCIÓN DE COLUMNAS ===")
print("Columna única (promedio):")
print(df['promedio'])

print("\n=== VISTA PREVIA ===")
print("Primeras filas:")
print(df.head(3))

print("\nÚltimas filas:")
print(df.tail(3))

print("\nMuestreo aleatorio:")
print(df.sample(3))

print("\nEstadísticas descriptivas:")
print(df.describe())

print("\n=== FILTRADO DE FILAS ===")
print("Estudiantes con promedio > 8.5:")
print(df[df['promedio'] > 8.5])

print("\nEstudiantes de Informática:")
print(df[df['carrera'] == 'Informática'])

print("\nEstudiantes mayores de 21 años:")
print(df[df['edad'] > 21])

print("\nMúltiples condiciones (promedio > 8.5 Y edad > 21):")
condicion = (df['promedio'] > 8.5) & (df['edad'] > 21)
print(df[condicion])

print("\n=== INDEXACIÓN POR ETIQUETA (.loc) ===")
print("Estudiantes con IDs 1-3:")
print(df.loc[df['id'] <= 3])

print("\nColumnas específicas para primeros 5 estudiantes:")
print(df.loc[:5, ['nombre', 'promedio', 'carrera']])

print("\nEstudiantes con promedio alto:")
print(df.loc[df['promedio'] > 9.0, ['nombre', 'promedio', 'horas_estudio_semana']])

print("=== INDEXACIÓN POSICIONAL (.iloc) ===")
print("Primera fila (índice 0):")
print(df.iloc[0])

print("\nPrimera y tercera fila:")
print(df.iloc[[0, 2]])

print("\nFilas 0-2, columnas 1-3:")
print(df.iloc[0:3, 1:4])

print("\nElemento específico [fila 0, columna 1]:")
print(df.iloc[0, 1])

print("=== ESTADÍSTICAS DESCRIPTIVAS ===")
print("Estadísticas para columnas numéricas:")
print(df.describe())

print("\nEstadísticas específicas:")
print(f"Promedio general: {df['promedio'].mean():.2f}")
print(f"Mediana de edad: {df['edad'].median()}")
print(f"Desviación estándar de promedios: {df['promedio'].std():.2f}")
print(f"Rango de promedios: {df['promedio'].max() - df['promedio'].min():.2f}")

print("\nCuantiles de promedio:")
print(df['promedio'].quantile([0.25, 0.5, 0.75]))


print("=== TRANSFORMACIÓN DE DATOS ===")
print("Crear columna de rendimiento numérico:")
df['rendimiento_numerico'] = df['promedio'] * df['asistencia']
print(df[['nombre', 'promedio', 'asistencia', 'rendimiento_numerico']])

print("\nCrear columna de categoría de edad:")
df['categoria_edad'] = np.where(df['edad'] >= 22, 'Mayor', 'Joven')
print(df[['nombre', 'edad', 'categoria_edad']])

print("\nTop 3 estudiantes por promedio:")
top_estudiantes = df.nlargest(3, 'promedio')[['nombre', 'promedio', 'carrera']]
print(top_estudiantes)

print("\nConteo por categoria:")
print(df['categoria'].value_counts())

print("=== AGRUPACIÓN Y AGREGACIÓN ===")
print("Estadísticas por carrera:")
agrupado_carrera = df.groupby('carrera')
print(agrupado_carrera['promedio'].mean())

print("\nConteo por carrera:")
print(df['carrera'].value_counts())

print("\nEstadísticas completas por carrera:")
stats_carrera = df.groupby('carrera').agg({
    'promedio': ['mean', 'std', 'min', 'max'],
    'edad': ['mean', 'count'],
    'asistencia': 'mean'
}).round(2)
print(stats_carrera)