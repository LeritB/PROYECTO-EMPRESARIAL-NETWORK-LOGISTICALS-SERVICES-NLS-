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
