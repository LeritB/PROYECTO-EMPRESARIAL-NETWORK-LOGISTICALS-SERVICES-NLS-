# Automatización y virtualización

## Respaldo de configuraciones por SSH

El script `respaldo_nls.py` permite al personal de TI consultar los routers y switches de NLS desde un equipo autorizado. En una sola ejecución, recorre los equipos de las tres sedes y guarda dos archivos por cada respaldo completado: la configuración en uso y un resumen del estado de las interfaces.

## Equipos incluidos

El script lee de `inventario.json` el nombre y la dirección IP de cada dispositivo. El inventario incluye 18 equipos.

| Sede | Routers | Switches multicapa | Switches de acceso | Total |
| --- | ---: | ---: | ---: | ---: |
| Santo Domingo · HQ | 3 | 2 | 3 | 8 |
| Santiago | 1 | 2 | 3 | 6 |
| La Romana | 1 | 2 | 1 | 4 |
| **Total** | **5** | **6** | **7** | **18** |

## Funcionamiento del script

La tarea se ejecuta con Python 3 y Paramiko desde un equipo de TI o gestión. El operador introduce sus credenciales y el script comprueba la identidad de cada dispositivo mediante las claves SSH verificadas en `known_hosts`.

| Etapa | Acción del script |
| --- | --- |
| Acceso al equipo | Abre una sesión SSH y, si es necesario, solicita el modo privilegiado para consultar la configuración. |
| Consulta de la configuración | Ejecuta `show running-config` y comprueba que la salida contenga `hostname` y `end` antes de guardarla. |
| Consulta de las interfaces | Ejecuta `show ip interface brief` para registrar las direcciones IP y el estado de las interfaces en ese momento. |
| Registro del resultado | Marca el equipo como `OK` al guardar ambos archivos. Si ocurre un error durante la conexión o la consulta, registra el motivo y continúa con el siguiente dispositivo. |

## Archivos de salida

Cada ejecución crea una carpeta con fecha y hora dentro de `respaldos/`. Esto permite conservar varias copias del mismo equipo e identificar cuándo se obtuvo cada una.

| Archivo | Contenido |
| --- | --- |
| `R1_HQ.cfg` | Ejemplo de archivo por equipo. Contiene la configuración en uso del router de borde de Santo Domingo. |
| `R1_HQ-interfaces.txt` | Ejemplo del resumen de interfaces del mismo router, con su dirección IP, estado y protocolo de línea. |
| `resultado.json` | Resumen de la ejecución con el nombre de cada equipo, su estado `OK` o `ERROR` y el motivo del fallo cuando corresponde. |

Los respaldos se conservan en privado porque pueden contener datos de acceso. La ejecución completa sobre los 18 equipos de la topología está pendiente de validación.
