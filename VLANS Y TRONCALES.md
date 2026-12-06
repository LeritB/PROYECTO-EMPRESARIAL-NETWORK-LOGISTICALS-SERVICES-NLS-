# 🏷️ VLAN, VTP y enlaces troncales

[⬅️ Volver al README](../README.md)

Cada sede reutiliza identificadores de VLAN en subredes propias. Por ejemplo, la VLAN 10 corresponde al call center en Santo Domingo y Santiago, y a la oficina general en La Romana.

## Santo Domingo · HQ

```mermaid
block-beta
    columns 3
    block:lan:3
        columns 2
        title["Santo Domingo · HQ · VLAN locales"]:2
        v10["10 · Call center"]
        v15["15 · Voz"]
        v20["20 · Ventas"]
        v30["30 · Administración"]
        v40["40 · Gerencia y RR. HH."]
        v50["50 · TI"]
        v60["60 · Servicios"]
        v99["99 · Gestión"]
        v666["666 · Estacionamiento"]
        v999["999 · Nativa"]
    end
    space:3
    r["R1_HQ"] space isp(("ISP"))
    r -- "132.0.0.0/30" --> isp
    classDef default fill:#f5e7d1,stroke:#8b684a,color:#38291e
    style lan fill:#ead7ba,stroke:#8b684a
    style title fill:#745139,stroke:#745139,color:#ffffff
    style isp fill:#745139,stroke:#65442d,color:#ffffff
```

### VLAN y direccionamiento

| VLAN | Nombre | Subred | Gateway HSRP |
| --- | --- | --- | --- |
| 10 | Call center | `172.16.8.0/21` | `172.16.8.1` |
| 15 | Voz | `172.16.16.0/21` | `172.16.16.1` |
| 20 | Ventas | `172.16.4.0/22` | `172.16.4.1` |
| 30 | Administración | `172.16.24.0/23` | `172.16.24.1` |
| 40 | Gerencia y RR. HH. | `172.16.26.0/23` | `172.16.26.1` |
| 50 | TI | `172.16.28.0/24` | `172.16.28.1` |
| 60 | Servicios | `172.16.29.0/27` | `172.16.29.1` |
| 99 | Gestión | `172.16.29.64/26` | `172.16.29.65` |
| 666 | Estacionamiento | Sin IP | — |
| 999 | Nativa | Sin IP | — |

### Dominios VTP

| Switches | Modo VTP | Dominio | Versión | VLAN locales |
| --- | --- | --- | --- | --- |
| DSW1-HQ · DSW2-HQ | Transparente | Sin especificar | Sin especificar | 10,15,20,30,40,50,60,99,666,999 |
| SW1-HQ · SW2-HQ · SW3-HQ | Transparente | Sin especificar | Sin especificar | 10,15,20,30,40,50,60,99,666,999 |

### 🔌 Mapa de puertos

#### Troncales 802.1Q

| Switch | Puerto | Destino y puerto | VLAN permitidas en origen | VLAN permitidas en destino |
| --- | --- | --- | --- | --- |
| SW1-HQ | e0/0 | DSW1-HQ · e2/0 | 10,15,20,30,40,50,60,99,999 | 10,15,20,30,40,50,60,99,999 |
| SW1-HQ | e0/1 | DSW2-HQ · e2/3 | 10,15,20,30,40,50,60,99,999 | 10,15,20,30,40,50,60,99,999 |
| SW2-HQ | e0/0 | DSW1-HQ · e0/0 | 10,15,20,30,40,50,60,99,999 | 10,15,20,30,40,50,60,99,999 |
| SW2-HQ | e0/1 | DSW2-HQ · e2/2 | 10,15,20,30,40,50,60,99,999 | 10,15,20,30,40,50,60,99,999 |
| SW3-HQ | e0/1 | DSW1-HQ · e0/2 | 10,15,20,30,40,50,60,99,999 | 10,15,20,30,40,50,60,99,999 |
| SW3-HQ | e0/0 | DSW2-HQ · e0/0 | 10,15,20,30,40,50,60,99,999 | 10,15,20,30,40,50,60,99,999 |
| DSW1-HQ | Po1 · e1/1–e1/2 | DSW2-HQ · Po1 · e1/1–e1/2 | 10,15,20,30,40,50,60,99,999 | 10,15,20,30,40,50,60,99,999 |

