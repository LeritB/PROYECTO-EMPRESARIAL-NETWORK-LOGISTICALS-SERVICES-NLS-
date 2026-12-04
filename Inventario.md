## 🖧 INVENTARIO Y ESPECIFICACIONES DE LOS DISPOSITIVOS

## 🖧 INVENTARIO Y ESPECIFICACIONES DE LOS DISPOSITIVOS

La topología de NLS en **PNETLab** cuenta con **31 dispositivos** distribuidos entre el proveedor de Internet y las tres sedes. El laboratorio incluye **19 equipos de red IOL**, **9 estaciones VPCS** y **3 servidores** ubicados en el centro de datos de Santo Domingo.

La memoria se expresa en **GB de RAM por nodo**. El router del ISP y los tres routers de borde WAN tienen **512 GB cada uno**. Los demás equipos, incluidos los tres servidores del centro de datos, tienen **256 GB cada uno**.

| Tipo de dispositivo | Cantidad | RAM por nodo |
| --- | ---: | ---: |
| Router IOL del proveedor de Internet | 1 | 512 GB |
| Router IOL de borde WAN | 3 | 512 GB |
| Router IOL interno de HQ | 2 | 256 GB |
| Switch IOL multicapa de distribución | 6 | 256 GB |
| Switch IOL de acceso | 7 | 256 GB |
| Estación virtual VPCS | 9 | 256 GB |
| Servidor del centro de datos | 3 | 256 GB |
| **Total** | **31** | |

### 🌐 Proveedor de Internet — 1 dispositivo

| Dispositivo | Tipo y función | RAM |
| --- | --- | ---: |
| `ISP` | Router IOL del proveedor. Tiene un enlace WAN hacia cada sede mediante `R1_HQ`, `R-SANTIAGO` y `R-ROMANA`. | 512 GB |

### 🏢 Santo Domingo · Sede central HQ — 14 dispositivos

| Ubicación | Dispositivo(s) | Tipo y función | Cantidad | RAM por nodo |
| --- | --- | --- | ---: | ---: |
| Edificio central | `R1_HQ` | Router IOL de borde WAN. Conecta HQ con el ISP, los dos routers internos y los tres servidores del centro de datos. | 1 | 512 GB |
| Edificio central | `R2_HQ` y `R3_HQ` | Routers IOL internos. Conectan `R1_HQ` con el par de switches de distribución de HQ. | 2 | 256 GB |
| Edificio A | `SW-MULTICAPA HQ (1)` | Switch IOL multicapa. Forma el par de distribución de HQ con el equipo del edificio B. | 1 | 256 GB |
| Edificio A | `SW1-HQ` y `SW2-HQ` | Switches IOL de acceso para los puestos de trabajo del edificio A. | 2 | 256 GB |
| Edificio A | `VPC1-HQ` y `VPC2-HQ` | Estaciones VPCS conectadas a `SW1-HQ` y `SW2-HQ`, respectivamente. | 2 | 256 GB |
| Edificio B | `SW-MULTICAPA HQ (2)` | Switch IOL multicapa. Forma el par de distribución de HQ con el equipo del edificio A. | 1 | 256 GB |
| Edificio B | `SW3-HQ` | Switch IOL de acceso para el puesto de trabajo del edificio B. | 1 | 256 GB |
| Edificio B | `VPC3-HQ` | Estación VPCS conectada a `SW3-HQ`. | 1 | 256 GB |
| Centro de datos · Área 4 | Servidor DHCP | Asigna direcciones IP, máscara, puerta de enlace y DNS a los clientes de HQ. | 1 | 256 GB |
| Centro de datos · Área 4 | Servidor DNS | Resuelve los nombres de los servicios internos de NLS. | 1 | 256 GB |
| Centro de datos · Área 4 | Servidor AAA/RADIUS | Centraliza la autenticación del personal que administra los equipos de red. | 1 | 256 GB |

### 🏬 Santiago — 9 dispositivos

| Dispositivo(s) | Tipo y función | Cantidad | RAM por nodo |
| --- | --- | ---: | ---: |
| `R-SANTIAGO` | Router IOL de borde WAN. Conecta la sede con el ISP y con los dos switches multicapa locales. | 1 | 512 GB |
| `SW-MULTICAPA SANTIAGO (1)` y `SW-MULTICAPA SANTIAGO (2)` | Switches IOL de distribución. Conectan los tres switches de acceso con el router de la sede. | 2 | 256 GB |
| `SW SANTIAGO (1)`, `SW SANTIAGO (2)` y `SW SANTIAGO (3)` | Switches IOL de acceso. Cada uno conecta una estación de trabajo. | 3 | 256 GB |
| `VPC1-STI`, `VPC2-STI` y `VPC3-STI` | Estaciones VPCS conectadas a los switches de acceso 1, 2 y 3, respectivamente. | 3 | 256 GB |

### 🏬 La Romana — 7 dispositivos

| Dispositivo(s) | Tipo y función | Cantidad | RAM por nodo |
| --- | --- | ---: | ---: |
| `R-ROMANA` | Router IOL de borde WAN. Conecta la sede con el ISP y enruta el tráfico entre las VLAN locales. | 1 | 512 GB |
| `SW-MULTICAPA ROMANA (1)` y `SW-MULTICAPA ROMANA (2)` | Switches IOL de distribución. Ambos enlazan el switch de acceso con el router de la sede. | 2 | 256 GB |
| `SW-ROMANA` | Switch IOL de acceso compartido por las tres estaciones de trabajo de La Romana. | 1 | 256 GB |
| `VPC1-ROM`, `VPC2-ROM` y `VPC3-ROM` | Estaciones VPCS conectadas al mismo `SW-ROMANA`, cada una en un puerto distinto. | 3 | 256 GB |

## 🖧 DISPOSITIVOS Y SISTEMAS UTILIZADOS

Para construir la topología de NLS utilizamos tres tipos de nodos virtuales: routers para comunicar redes, switches multicapa para conectar y distribuir el tráfico dentro de las sedes y contenedores Docker para representar equipos Linux. Cada tipo de nodo utiliza una imagen distinta.

## 🖧 DISPOSITIVOS Y SISTEMAS UTILIZADOS

En la topología de NLS distinguimos cuatro funciones. Los routers de borde conectan las sedes con el proveedor, el router ISP representa la red del proveedor, los switches multicapa distribuyen el tráfico dentro de cada sede y los contenedores Docker representan los equipos Linux desde los que probamos la conexión.

| Dispositivo | Imagen utilizada | Función en la topología |
| --- | --- | --- |
| 🌐 Router de sede | `antigenes3` | Encaminamos el tráfico entre redes. En cada sede, el router de borde proporciona la salida hacia el ISP. |
| ☁️ Router del proveedor de Internet (ISP) | `Antigenese3` | Tiene un enlace WAN hacia cada sede y transporta el tráfico entre sus routers de borde. Su interfaz loopback `8.8.8.8/32` sirve como destino para probar la salida a Internet en el laboratorio. |
| 🔀 Switch multicapa virtual | `L2-ADVENTERPRISE-RAM-2-15-2011` | Agrupa los puertos por departamento mediante VLAN y transporta esas VLAN entre switches a través de enlaces troncales. |
| 🖥️ Contenedor Docker | `Kalinet-Desktop` | Representa un equipo Linux de escritorio. Desde él podemos obtener una IP por DHCP, consultar el DNS y abrir la página web de NLS para comprobar la conexión desde el puesto de un empleado. |
