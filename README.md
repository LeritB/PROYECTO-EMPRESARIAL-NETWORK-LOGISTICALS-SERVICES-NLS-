![NLS · RED EMPRESARIAL MULTISEDE](./imagenes/portada-nls.gif)

<p align="center"><strong>Proyecto final de Conmutación y Enrutamiento</strong> · TI-203</p>


## INTEGRANTES DEL GRUPO

| Integrante | Matrícula |
|:---|:---|
| ![](https://api.iconify.design/mdi/account.svg?color=%23C99A73&width=20) Andrés Suriel Cuello | 2025-1597 |
| ![](https://api.iconify.design/mdi/account.svg?color=%23A86A50&width=20) Denzel Morla Rivas | 2025-2675 |
| ![](https://api.iconify.design/mdi/account.svg?color=%23E2CBA8&width=20) Marcos Antonio Martínez | 2025-0855 |
| ![](https://api.iconify.design/mdi/account.svg?color=%23B89755&width=20) Jassiel Sánchez | 2025-2164 |
| ![](https://api.iconify.design/mdi/account.svg?color=%238F7365&width=20) Ricardo Emil Del Orbe | 2025-2666 |
| ![](https://api.iconify.design/mdi/account.svg?color=%23D9AAA0&width=20) Lindsey Perdomo | 2025-0690 |

## DESCRIPCIÓN GENERAL

En este proyecto diseñaremos e implementaremos en **PNETLab** la red empresarial de **NLS**, que conectará la sede central de Santo Domingo con las sucursales de Santiago y La Romana. La red dará soporte a los departamentos de cada sede, a las llamadas del centro de atención y a los servicios de la empresa. El diseño contempla enlaces redundantes y un crecimiento del **40 % en cinco años**.

| APARTADOS | IMPLEMENTACIONES |
|---|---|
| 📈 **Direccionamiento y crecimiento** | Diseñar las subredes con **VLSM** según la cantidad de equipos de cada departamento y reservar direcciones para el crecimiento previsto. |
| 🗂️ **Segmentación por departamento** | Crear una **VLAN** por departamento, una VLAN de gestión y una VLAN nativa distinta de la VLAN 1. Especificar qué VLAN pueden circular por cada troncal **802.1Q**. |
| 🔁 **Puerta de enlace redundante** | Configurar **HSRPv2** con `preempt` en Santo Domingo y Santiago. Distribuir el rol de gateway activo por VLAN entre los dos switches multicapa. En La Romana, utilizar **router-on-a-stick** para el enrutamiento entre VLAN. |
| 🔗 **Redundancia de enlaces** | Agrupar los enlaces entre switches de distribución mediante **EtherChannel con LACP**. Configurar **Rapid PVST+** y hacer coincidir el switch raíz de cada VLAN con su gateway HSRP activo donde corresponda. |
| 🧭 **Enrutamiento entre sedes** | Implementar **OSPFv2 multiárea**. Asignar el área **0** al núcleo de Santo Domingo y a los túneles, el área **1** a Santiago y el área **2** a La Romana. Configurar autenticación OSPF y anunciar la ruta por defecto desde el router de borde de Santo Domingo. |
| 🌐 **Salida a Internet** | Configurar **PAT** en el borde de cada sede y **NAT estática** en Santo Domingo para publicar el servidor web. Usar la interfaz loopback `8.8.8.8/32` del ISP como destino para las pruebas de conectividad. |
| 🔐 **Conexión segura entre sedes** | Crear dos túneles **GRE sobre IPsec** desde Santo Domingo, uno hacia Santiago y otro hacia La Romana. Ejecutar OSPF sobre ambos para intercambiar rutas entre las sedes. |
| 🔑 **Control de acceso y administración segura** | Aplicar **ACL nombradas** para controlar el tráfico entre VLAN y el acceso a los servidores. Restringir el acceso VTY a las VLAN de TI y gestión. Configurar **SSHv2**, **AAA con RADIUS**, un usuario local de respaldo, un banner y el cierre de sesiones inactivas. |
| 🛡️ **Seguridad de capa 2** | Aplicar **Port Security**, **DHCP Snooping**, **DAI**, **PortFast**, **BPDU Guard** y **Root Guard** según la función de cada puerto. Desactivar **DTP** y asignar los puertos sin uso a una VLAN de estacionamiento antes de apagarlos. |
| 🖥️ **Servicios de red** | Alojar los servicios de **DNS, web, correo y NFS/RADIUS** en Santo Domingo. Usar **DHCP relay** para que las VLAN de la sede central alcancen su servidor DHCP. En Santiago y La Romana, asignar las direcciones mediante DHCP local. |
| 🎧 **Calidad de servicio para voz** | Priorizar las llamadas del centro de atención mediante marcado **DSCP EF** y una cola de prioridad **LLQ**. Documentar la política de **QoS** prevista si el simulador limita su implementación. |
| 📊 **Monitoreo y respaldo** | Identificar equipos vecinos con **CDP/LLDP**, sincronizar la hora con **NTP**, centralizar eventos con **Syslog**, supervisar los dispositivos con **SNMP** y guardar copias de las configuraciones en **TFTP**. |
| ⚙️ **Automatización y virtualización** | Crear un script de **Python** o un playbook de **Ansible** para consultar equipos o respaldar sus configuraciones. Proponer cómo alojar los servidores del centro de datos en máquinas virtuales. |

## 🗺️ DISEÑO Y ELECCIÓN DE LA TOPOLOGÍA

Antes de elaborar el presupuesto, diseñamos un primer esquema para decidir cómo conectaríamos la sede central de NLS en Santo Domingo con las sucursales de Santiago y La Romana. Tomamos en cuenta la cantidad de empleados de cada sede, las necesidades de sus departamentos y el crecimiento previsto para los próximos cinco años. También consideramos cómo trabajaría el personal de TI cuando tuviera que atender una falla o incorporar un nuevo departamento.

### 🖧 TOPOLOGIA VIRTUAL EN PNETLab

Comenzamos en PNETLab para definir dónde ubicar los routers y switches y qué enlaces necesitaría cada sede. Una de las primeras decisiones fue conectar cada switch de acceso a dos switches de distribución. Por ejemplo, si se interrumpe uno de los enlaces que da servicio al edificio A de Santo Domingo, queda un segundo camino para que sus usuarios alcancen el resto de la red una vez que los protocolos de redundancia completen la recuperación.

[![Topología virtual de NLS con la segmentación por áreas, edificios y sedes](./imagenes/topologia-pnetlab.png)](./imagenes/topologia-pnetlab.png)

Elegimos esta estructura porque podemos repetirla a medida que crezca la empresa. Si Santiago amplía su centro de atención, podemos incorporar otro switch de acceso y conectarlo al par de distribución existente, siempre que haya puertos y capacidad disponibles. Así podemos ampliar una sede por etapas y concentrar la inversión donde aumente la demanda.

### 🏢 MODELO FISICO

Con la estructura virtual definida, trasladamos el diseño a un plano en planta. En Santo Domingo ubicamos los equipos de acceso en los edificios A y B. En Santiago y La Romana representamos la distribución de cada sucursal y sus puestos de trabajo. El plano reúne las tres sedes en una misma vista para que se pueda seguir el recorrido desde una computadora hasta el router que conecta su oficina con el proveedor de Internet.

[![Plano físico de NLS en Santo Domingo, Santiago y La Romana](./imagenes/plano%20fisico.png)](./imagenes/plano%20fisico.png)

La vista de PNETLab conserva la segmentación por áreas y el detalle de los enlaces redundantes. El plano físico simplifica el cableado para mostrar dónde se ubicaría cada equipo. Con ambas vistas definimos el modelo que usamos como base para el inventario y el presupuesto de NLS.


## 🖧 INVENTARIO Y ESPECIFICACIONES DE LOS DISPOSITIVOS

La topología de NLS en **PNETLab** cuenta con **26 dispositivos** distribuidos entre el proveedor de Internet y las tres sedes. Incluye **19 equipos IOL** y **7 estaciones VPCS**, una por cada switch de acceso.

La memoria se expresa en **GB por nodo**. El router del ISP y los tres routers de borde WAN tienen **512 GB de RAM cada uno**. Los demás dispositivos tienen **256 GB de RAM cada uno**.

| Tipo de dispositivo | Cantidad | RAM por nodo |
|:---|---:|---:|
| Router IOL del proveedor de Internet | 1 | 512 GB |
| Router IOL de borde WAN | 3 | 512 GB |
| Router IOL interno de HQ | 2 | 256 GB |
| Switch IOL multicapa de distribución | 6 | 256 GB |
| Switch IOL de acceso | 7 | 256 GB |
| Estación virtual VPCS | 7 | 256 GB |
| **Total** | **26** | |



### 🌐 Proveedor de Internet — 1 dispositivo

| Dispositivo | Ubicación y función |
|:---|:---|
| `ISP` | Router externo que simula al proveedor de Internet. Tiene un enlace WAN hacia cada router de borde de NLS: `R1_HQ`, `R-SANTIAGO` y `R-ROMANA`. |

### 🏢 Santo Domingo — Sede central HQ · 11 dispositivos

| Ubicación | Dispositivos | Función y conexiones |
|:---|:---|:---|
| Edificio central | `R1_HQ` | Router de borde WAN. Conecta HQ con el ISP y con los routers internos `R2_HQ` y `R3_HQ`. |
| Edificio central | `R2_HQ` y `R3_HQ` | Routers internos. Cada uno tiene enlaces hacia los switches multicapa de los edificios A y B. |
| Edificio A | `SW-MULTICAPA HQ (1)` | Switch de distribución. Forma un par con el switch multicapa del edificio B. |
| Edificio A | `SW1-HQ` y `SW2-HQ` | Switches de acceso con enlaces hacia ambos switches de distribución. |
| Edificio A | `VPC1-HQ` y `VPC2-HQ` | Estaciones conectadas a `SW1-HQ` y `SW2-HQ`, respectivamente. |
| Edificio B | `SW-MULTICAPA HQ (2)` | Switch de distribución interconectado con `SW-MULTICAPA HQ (1)`. |
| Edificio B | `SW3-HQ` | Switch de acceso con enlaces hacia ambos switches de distribución. |
| Edificio B | `VPC3-HQ` | Estación conectada a `SW3-HQ`. |

### 🏬 Santiago — 9 dispositivos

| Dispositivos | Función y conexiones |
|:---|:---|
| `R-SANTIAGO` | Router de borde WAN. Conecta la sucursal con el ISP y con los dos switches multicapa locales. |
| `SW-MULTICAPA SANTIAGO (1)` y `SW-MULTICAPA SANTIAGO (2)` | Par de switches de distribución interconectados. Ambos dan servicio a los tres switches de acceso. |
| `SW SANTIAGO (1)`, `SW SANTIAGO (2)` y `SW SANTIAGO (3)` | Switches de acceso. Cada uno conecta una estación de trabajo. |
| `VPC1-STI`, `VPC2-STI` y `VPC3-STI` | Estaciones conectadas a los switches de acceso 1, 2 y 3, respectivamente. |

### 🏬 La Romana — 5 dispositivos

| Dispositivos | Función y conexiones |
|:---|:---|
| `R-ROMANA` | Router de borde WAN. Conecta la sucursal con el ISP y con los dos switches multicapa locales. |
| `SW-MULTICAPA ROMANA (1)` y `SW-MULTICAPA ROMANA (2)` | Par de switches de distribución interconectados. Ambos tienen enlace hacia `SW-ROMANA`. |
| `SW-ROMANA` | Switch de acceso que conecta la estación de trabajo con la red de la sucursal. |
| `VPC1-ROM` | Estación conectada a `SW-ROMANA`. |


## 💰 PRESUPUESTO GENERAL

El presupuesto de NLS contempla **3,400 puestos de trabajo** distribuidos entre Santo Domingo, Santiago y La Romana. Se prevé una computadora por puesto y un auricular USB para cada uno de los **1,400 agentes del centro de atención**. Los importes son estimaciones de planificación en pesos dominicanos, antes de impuestos.

### Alcance del presupuesto

- 🏗️ **Alojamiento e instalaciones físicas.** Se contempla el alquiler de oficinas en las tres sedes. La dirección exacta y el alquiler mensual de cada inmueble quedan pendientes de cotización. El alquiler se registra por separado como gasto recurrente.
- 🛠️ **Adecuación y acondicionamiento.** Se incluyen divisiones, acabados, tratamiento acústico, iluminación, adecuaciones eléctricas y ajustes al aire acondicionado existente.
- 🪑 **Mobiliario y áreas complementarias.** Cada puesto contará con mesa y silla. Las áreas comunes contemplan recepción, dispensadores de agua, espacios de descanso, señalización y decoración.
- 💻 **Equipamiento tecnológico y eléctrico.** Se incluyen las computadoras y sus periféricos, los equipos de voz, la infraestructura de red, los servidores, el cableado y las UPS para los equipos críticos.

### Inversión inicial por partida

| Apartados | Implementaciones | Estimaciones | Imágenes |
|---|---|---:|---|
| 🔌 **Switches de acceso** | 85 switches administrables de 48 puertos a RD$100,000 por unidad. Se combinarán equipos PoE y sin PoE según las necesidades de alimentación de los dispositivos conectados. | RD$8,500,000 | [![Switches PoE y sin PoE](./imagenes/partida-01.jpg)](./imagenes/partida-01.jpg) |
| 🛜 **Distribución, WAN y seguridad** | Seis switches multicapa, routers de borde, firewalls, módulos ópticos y un equipo de respaldo para el borde de Santo Domingo. El costo definitivo dependerá del rendimiento requerido. | RD$12,000,000 | [![Switch multicapa, router, firewall, módulo óptico y router de respaldo](./imagenes/partida-02.jpg)](./imagenes/partida-02.jpg) |
| 🗄️ **Servidores y respaldo** | Hosts de virtualización, almacenamiento y copias de seguridad para los servicios de red y telefonía de la empresa. | RD$8,000,000 | [![Virtualización, almacenamiento, copias de seguridad y servicios](./imagenes/partida-03.jpg)](./imagenes/partida-03.jpg) |
| 🧵 **Cableado instalado** | 3,400 puntos de red a RD$5,000 por punto. Incluye cableado horizontal, terminación, etiquetado, racks, fibra óptica y certificación. El metraje se validará en cada sede. | RD$17,000,000 | [![Cableado, terminación, etiquetas, rack, fibra y certificación](./imagenes/partida-04.jpg)](./imagenes/partida-04.jpg) |
| 🖥️ **Computadoras** | 3,400 conjuntos a RD$40,000 por puesto. Cada conjunto incluye computadora de escritorio, monitor, teclado y ratón. | RD$136,000,000 | [![Computadora, monitor, teclado y ratón](./imagenes/partida-05.jpg)](./imagenes/partida-05.jpg) |
| 🪑 **Mobiliario individual** | 3,400 conjuntos de mesa y silla a RD$25,000 por puesto de trabajo. | RD$85,000,000 | [![Mesa de trabajo y silla de oficina](./imagenes/partida-06.jpg)](./imagenes/partida-06.jpg) |
| 🎧 **Equipamiento de voz** | 1,400 auriculares USB a RD$4,000 por unidad. Cada agente atenderá las llamadas desde la computadora presupuestada en su puesto. | RD$5,600,000 | [![Auricular USB y computadora del agente](./imagenes/partida-07.jpg)](./imagenes/partida-07.jpg) |
| ❄️ **Adecuación de locales** | Provisión de RD$20,000 por puesto para divisiones, tratamiento acústico, iluminación, cableado eléctrico, tomas de corriente, acabados y ajustes al aire acondicionado existente. | RD$68,000,000 | [![Divisiones, acústica, iluminación, electricidad, climatización y acabados](./imagenes/partida-08.jpg)](./imagenes/partida-08.jpg) |
| 🔋 **Respaldo y áreas comunes** | UPS para equipos críticos, mobiliario compartido, recepción, señalización, dispensadores de agua, áreas de descanso y decoración básica con plantas y cuadros. | RD$10,000,000 | [![UPS, mobiliario, recepción, señalización, dispensador, zona de descanso, plantas y cuadros](./imagenes/partida-09.jpg)](./imagenes/partida-09.jpg) |
| 🧑‍🔧 **Implementación** | Diseño detallado, configuración, integración, pruebas, migración, capacitación y documentación. La instalación del cableado se contabiliza en su propia partida. | RD$8,000,000 | [![Diseño, configuración, integración, pruebas, migración, capacitación y documentación](./imagenes/partida-10.jpg)](./imagenes/partida-10.jpg) |
| **Subtotal** | Suma de las diez partidas. | **RD$358,100,000** | |
| **Contingencia de planificación** | Reserva del 10 % sobre el subtotal. | **RD$35,810,000** | |
| **Total estimado antes de impuestos** | **Inversión inicial con contingencia incluida.** | **RD$393,910,000** | |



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