La VLAN nativa es la **999**. Los dos switches multicapa agrupan los enlaces físicos de **Po1** con LACP.

#### Puertos de acceso

| Switch | Puerto | Equipo | VLAN | Protección |
| --- | --- | --- | --- | --- |
| SW1-HQ | e0/2 | VPC1-HQ | 10 · Call center | PortFast · BPDU Guard · Port Security |
| SW2-HQ | e0/2 | VPC2-HQ | 20 · Ventas | PortFast · BPDU Guard · Port Security |
| SW3-HQ | e0/2 | VPC3-HQ | 50 · TI | PortFast · BPDU Guard · Port Security |

## Santiago

```mermaid
block-beta
    columns 3
    block:lan:3
        columns 2
        title["Santiago · VLAN locales"]:2
        v10["10 · Call center"]
        v15["15 · Voz"]
        v20["20 · Ventas"]
        v30["30 · Administración"]
        v40["40 · TI"]
        v99["99 · Gestión"]
        v666["666 · Estacionamiento"]
        v999["999 · Nativa"]
    end
    space:3
    r["R-SANTIAGO"] space isp(("ISP"))
    r -- "132.0.0.8/30" --> isp
    classDef default fill:#f5e7d1,stroke:#8b684a,color:#38291e
    style lan fill:#ead7ba,stroke:#8b684a
    style title fill:#745139,stroke:#745139,color:#ffffff
    style isp fill:#745139,stroke:#65442d,color:#ffffff
```

### VLAN y direccionamiento

| VLAN | Nombre | Subred | Gateway HSRP |
| --- | --- | --- | --- |
| 10 | Call center | `172.16.32.0/22` | `172.16.32.1` |
| 15 | Voz | `172.16.36.0/22` | `172.16.36.1` |
| 20 | Ventas | `172.16.40.0/22` | `172.16.40.1` |
| 30 | Administración | `172.16.44.0/23` | `172.16.44.1` |
| 40 | TI | `172.16.46.0/24` | `172.16.46.1` |
| 99 | Gestión | `172.16.47.0/27` | `172.16.47.1` |
| 666 | Estacionamiento | Sin IP | — |
| 999 | Nativa | Sin IP | — |

### Dominios VTP

| Switches | Modo VTP | Dominio | Versión | VLAN locales |
| --- | --- | --- | --- | --- |
| SW-MULTICAPA-STI-1 · SW-MULTICAPA-STI-2 | Transparente | Sin especificar | Sin especificar | 10,15,20,30,40,99,666,999 |
| SW-STI-1 · SW-STI-2 · SW-STI-3 | Transparente | Sin especificar | Sin especificar | 10,15,20,30,40,99,666,999 |

### 🔌 Mapa de puertos

#### Troncales 802.1Q

| Switch | Puerto | Destino y puerto | VLAN permitidas en origen | VLAN permitidas en destino |
| --- | --- | --- | --- | --- |
| SW-STI-1 | e0/0 | SW-MULTICAPA-STI-1 · e0/0 | 10,99,999 | 10,15,20,30,40,99,999 |
| SW-STI-1 | e0/1 | SW-MULTICAPA-STI-2 · e0/1 | 10,99,999 | 10,15,20,30,40,99,999 |
| SW-STI-2 | e0/0 | SW-MULTICAPA-STI-1 · e0/1 | 20,99,999 | 10,15,20,30,40,99,999 |
| SW-STI-2 | e0/1 | SW-MULTICAPA-STI-2 · e0/0 | 20,99,999 | 10,15,20,30,40,99,999 |
| SW-STI-3 | e0/1 | SW-MULTICAPA-STI-1 · e0/2 | 40,99,999 | 10,15,20,30,40,99,999 |
| SW-STI-3 | e0/0 | SW-MULTICAPA-STI-2 · e0/2 | 40,99,999 | 10,15,20,30,40,99,999 |
| SW-MULTICAPA-STI-1 | Po1 · e1/1–e1/2 | SW-MULTICAPA-STI-2 · Po1 · e1/1–e1/2 | 10,15,20,30,40,99,999 | 10,15,20,30,40,99,999 |

La VLAN nativa es la **999**. Los dos switches multicapa agrupan los enlaces físicos de **Po1** con LACP.

