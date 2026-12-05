[⬅ Volver al README](./README.md)

## Diagrama lógico

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#211c19","primaryColor":"#3a2d25","primaryTextColor":"#fff3df","primaryBorderColor":"#cea679","lineColor":"#a78e79","edgeLabelBackground":"#44372e","textColor":"#fff1df","fontFamily":"Arial, sans-serif","fontSize":"17px"},"flowchart":{"curve":"stepAfter","nodeSpacing":40,"rankSpacing":80,"htmlLabels":false}}}%%
flowchart TB
    ISP(("☁ ISP"))
    R1["◈ R1-HQ · Borde"]
    R2["◈ R2-HQ"]
    R3["◈ R3-HQ"]
    D1["▣ DSW1-HQ · Multicapa · HSRP"]
    D2["▣ DSW2-HQ · Multicapa · HSRP"]
    S1["▤ SW1-HQ"]
    S2["▤ SW2-HQ"]
    S3["▤ SW3-HQ"]
    P1["▣ VPC1-HQ · Call center"]
    P2["▣ VPC2-HQ · Ventas"]
    P3["▣ VPC3-HQ · TI"]
    DHCP["▥ docker45 · DHCP"]
    DNS["▥ docker46 · DNS, web y correo"]
    AAA["▥ docker47 · RADIUS"]

    ISP ---|"WAN prevista · 132.0.0.0/29"| R1

    R1 ---|"e0/0 · 172.16.31.1/30 ↔ e0/2 · 172.16.31.2/30"| R2
    R1 ---|"e0/1 · 172.16.31.5/30 ↔ e0/2 · 172.16.31.6/30"| R3

    R1 ---|"e0/3 · 172.16.29.33/30 ↔ eth1 · 172.16.29.34/30"| DHCP
    R1 ---|"e1/0 · 172.16.29.37/30 ↔ eth1 · 172.16.29.38/30"| DNS
    R1 ---|"e1/1 · 172.16.29.41/30 ↔ eth1 · 172.16.29.42/30"| AAA

    R2 ---|"e0/0 · 172.16.31.9/30 ↔ e0/3 · 172.16.31.10/30"| D1
    R2 ---|"e0/1 · 172.16.31.13/30 ↔ e1/0 · 172.16.31.14/30"| D2
    R3 ---|"e1/0 · 172.16.31.17/30 ↔ e0/1 · 172.16.31.18/30"| D1
    R3 ---|"e0/0 · 172.16.31.21/30 ↔ e0/3 · 172.16.31.22/30"| D2

    D1 ===|"Port-channel LACP previsto · troncal 802.1Q · VLAN prev. 10,15,20,30,40,50,60,99,999"| D2

    D1 ---|"Troncal · VLAN prev. 10,99,999"| S1
    D2 ---|"Troncal · VLAN prev. 10,99,999"| S1
    D1 ---|"Troncal · VLAN prev. 20,99,999"| S2
    D2 ---|"Troncal · VLAN prev. 20,99,999"| S2
    D1 ---|"Troncal · VLAN prev. 50,99,999"| S3
    D2 ---|"Troncal · VLAN prev. 50,99,999"| S3

    S1 ---|"Acceso · VLAN 10"| P1
    S2 ---|"Acceso · VLAN 20"| P2
    S3 ---|"Acceso · VLAN 50"| P3

    classDef isp fill:#332720,stroke:#daa475,color:#fff0dc,stroke-width:3px;
    classDef router fill:#352b24,stroke:#e4bb85,color:#fff0d8,stroke-width:2px;
    classDef multi fill:#443128,stroke:#d49774,color:#fff0e0,stroke-width:3px;
    classDef acceso fill:#373028,stroke:#bea888,color:#fff3de,stroke-width:2px;
    classDef extremo fill:#292521,stroke:#998a7b,color:#f3e9db;
    class ISP isp;
    class R1,R2,R3 router;
    class D1,D2 multi;
    class S1,S2,S3 acceso;
    class P1,P2,P3,DHCP,DNS,AAA extremo;
```

**Lectura de los enlaces.** En cada enlace `/30`, la primera interfaz pertenece al equipo superior y la segunda al inferior. Por ejemplo, `R2-HQ e0/0` conecta directamente con `DSW1-HQ e0/3`.

**Troncales.** La VLAN 99 se usa para gestión y la 999 es la nativa. Las listas marcadas como *prev.* corresponden al diseño de los puestos representados.

**Puertos de usuario.** El diseño prevé Port Security, PortFast y BPDU Guard en los enlaces de SW1-HQ, SW2-HQ y SW3-HQ hacia las estaciones.
