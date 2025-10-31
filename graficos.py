import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# === 1. Cargar datos ===
archivo = "encuesta.xlsx"
df = pd.read_excel(archivo)

# === 2. Identificar columnas pre y post ===
pre_cols = [col for col in df.columns if '(Pre)' in col]
post_cols = [col for col in df.columns if '(Post)' in col]

# === 3. Asegurar que los indicadores están alineados correctamente ===
pre_cols.sort()
post_cols.sort()

# === 4. Crear carpeta para guardar los gráficos ===
output_dir = 'graficos'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# === 5. Crear gráficos comparativos y guardarlos ===
for i in range(len(pre_cols)):
    indicador = pre_cols[i].replace('(Pre)', '').strip()
    pre_data = df[pre_cols[i]]
    post_data = df[post_cols[i]]
    
    # Crear un DataFrame para graficar fácilmente
    datos_plot = pd.DataFrame({
        'Pretest': pre_data,
        'Postest': post_data
    })
    
    # ---- BOX PLOT ----
    plt.figure(figsize=(6,5))
    sns.boxplot(data=datos_plot, palette="pastel")
    plt.title(f'{indicador} - Distribución de respuestas')
    plt.ylabel('Escala Likert (1-5)')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    # Guardar el gráfico
    plt.savefig(f'{output_dir}/{indicador}_boxplot.png', bbox_inches='tight')
    plt.close()  # Cerrar la figura para liberar memoria

    # ---- GRAFICO DE BARRAS DE MEDIAS ----
    medias = [pre_data.mean(), post_data.mean()]
    plt.figure(figsize=(5,4))
    sns.barplot(x=['Pretest', 'Postest'], y=medias, palette="Set2")
    plt.title(f'{indicador} - Comparación de medias')
    plt.ylabel('Media (Escala Likert)')
    plt.ylim(1,5)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    # Guardar el gráfico
    plt.savefig(f'{output_dir}/{indicador}_comparacion_barras.png', bbox_inches='tight')
    plt.close()  # Cerrar la figura para liberar memoria

# === 6. (Opcional) Gráfico general de medias de todos los indicadores ===
medias_pre = df[pre_cols].mean().values
medias_post = df[post_cols].mean().values
indicadores = [col.replace('(Pre)', '').strip() for col in pre_cols]

plt.figure(figsize=(10,6))
plt.plot(indicadores, medias_pre, marker='o', label='Pretest')
plt.plot(indicadores, medias_post, marker='o', label='Postest')
plt.title('Comparación de medias - Todos los indicadores')
plt.xlabel('Indicadores')
plt.ylabel('Media (Escala Likert)')
plt.ylim(1,5)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
# Guardar el gráfico
plt.savefig(f'{output_dir}/comparacion_medias_todos.png', bbox_inches='tight')
plt.close()  # Cerrar la figura para liberar memoria

print("Gráficos guardados en la carpeta 'graficos'.")