En Santiago, cada switch de acceso permite su VLAN de usuarios, gestión (99) y nativa (999). Por cada troncal solo pasan las VLAN permitidas en ambos extremos.

#### Puertos de acceso

| Switch | Puerto | Equipo | VLAN | Protección |
| --- | --- | --- | --- | --- |
| SW-STI-1 | e0/2 | VPC1-STI | 10 · Call center | PortFast · BPDU Guard · Port Security |
| SW-STI-2 | e0/2 | VPC2-STI | 20 · Ventas | PortFast · BPDU Guard · Port Security |
| SW-STI-3 | e0/2 | VPC3-STI | 40 · TI | PortFast · BPDU Guard · Port Security |

## La Romana

```mermaid
block-beta
    columns 3
    block:lan:3
        columns 2
        title["La Romana · VLAN locales"]:2
        v10["10 · Oficina general"]
        v20["20 · Ventas"]
        v30["30 · TI"]
        v99["99 · Gestión"]
        v666["666 · Estacionamiento"]
        v999["999 · Nativa"]
    end
    space:3
    r["R-ROMANA"] space isp(("ISP"))
    r -- "132.0.0.12/30" --> isp
    classDef default fill:#f5e7d1,stroke:#8b684a,color:#38291e
    style lan fill:#ead7ba,stroke:#8b684a
    style title fill:#745139,stroke:#745139,color:#ffffff
    style isp fill:#745139,stroke:#65442d,color:#ffffff
```

### VLAN y direccionamiento

| VLAN | Nombre | Subred | Gateway HSRP |
| --- | --- | --- | --- |
| 10 | Oficina general | `172.16.64.0/24` | `172.16.64.1` |
| 20 | Ventas | `172.16.65.0/25` | `172.16.65.1` |
| 30 | TI | `172.16.65.128/27` | `172.16.65.129` |
| 99 | Gestión | `172.16.65.160/28` | `172.16.65.161` |
| 666 | Estacionamiento | Sin IP | — |
| 999 | Nativa | Sin IP | — |

### Dominios VTP

| Switches | Modo VTP | Dominio | Versión | VLAN locales |
| --- | --- | --- | --- | --- |
| DSW1-ROM · DSW2-ROM | Transparente | Sin especificar | Sin especificar | 10,20,30,99,666,999 |
| SW-ROMANA | Transparente | Sin especificar | Sin especificar | 10,20,30,99,666,999 |

### 🔌 Mapa de puertos

#### Troncales 802.1Q

| Switch | Puerto | Destino y puerto | VLAN permitidas en origen | VLAN permitidas en destino |
| --- | --- | --- | --- | --- |
| SW-ROMANA | e0/1 | DSW1-ROM · e0/0 | 10,20,30,99,999 | 10,20,30,99,999 |
| SW-ROMANA | e0/0 | DSW2-ROM · e0/0 | 10,20,30,99,999 | 10,20,30,99,999 |
| DSW1-ROM | Po1 · e1/1–e1/3 | DSW2-ROM · Po1 · e1/1–e1/3 | 10,20,30,99,999 | 10,20,30,99,999 |

La VLAN nativa es la **999**. Los dos switches multicapa agrupan los enlaces físicos de **Po1** con LACP.

#### Puertos de acceso

| Switch | Puerto | Equipo | VLAN | Protección |
| --- | --- | --- | --- | --- |
| SW-ROMANA | e0/2 | VPC1-ROM | 10 · Oficina general | PortFast · BPDU Guard · Port Security |
| SW-ROMANA | e0/3 | VPC2-ROM | 20 · Ventas | PortFast · BPDU Guard · Port Security |
| SW-ROMANA | e1/0 | VPC3-ROM | 30 · TI | PortFast · BPDU Guard · Port Security |

## Notas de configuración

En las tres sedes, los switches administran sus VLAN localmente mediante `vtp mode transparent`. En los nueve puertos de usuario documentados, Port Security admite una MAC, usa aprendizaje `sticky` y aplica `restrict` en caso de infracción.

En HQ, la **VLAN 60** tiene su propia subred de servicios. Los tres servidores del laboratorio (DHCP, DNS/web/correo y AAA) se conectan directamente a R1_HQ mediante enlaces /30 dedicados.

📎 [Configuraciones por sede y dispositivo](../CONFIGS/)
