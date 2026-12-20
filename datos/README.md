# Datos del ejercicio

[Volver a la guía](../README.md) · [Casos](casos.csv) · [Contornos](mapa/contornos.csv) · [TopoJSON](mapa/col_departamentos_inset_nacional.topojson)

Los dos libros contienen las tablas **Casos** y **Mapa** en la hoja **Base**. Los CSV son copias de esas tablas. Para trabajar en Excel basta con abrir el libro de práctica.

## Casos

Cada fila de [casos.csv](casos.csv) reúne los recuentos de **una semana, un territorio y un grupo de edad**. Hay 26 semanas × 33 territorios × 17 grupos de edad, para un total de 14.586 filas. Los conteos de todos los años son simulados, incluida la serie de referencia.

| Columna | Tipo | Contenido |
| --- | --- | --- |
| Semana | Entero | Semana epidemiológica de 1 a 26. |
| Departamento | Texto | Nombre del departamento o de Bogotá D. C. |
| Edad | Texto | Intervalos de cinco años, desde 0 a 4 hasta 75 a 79, más el grupo de 80 y más. |
| 2021 a 2025 | Cinco enteros | Casos de cada año de referencia para la misma semana y población. |
| 2026 | Entero | Total de casos del grupo y semana del ejercicio. |
| Hombres, Mujeres | Dos enteros | Desglose del total de 2026. Su suma coincide con la columna 2026. |
| Código DANE | Texto | Código territorial de dos dígitos. Conserva el cero inicial. |

**Para importar los CSV**, elige UTF-8, separador coma y tipo texto para **Código DANE**. La combinación de Semana, Código DANE y Edad es única en Casos. Usa solo el código para vincular cada fila con su contorno en Mapa.

## Cartografía

[contornos.csv](mapa/contornos.csv) contiene **Departamento**, **Código DANE** y **Contorno SVG**. Este último campo guarda la ruta de dibujo de cada territorio para el atributo `d` de un elemento `path`, en un lienzo con `viewBox="0 0 504 684"`.

| Ejemplo | Código DANE | Filas en Casos | Filas en Mapa |
| --- | --- | ---: | ---: |
| Antioquia | `05` | 442 | 1 |
| Bogotá D.C. | `11` | 442 | 1 |
| Meta | `50` | 442 | 1 |

La fuente es el Marco Geoestadístico Nacional 2025 del [Departamento Administrativo Nacional de Estadística, DANE](https://www.dane.gov.co/). Se conserva una copia del [TopoJSON departamental de ytolosa/mapas-colombia](https://github.com/ytolosa/mapas-colombia/blob/b54e57b441fbe1d553441c75af6184e58b5304d2/output/topojson/col_departamentos_inset_nacional.topojson) con la [licencia de los datos](https://github.com/ytolosa/mapas-colombia/blob/b54e57b441fbe1d553441c75af6184e58b5304d2/LICENSE-DATA.md) bajo [Creative Commons Atribución 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/deed.es).

La variante `inset` desplaza y amplía San Andrés para hacerlo visible. Para el libro se reconstruyeron los polígonos, se ajustaron al lienzo, se simplificaron los bordes y se redondearon las coordenadas. Usa estos contornos para visualización. Para medir distancias o superficies se requieren geometrías georreferenciadas apropiadas.

## Canal endémico

El libro aplica el método de Bortman a los datos del ejercicio. Para cada semana, primero suma los casos de cada año según los filtros vigentes. El cálculo se hace sobre esos cinco totales anuales. Sumar límites calculados por separado daría otro resultado.

1. Transforma cada total histórico con `ln(casos + 1)`.
2. Calcula la media `m` y la desviación estándar muestral `s` de los cinco valores transformados.
3. Calcula el margen del intervalo del 95 % con `2,776445105 × s / √5`.
4. Aplica `exp(valor) − 1` a la media y a sus dos extremos. El límite inferior se acota en cero.
5. Compara el total de 2026 con el límite superior **sin redondear**. Cuenta hacia atrás desde la semana elegida mientras cada semana supere ese límite.

En el tablero, la franja **Alerta** designa los valores entre la media esperada y el límite superior. La etiqueta **En alerta** de la interpretación y los puntos blancos de la cuadrícula se activan al superar el límite superior. Por eso se puede ver la franja Alerta junto a un contador en cero.

### Ejemplo de control

Selecciona **Meta** y **0 a 4 años**. El punto blanco aparece en estas cuatro semanas consecutivas.

| Semana | Casos 2026 | Límite superior mostrado | Semanas consecutivas |
| ---: | ---: | ---: | ---: |
| 23 | 40 | 37,0 | 1 |
| 24 | 55 | 38,8 | 2 |
| 25 | 67 | 34,9 | 3 |
| 26 | 78 | 34,8 | 4 |

Los límites de la tabla se presentan con un decimal. Estas cifras son exclusivas de la simulación.
