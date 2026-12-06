# Topología lógica multisede de NLS

## Sedes y proveedor de Internet

```mermaid
block-beta
    columns 5
    space:2 rom["La Romana · R-ROMANA"] space:2
    space:5
    hq["Santo Domingo · R1_HQ"] space isp(("ISP")) space sti["Santiago · R-SANTIAGO"]
    rom -- "132.0.0.12/30" --> isp
    hq -- "132.0.0.0/30" --> isp
    sti -- "132.0.0.8/30" --> isp
    style isp fill:#69472f,color:#ffffff,stroke:#583b29
    classDef default fill:#f3e4cd,stroke:#896443,color:#39291f,stroke-width:2px
```

Las flechas del esquema general identifican el enlace de cada sede con el ISP. Los tres enlaces admiten tráfico en ambos sentidos.

## La Romana

```mermaid
flowchart TB
    n0["🌐 R-ROMANA"]
    n1["🔀 DSW1-ROM"]
    n2["🔀 DSW2-ROM"]
    n3["🔀 SW-ROMANA"]
    n4["🖥️ VPC1-ROM"]
    n5["🖥️ VPC2-ROM"]
    n6["🖥️ VPC3-ROM"]
    n0 ---|"R1 · e0/0 ↔ e0/3"| n1
    n0 ---|"R2 · e0/1 ↔ e0/3"| n2
    n1 ---|"T1 · troncal"| n3
    n2 ---|"T2 · troncal"| n3
    n1 ---|"Po1 · LACP · 3 enlaces"| n2
    n3 ---|"e0/2 · VLAN 10"| n4
    n3 ---|"e0/3 · VLAN 20"| n5
    n3 ---|"e1/0 · VLAN 30"| n6
    classDef default fill:#f3e4cd,stroke:#896443,color:#39291f,stroke-width:2px
```

<details>
<summary>Interfaces, direcciones IP y VLAN permitidas</summary>

### Enlaces de capa 3

| Enlace | Router | Switch multicapa |
| --- | --- | --- |
| R1 | R-ROMANA · e0/0 · `172.16.65.177/30` | DSW1-ROM · e0/3 · `172.16.65.178/30` |
| R2 | R-ROMANA · e0/1 · `172.16.65.181/30` | DSW2-ROM · e0/3 · `172.16.65.182/30` |

### Troncales

| Enlace | Switch de acceso | Switch multicapa | VLAN permitidas en ambos extremos |
| --- | --- | --- | --- |
| T1 | SW-ROMANA · e0/1 | DSW1-ROM · e0/0 | 10,20,30,99,999 |
| T2 | SW-ROMANA · e0/0 | DSW2-ROM · e0/0 | 10,20,30,99,999 |

**Po1 (LACP)** une los dos switches multicapa mediante e1/1, e1/2 y e1/3 en ambos equipos. VLAN nativa 999.

</details>

## Santo Domingo

```mermaid
flowchart TB
    n0["🌐 R1_HQ"]
    n1["🌐 R2_HQ"]
    n2["🌐 R3_HQ"]
    n3["🔀 DSW1-HQ"]
    n4["🔀 DSW2-HQ"]
    n5["🗄️ DHCP"]
    n6["🗄️ DNS, web y correo"]
    n7["🗄️ AAA / FreeRADIUS"]
    n8["🔀 SW1-HQ"]
    n9["🔀 SW2-HQ"]
    n10["🔀 SW3-HQ"]
    n11["🖥️ VPC1-HQ"]
    n12["🖥️ VPC2-HQ"]
    n13["🖥️ VPC3-HQ"]
    n0 ---|"L1 · e0/0 ↔ e0/2"| n1
    n0 ---|"L2 · e0/1 ↔ e0/2"| n2
    n1 ---|"L3 · e0/0 ↔ e0/3"| n3
    n1 ---|"L4 · e0/1 ↔ e1/0"| n4
    n2 ---|"L5 · e1/0 ↔ e0/1"| n3
    n2 ---|"L6 · e0/0 ↔ e0/3"| n4
    n0 ---|"H1 · e0/3 ↔ eth1 · 172.16.29.34/30"| n5
    n0 ---|"H2 · e1/0 ↔ eth1 · 172.16.29.38/30"| n6
    n0 ---|"H3 · e1/1 ↔ eth1 · 172.16.29.42/30"| n7
    n3 ---|"T1 · troncal"| n8
    n4 ---|"T2 · troncal"| n8
    n3 ---|"T3 · troncal"| n9
    n4 ---|"T4 · troncal"| n9
    n3 ---|"T5 · troncal"| n10
    n4 ---|"T6 · troncal"| n10
    n3 ---|"Po1 · LACP · 2 enlaces"| n4
    n8 ---|"e0/2 · VLAN 10"| n11
    n9 ---|"e0/2 · VLAN 20"| n12
    n10 ---|"e0/2 · VLAN 50"| n13
    classDef default fill:#f3e4cd,stroke:#896443,color:#39291f,stroke-width:2px
```

