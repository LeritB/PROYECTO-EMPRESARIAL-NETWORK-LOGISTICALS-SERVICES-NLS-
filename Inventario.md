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

| Dispositivo | Tipo y función | RAM |
| --- | --- | ---: |
| `ISP` | Router IOL del proveedor. Conecta los routers de borde de Santo Domingo, Santiago y La Romana. | 512 GB |

### 🏢 Santo Domingo · Sede central HQ — 11 dispositivos

| Ubicación | Dispositivo(s) | Tipo y función | Cantidad | RAM por nodo |
| --- | --- | --- | ---: | ---: |
| Edificio central | `R1_HQ` | Router IOL de borde WAN. Conecta HQ con el ISP. | 1 | 512 GB |
| Edificio central | `R2_HQ` y `R3_HQ` | Routers IOL internos. Cada uno conecta con los switches multicapa de los edificios A y B. | 2 | 256 GB |
| Edificio A | `SW-MULTICAPA HQ (1)` | Switch IOL multicapa de distribución. Forma un par con el del edificio B. | 1 | 256 GB |
| Edificio A | `SW1-HQ` y `SW2-HQ` | Switches IOL de acceso. | 2 | 256 GB |
| Edificio A | `VPC1-HQ` y `VPC2-HQ` | Estaciones VPCS conectadas a `SW1-HQ` y `SW2-HQ`, respectivamente. | 2 | 256 GB |
| Edificio B | `SW-MULTICAPA HQ (2)` | Switch IOL multicapa de distribución. Forma un par con el del edificio A. | 1 | 256 GB |
| Edificio B | `SW3-HQ` | Switch IOL de acceso. | 1 | 256 GB |
| Edificio B | `VPC3-HQ` | Estación VPCS conectada a `SW3-HQ`. | 1 | 256 GB |

### 🏬 Santiago — 9 dispositivos

| Dispositivo(s) | Tipo y función | Cantidad | RAM por nodo |
| --- | --- | ---: | ---: |
| `R-SANTIAGO` | Router IOL de borde WAN. Conecta la sede con el ISP y con ambos switches multicapa locales. | 1 | 512 GB |
| `SW-MULTICAPA SANTIAGO (1)` y `SW-MULTICAPA SANTIAGO (2)` | Switches IOL multicapa de distribución. Dan servicio a los tres switches de acceso. | 2 | 256 GB |
| `SW SANTIAGO (1)`, `SW SANTIAGO (2)` y `SW SANTIAGO (3)` | Switches IOL de acceso. | 3 | 256 GB |
| `VPC1-STI`, `VPC2-STI` y `VPC3-STI` | Estaciones VPCS conectadas a los switches de acceso 1, 2 y 3, respectivamente. | 3 | 256 GB |

### 🏬 La Romana — 5 dispositivos

| Dispositivo(s) | Tipo y función | Cantidad | RAM por nodo |
| --- | --- | ---: | ---: |
| `R-ROMANA` | Router IOL de borde WAN. Conecta la sede con el ISP y enruta el tráfico entre las VLAN locales. | 1 | 512 GB |
| `SW-MULTICAPA ROMANA (1)` y `SW-MULTICAPA ROMANA (2)` | Switches IOL multicapa de distribución. Ambos tienen enlace hacia el switch de acceso de la sede. | 2 | 256 GB |
| `SW-ROMANA` | Switch IOL de acceso. | 1 | 256 GB |
| `VPC1-ROM` | Estación VPCS conectada a `SW-ROMANA`. | 1 | 256 GB |
