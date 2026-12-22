# HydroPacha G001 · Introducción práctica a la hidrología

Código de Python de la guía G001. Recorre una cuenca desde su forma hasta su balance hídrico: tiempo de concentración, polígonos de Thiessen, evapotranspiración, número de curva y error de cierre.

## Empieza aquí

**Sin instalar nada:** abre un cuaderno en Google Colab.

| Unidad | Cuaderno | Qué harás |
|---|---|---|
| 1 | [El agua en la cuenca](cuadernos/01_el_agua_en_la_cuenca.ipynb) | Área, perímetro, forma y tiempo de concentración |
| 2 | [Precipitación](cuadernos/02_precipitacion.ipynb) | Trazar polígonos de Thiessen y ver el sesgo de una red en el valle |
| 3 | [Evapotranspiración](cuadernos/03_evapotranspiracion.ipynb) | Calcular Ra sin tablas y la ETo de un año |
| 4 | [Infiltración y escorrentía](cuadernos/04_infiltracion_y_escorrentia.ipynb) | Repartir una tormenta con el número de curva |
| 5 | [Balance hídrico](cuadernos/05_balance_hidrico.ipynb) | Cerrar un balance y convertir el caudal del río Pampas en lámina |
| 6 | [Datos en el Perú](cuadernos/06_datos_en_el_peru.ipynb) | Encontrar tres problemas en una serie |

Cada cuaderno tiene arriba un botón «Open in Colab» y termina con un reto.

**En tu computadora** (Python 3.10 o posterior):

```bash
git clone https://github.com/cisneros-hydro/hydropacha-g001.git
cd hydropacha-g001
pip install -r requirements.txt jupyter
jupyter notebook cuadernos
```

## Úsalo en tu código

```python
from cuenca import lluvia, eto, balance

pesos = lluvia.thiessen(estaciones, divisoria)      # coordenadas proyectadas, no grados
p = lluvia.media_ponderada(lluvias, pesos)          # mm
q = balance.caudal_a_lamina(2.0, 250)               # m³/s y km² → mm/año
balance.balance(p=p, etr=460, q=q)
```

## Qué hay en cada carpeta

- `cuenca/`: las funciones, un módulo por unidad. Cada una indica su ficha en la guía.
- `cuadernos/`: seis cuadernos ya ejecutados, uno por unidad.
- `datos/`: archivos de ejemplo y su [procedencia](datos/README.md).
- `pruebas/`: 13 pruebas que comprueban que el código reproduce las cifras impresas en la guía. Se ejecutan con `pip install pytest` y `pytest`.

## Límites

- Kirpich se calibró con cuencas de unas 0,5 a 45 ha; en cuencas andinas grandes solo sirve para comparar.
- El número de curva es un método de tormenta, no anual, y sus tablas vienen de suelos de EE. UU.
- Hargreaves-Samani da la demanda (ETo), no la evapotranspiración real que entra en el balance.
- Thiessen ignora la altitud.
- Salvo las cifras del río Pampas, los datos son ilustrativos.

## Fuentes de los métodos

Kirpich (1940); Thiessen (1911); Hargreaves y Samani (1985); Allen et al. (2006, FAO-56, para Ra y ETo); NRCS (2004, número de curva); Autoridad Nacional del Agua (2010, río Pampas). Las referencias completas están en la guía.

## Las tres guías

[G001 · Introducción a la hidrología](https://github.com/cisneros-hydro/hydropacha-g001) · [G002 · Métodos de aforo](https://github.com/cisneros-hydro/hydropacha-g002) · [G003 · Datos pluviométricos](https://github.com/cisneros-hydro/hydropacha-g003)

## Cómo citar

Cisneros Aguirre, Y. (2027). *Introducción práctica a la hidrología: código de la guía G001* (versión 1.0.0) [Software]. HydroPacha.

## Licencia

El código y los cuadernos tienen [licencia MIT](LICENSE): puedes usarlos y modificarlos si conservas el aviso de autoría. La licencia no cubre la guía en PDF, que tiene todos los derechos reservados.