<details>
<summary>Interfaces, direcciones IP y VLAN permitidas</summary>

### Enlaces de capa 3

| Enlace | Extremo A | Extremo B |
| --- | --- | --- |
| L1 | R1_HQ · e0/0 · `172.16.31.1/30` | R2_HQ · e0/2 · `172.16.31.2/30` |
| L2 | R1_HQ · e0/1 · `172.16.31.5/30` | R3_HQ · e0/2 · `172.16.31.6/30` |
| L3 | R2_HQ · e0/0 · `172.16.31.9/30` | DSW1-HQ · e0/3 · `172.16.31.10/30` |
| L4 | R2_HQ · e0/1 · `172.16.31.13/30` | DSW2-HQ · e1/0 · `172.16.31.14/30` |
| L5 | R3_HQ · e1/0 · `172.16.31.17/30` | DSW1-HQ · e0/1 · `172.16.31.18/30` |
| L6 | R3_HQ · e0/0 · `172.16.31.21/30` | DSW2-HQ · e0/3 · `172.16.31.22/30` |
| H1 | R1_HQ · e0/3 · `172.16.29.33/30` | DHCP · eth1 · `172.16.29.34/30` |
| H2 | R1_HQ · e1/0 · `172.16.29.37/30` | DNS, web y correo · eth1 · `172.16.29.38/30` |
| H3 | R1_HQ · e1/1 · `172.16.29.41/30` | AAA / FreeRADIUS · eth1 · `172.16.29.42/30` |

### Troncales

| Enlace | Switch de acceso | Switch multicapa | VLAN permitidas en ambos extremos |
| --- | --- | --- | --- |
| T1 | SW1-HQ · e0/0 | DSW1-HQ · e2/0 | 10,15,20,30,40,50,60,99,999 |
| T2 | SW1-HQ · e0/1 | DSW2-HQ · e2/3 | 10,15,20,30,40,50,60,99,999 |
| T3 | SW2-HQ · e0/0 | DSW1-HQ · e0/0 | 10,15,20,30,40,50,60,99,999 |
| T4 | SW2-HQ · e0/1 | DSW2-HQ · e2/2 | 10,15,20,30,40,50,60,99,999 |
| T5 | SW3-HQ · e0/1 | DSW1-HQ · e0/2 | 10,15,20,30,40,50,60,99,999 |
| T6 | SW3-HQ · e0/0 | DSW2-HQ · e0/0 | 10,15,20,30,40,50,60,99,999 |

**Po1 (LACP)** une los dos switches multicapa mediante e1/1 y e1/2 en ambos equipos. VLAN nativa 999.

</details>

## Santiago

