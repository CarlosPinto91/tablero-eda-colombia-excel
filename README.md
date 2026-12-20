# Vigilancia de EDA en Colombia con Excel y Copilot

Construye un tablero interactivo de **enfermedad diarreica aguda (EDA)** con un solo mensaje. El ejercicio usa las semanas epidemiológicas 1 a 26 de 2026 y cinco años de referencia.

**[Descargar el Excel de práctica](https://github.com/CarlosPinto91/tablero-eda-colombia-excel-copilot/releases/download/v1.0.0/Practica_EDA.xlsx)** · [Abrir la versión resuelta](https://github.com/CarlosPinto91/tablero-eda-colombia-excel-copilot/releases/download/v1.0.0/EDA_Copilot.xlsx) · [Ver el tutorial de 50 segundos](https://github.com/CarlosPinto91/tablero-eda-colombia-excel-copilot/releases/download/v1.0.0/EDA_Copilot_continuo.mp4)

> [!NOTE]
> Todos los recuentos son simulados. La cartografía representa los 32 departamentos de Colombia y Bogotá D. C. Los resultados se prepararon para practicar con Excel.

![Tablero nacional de EDA en Excel. A la izquierda se ven el canal endémico y la pirámide, en el centro el mapa y a la derecha la cuadrícula semanal.](docs/tablero.jpg)

## Reproduce el ejercicio

1. Abre **Practica_EDA.xlsx** en Excel de escritorio. La hoja **Base** ya contiene las dos tablas. Guarda una copia si quieres repetir el ejercicio.
2. En esa hoja, abre **Copilot** y comprueba que esté activado **Permitir la edición**.
3. Pulsa **+ → Elegir complementos → interactive-canvas**.
4. Copia el mensaje completo de abajo, pégalo en Copilot y pulsa **Enviar** una sola vez.

```text
Con Casos y Mapa, crea un tablero interactivo de EDA 2026 en una pantalla de 900 px de alto fijo, sin desplazamiento. Incluye canal endémico de Bortman con bandas, mapa departamental, pirámide por edad y sexo y cuadrícula semanal de alertas con botones para alternar Departamento y Edad. Filtra por departamento, edad y semana. Muestra casos, límite y semanas consecutivas en alerta. Interpreta la señal según los filtros. Inicia en la semana 26.
```

El ejemplo resuelto se generó con este mensaje. La disposición puede variar en otra ejecución. Si tu cuenta no muestra el complemento, puedes consultar la [captura del tablero](docs/tablero.jpg) o el [video](https://github.com/CarlosPinto91/tablero-eda-colombia-excel-copilot/releases/tag/v1.0.0).

## Comprueba el resultado

Deja la **semana 26** seleccionada. En el mapa, haz clic en **Meta**. En la cuadrícula cambia **Departamento** por **Edad** y elige la última casilla de la fila **0 a 4**. Observa cómo cambian el canal y el texto de interpretación.

| Selección | Casos | Límite superior | Semanas consecutivas por encima |
| --- | ---: | ---: | ---: |
| Nacional, todas las edades | 3.890 | 4.214,5 | 0 |
| Meta, todas las edades | 143 | 108,3 | 3 |
| Meta, 0 a 4 años | 78 | 34,8 | 4 |

En el último filtro, la pirámide muestra **42 niños y 36 niñas** en el grupo seleccionado. Los cuatro puntos sobre el límite corresponden a las semanas 23 a 26. El botón **Restablecer** recupera los filtros nacionales.

## Archivos del proyecto

| Archivo | Para qué sirve |
| --- | --- |
| [Excel de práctica](excel/Practica_EDA.xlsx) | Empezar desde las hojas Inicio y Base, con el mensaje y ambas tablas integradas. |
| [Excel resuelto](excel/EDA_Copilot.xlsx) | Explorar el tablero de la hoja EDA 2026 y comparar el resultado. |
| [Casos semanales](datos/casos.csv) | Reutilizar los 14.586 registros por semana, territorio y grupo de edad. |
| [Contornos del mapa](datos/mapa/contornos.csv) | Consultar los 33 trazados SVG y sus códigos DANE. |
| [Cartografía de origen](datos/mapa/col_departamentos_inset_nacional.topojson) | Consultar las geometrías de las que se obtuvieron los trazados. |
| [Diccionario y método de cálculo](datos/README.md) | Entender las columnas, la unión territorial y el canal endémico. |
| [Comprobación de los datos](scripts/verificar.py) | Contrastar ambos libros con los CSV y reproducir las cifras de control. |

La [versión 1.0](https://github.com/CarlosPinto91/tablero-eda-colombia-excel-copilot/releases/tag/v1.0.0) reúne los libros y el video. Para comprobar los archivos localmente, ejecuta `python scripts/verificar.py` desde la carpeta del proyecto con Python 3.10 o posterior. Solo utiliza la biblioteca estándar.

## Cartografía y créditos

Marco Geoestadístico Nacional 2025 del [DANE](https://www.dane.gov.co/). Geometrías simplificadas por [ytolosa/mapas-colombia](https://github.com/ytolosa/mapas-colombia) bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Para este ejercicio se adaptaron a trazados SVG. [Fuente, transformaciones y usos del mapa](datos/README.md#cartografía).
