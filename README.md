[README.md](https://github.com/user-attachments/files/35836133/README.md)
![NLS · Red empresarial multisede](./imagenes/portada-nls.gif)

<p align="center"><strong>Proyecto final de Conmutación y Enrutamiento</strong> · TI-203</p>

## INTEGRANTES DEL GRUPO

| Integrante | Matrícula |
|---|---|
| ![](https://api.iconify.design/mdi/account.svg?color=%23C99A73&width=20) Andrés Suriel Cuello | 2025-1597 |
| ![](https://api.iconify.design/mdi/account.svg?color=%23A86A50&width=20) Denzel Morla Rivas | 2025-2675 |
| ![](https://api.iconify.design/mdi/account.svg?color=%23E2CBA8&width=20) Marcos Antonio Martínez | 2025-0855 |
| ![](https://api.iconify.design/mdi/account.svg?color=%23B89755&width=20) Jassiel Sánchez | 2025-2164 |
| ![](https://api.iconify.design/mdi/account.svg?color=%238F7365&width=20) Ricardo Emil Del Orbe | 2025-2666 |
| ![](https://api.iconify.design/mdi/account.svg?color=%23D9AAA0&width=20) Lindsey Perdomo | 2025-0690 |

## DESCRIPCIÓN GENERAL

En este proyecto diseñaremos e implementaremos en **PNETLab** la red empresarial de **NLS**, que conectará la sede central de Santo Domingo con las sucursales de Santiago y La Romana. La red dará soporte a los departamentos de cada sede, a las llamadas del centro de atención y a los servicios de la empresa. El diseño contempla enlaces redundantes y un crecimiento del **40 % en cinco años**.

## 📂 Documentación del proyecto

| Apartado | Contenido |
|---|---|
| 🗺️ [Topología de la red](./Topologia%20de%20la%20red.md) | Diseño en PNETLab, segmentación por áreas y plano físico de las tres sedes. |
| 📘 [Informe técnico](./informe/) | Direccionamiento, VLAN, redundancia, enrutamiento, seguridad y servicios de red. |
| 🖧 [Inventario de dispositivos](./informe/inventario.md) | Routers, switches y estaciones virtuales organizados por sede y edificio. |
| 💰 [Presupuesto general](./cotizacion/) | Equipamiento, instalaciones, mobiliario y costos estimados por partida. |
| 🖼️ [Imágenes del proyecto](./imagenes/) | Planos de la red e imágenes del equipamiento presupuestado. |
## 📚 ESPECIFICACIONES Y DOCUMENTACIÓN POR TEMA


En esta sección reunimos la documentación técnica de la red empresarial de NLS. Cada documento desarrolla un aspecto de la topología y explica cómo se aplica en Santo Domingo, Santiago o La Romana. Para seguir el diseño completo, recomendamos comenzar por la arquitectura y el direccionamiento. También puedes ir directamente al tema que quieras consultar.

| N.º | Documento | Qué encontrarás |
|:---:|---|---|
| 00 | [Arquitectura de la red](./docs/00-arquitectura.md) | Topología virtual en PNETLab, plano físico de las tres sedes y motivos por los que elegimos este diseño. |
| 01 | [Direccionamiento IPv4 y VLSM](./docs/01-direccionamiento.md) | Subredes por sede y departamento, puertas de enlace, enlaces punto a punto y cálculo del 40 % de crecimiento. |
| 02 | [VLAN y enlaces troncales](./docs/02-vlan-y-troncales.md) | Tabla de VLAN, asignación de puertos de acceso, VLAN de gestión y VLAN permitidas en cada troncal 802.1Q. |
| 03 | [EtherChannel y Rapid PVST+](./docs/03-etherchannel-y-stp.md) | Enlaces agrupados con LACP, elección del switch raíz por VLAN y caminos alternativos ante la caída de un enlace. |
| 04 | [Gateways y enrutamiento entre VLAN](./docs/04-gateways.md) | HSRPv2 en Santo Domingo y Santiago, reparto del rol activo entre switches y subinterfaces del router en La Romana. |
| 05 | [OSPFv2 multiárea](./docs/05-ospf.md) | Áreas por sede, vecinos OSPF, interfaces pasivas, autenticación y propagación de la ruta por defecto desde HQ. |
| 06 | [Internet y traducción de direcciones](./docs/06-internet-y-nat.md) | Conexión con el ISP, PAT en cada sede, NAT estática del servidor web y prueba de alcance a `8.8.8.8`. |
| 07 | [WAN segura entre sedes](./docs/07-wan-y-vpn.md) | Elección de la solución WAN, túneles GRE sobre IPsec desde HQ hacia las sucursales y verificación del tráfico cifrado. |
| 08 | [Seguridad y control de acceso](./docs/08-seguridad-y-acl.md) | Matriz de permisos, ACL por origen y destino, acceso administrativo por SSH y RADIUS, y protecciones de capa 2. |
| 09 | [DHCP y servicios de red](./docs/09-dhcp-y-servicios.md) | Pools, exclusiones y relay DHCP. Ubicación y función de los servicios DNS, web, correo y NFS/RADIUS. |
| 10 | [Voz y calidad de servicio](./docs/10-voz-y-qos.md) | Tráfico del call center, marcado DSCP EF y política de prioridad para llamadas cuando el enlace está ocupado. |
| 11 | [Monitoreo y respaldos](./docs/11-monitoreo-y-respaldos.md) | Descubrimiento de vecinos, sincronización con NTP, registro de eventos con Syslog, monitoreo con SNMP y copias en TFTP. |
| 12 | [Automatización y virtualización](./docs/12-automatizacion-y-virtualizacion.md) | Tarea de consulta o respaldo de equipos, salida de su ejecución y propuesta de máquinas virtuales para el centro de datos. |
| 13 | [Pruebas y evidencias](./docs/13-pruebas-y-evidencias.md) | Qué se probó, desde qué equipo, qué resultado se esperaba y qué se observó. Incluye conectividad, redundancia, VPN y permisos de acceso. |
| 14 | [Incidencias y soluciones](./docs/14-incidencias-y-soluciones.md) | Síntoma de cada falla, diagnóstico, corrección aplicada y prueba que confirmó la recuperación del servicio. |

## 🗃️ ARCHIVOS DEL PROYECTO

| Carpeta | Contenido |
|---|---|
| [`imagenes/`](./imagenes/) | [Topología virtual segmentada](./imagenes/topologia-pnetlab.png), [plano físico de las tres sedes](./imagenes/plano%20fisico.png), portada e imágenes del presupuesto. |
| [`docs/`](./docs/) | Documentos técnicos enlazados en el índice anterior. |
| [`topologia/`](./topologia/) | Archivo exportado de PNETLab para abrir el laboratorio y revisar las conexiones entre equipos. |
| [`configs/`](./configs/) | Configuraciones organizadas por sede y dispositivo para reproducir el laboratorio. |
| [`running-configs/`](./running-configs/) | Configuración final de cada router y switch, exportada con `show running-config`. |
| [`automatizacion/`](./automatizacion/) | Script de Python o playbook de Ansible y ejemplo de su ejecución. |
| [`capturas/`](./capturas/) | Evidencias organizadas por prueba para localizar la captura correspondiente a cada resultado. |
| [`sprints/`](./sprints/) | Backlogs, actas, revisiones y avances del equipo durante cada sprint. |


