# Descriptive Statistics Graph

Este script de Python genera gráficos comparativos entre datos de pretest y postest utilizando **matplotlib** y **seaborn**. Los gráficos incluyen boxplots y gráficos de barras de medias para visualizar las distribuciones y comparaciones entre los dos conjuntos de datos. Además, el script puede generar un gráfico general comparando las medias de todos los indicadores.

## Requisitos

Para ejecutar este script, necesitas tener instalados los siguientes paquetes:

- `pandas`
- `matplotlib`
- `seaborn`
- `openpyxl` (para leer archivos `.xlsx`)

Puedes instalarlos con `pip`:

```bash
pip install pandas matplotlib seaborn openpyxl
---
1. Cargar los datos

El script carga un archivo de Excel llamado encuesta.xlsx. Este archivo debe contener columnas con nombres que incluyan (Pre) y (Post) para indicar las mediciones previas y posteriores a una intervención o prueba.

2. Crear gráficos

El script genera dos tipos de gráficos para cada indicador:

Boxplot: Muestra la distribución de las respuestas (escala Likert de 1 a 5) tanto para el pretest como para el postest.

Gráfico de barras de medias: Compara las medias del pretest y postest para cada indicador.

3. Guardar los gráficos

Los gráficos generados se guardarán en una carpeta llamada graficos. Si la carpeta no existe, el script la creará automáticamente.

4. Gráfico general de medias

También se generará un gráfico que muestra la comparación de las medias de todos los indicadores entre el pretest y postest.

Estructura del Código

Cargar los datos: Se carga el archivo Excel que contiene los datos de las encuestas.

Identificación de las columnas: Se identifican las columnas correspondientes a los pretests y postests.

Generación de los gráficos: Se crean y guardan los gráficos de distribución (boxplots) y de comparación de medias (gráficos de barras).

Gráfico general: Opcionalmente, se genera un gráfico que compara las medias de todos los indicadores en un solo gráfico.

Ejemplo de uso

Coloca tu archivo encuesta.xlsx en el mismo directorio que el script y ejecuta el script en tu terminal o editor Python preferido.

python script.py


Los gráficos se guardarán en la carpeta graficos.

Personalización

Puedes modificar el nombre del archivo de datos y otros parámetros dentro del script para adaptarlo a tus necesidades específicas.

Contribuciones

Si encuentras algún problema o tienes alguna sugerencia para mejorar el script, no dudes en abrir un issue o hacer un pull request.

Licencia

Este proyecto está licenciado bajo la Licencia MIT. Ver el archivo LICENSE
 para más detalles.
```
