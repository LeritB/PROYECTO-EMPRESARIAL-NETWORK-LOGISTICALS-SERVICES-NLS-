# Voz y calidad de servicio

NLS reserva la VLAN 15 para el tráfico de voz de los centros de atención de Santo Domingo y Santiago. Cada sede utiliza una subred propia. El direccionamiento contempla un crecimiento del 40 % a cinco años.

| Sede | VLAN | Subred de voz | Puerta de enlace HSRP | Capacidad prevista |
| --- | ---: | --- | --- | --- |
| Santo Domingo | 15 · VOZ | `172.16.16.0/21` | `172.16.16.1` | De 900 a 1,260 terminales |
| Santiago | 15 · VOZ | `172.16.36.0/22` | `172.16.36.1` | De 500 a 700 terminales |

## Tratamiento del tráfico de voz

La VLAN identifica el segmento de voz. Cuando una llamada comparte un enlace congestionado con transferencias de datos, la calidad depende también de cómo el equipo atiende los paquetes que esperan para salir.

| Elemento | Función en el diseño | Estado documentado |
| --- | --- | --- |
| VLAN de voz | Agrupa los terminales de voz de cada centro de atención. | La VLAN 15 y su puerta de enlace figuran en las configuraciones de ambas sedes. |
| Marcado DSCP EF | Identifica los paquetes de audio para que los equipos puedan darles un tratamiento preferente. | Previsto en el diseño. |
| Cola de prioridad | Da preferencia al audio cuando hay tráfico en espera en la interfaz de salida. | La aplicación de la política y su comportamiento bajo congestión quedan pendientes de validación. |