```mermaid
flowchart TB
    n0["🌐 R-SANTIAGO"]
    n1["🔀 SW-MULTICAPA-STI-1"]
    n2["🔀 SW-MULTICAPA-STI-2"]
    n3["🔀 SW-STI-1"]
    n4["🔀 SW-STI-2"]
    n5["🔀 SW-STI-3"]
    n6["🖥️ VPC1-STI"]
    n7["🖥️ VPC2-STI"]
    n8["🖥️ VPC3-STI"]
    n0 ---|"S1 · e0/0 ↔ e0/3"| n1
    n0 ---|"S2 · e0/1 ↔ e0/3"| n2
    n1 ---|"T1 · troncal"| n3
    n2 ---|"T2 · troncal"| n3
    n1 ---|"T3 · troncal"| n4
    n2 ---|"T4 · troncal"| n4
    n1 ---|"T5 · troncal"| n5
    n2 ---|"T6 · troncal"| n5
    n1 ---|"Po1 · LACP · 2 enlaces"| n2
    n3 ---|"e0/2 · VLAN 10"| n6
    n4 ---|"e0/2 · VLAN 20"| n7
    n5 ---|"e0/2 · VLAN 40"| n8
    classDef default fill:#f3e4cd,stroke:#896443,color:#39291f,stroke-width:2px
```

<details>
<summary>Interfaces, direcciones IP y VLAN permitidas</summary>

### Enlaces de capa 3

| Enlace | Router | Switch multicapa |
| --- | --- | --- |
| S1 | R-SANTIAGO · e0/0 · `172.16.47.33/30` | SW-MULTICAPA-STI-1 · e0/3 · `172.16.47.34/30` |
| S2 | R-SANTIAGO · e0/1 · `172.16.47.37/30` | SW-MULTICAPA-STI-2 · e0/3 · `172.16.47.38/30` |

### Troncales

| Enlace | Switch de acceso | Switch multicapa | VLAN permitidas en ambos extremos |
| --- | --- | --- | --- |
| T1 | SW-STI-1 · e0/0 | SW-MULTICAPA-STI-1 · e0/0 | 10,99,999 |
| T2 | SW-STI-1 · e0/1 | SW-MULTICAPA-STI-2 · e0/1 | 10,99,999 |
| T3 | SW-STI-2 · e0/0 | SW-MULTICAPA-STI-1 · e0/1 | 20,99,999 |
| T4 | SW-STI-2 · e0/1 | SW-MULTICAPA-STI-2 · e0/0 | 20,99,999 |
| T5 | SW-STI-3 · e0/1 | SW-MULTICAPA-STI-1 · e0/2 | 40,99,999 |
| T6 | SW-STI-3 · e0/0 | SW-MULTICAPA-STI-2 · e0/2 | 40,99,999 |

**Po1 (LACP)** une los dos switches multicapa mediante e1/1 y e1/2 en ambos equipos. VLAN nativa 999.

</details>

## Borde WAN

| Sede | Router de sede | ISP |
| --- | --- | --- |
| Santo Domingo | R1_HQ · e0/2 · `132.0.0.2/30` | ISP · e0/0 · `132.0.0.1/30` |
| Santiago | R-SANTIAGO · e0/2 · `132.0.0.10/30` | ISP · e0/1 · `132.0.0.9/30` |
| La Romana | R-ROMANA · e0/2 · `132.0.0.14/30` | ISP · e0/2 · `132.0.0.13/30` |

## Túneles GRE sobre IPsec

| Interfaz lógica | Santo Domingo | Sucursal |
| --- | --- | --- |
| Tunnel0 | R1_HQ · Tunnel0 · `172.16.255.1/30` | R-SANTIAGO · Tunnel0 · `172.16.255.2/30` |
| Tunnel1 | R1_HQ · Tunnel1 · `172.16.255.5/30` | R-ROMANA · Tunnel1 · `172.16.255.6/30` |

## Fuentes

La distribución física procede de las capturas de PNETLab. El direccionamiento de HQ procede del registro del 5 de diciembre de 2026. Para el ISP, las sucursales y los túneles se utilizó la base reconstruida por el equipo. El esquema documenta esa configuración y no acredita el estado operativo en vivo.
