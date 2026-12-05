[⬅ Volver al README](./README.md)

## Diagrama lógico de Santo Domingo HQ

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#362c26","primaryTextColor":"#fff1da","primaryBorderColor":"#d4ad81","lineColor":"#ae8b69","edgeLabelBackground":"#44382e","textColor":"#fff2df","fontFamily":"Arial, sans-serif","fontSize":"20px"},"flowchart":{"curve":"stepAfter","nodeSpacing":95,"rankSpacing":115,"padding":20,"htmlLabels":true}}}%%
flowchart TB
    ISP(("☁️ ISP"))
    R1(["🌐 R1-HQ<br/>Router de borde"])
    R2(["🌐 R2-HQ<br/>Router interno"])
    R3(["🌐 R3-HQ<br/>Router interno"])
    D1[["🔀 DSW1-HQ<br/>Multicapa · HSRP"]]
    D2[["🔀 DSW2-HQ<br/>Multicapa · HSRP"]]
    DHCP["🗄️ docker45<br/>DHCP"]
    DNS["🗄️ docker46<br/>DNS · web · correo"]
    AAA["🗄️ docker47<br/>AAA · FreeRADIUS"]
    S1["🔌 SW1-HQ<br/>Switch de acceso"]
    P1["🖥️ VPC1-HQ<br/>Call center"]
    S2["🔌 SW2-HQ<br/>Switch de acceso"]
    P2["🖥️ VPC2-HQ<br/>Ventas"]
    S3["🔌 SW3-HQ<br/>Switch de acceso"]
    P3["🖥️ VPC3-HQ<br/>TI"]

    ISP ---|"WAN prevista · 132.0.0.0/29<br/>ISP .1 ↔ R1 .2"| R1
    R1 ---|"R1 e0/0 · 172.16.31.1/30<br/>R2 e0/2 · 172.16.31.2/30"| R2
    R1 ---|"R1 e0/1 · 172.16.31.5/30<br/>R3 e0/2 · 172.16.31.6/30"| R3
    R1 ---|"R1 e0/3 · 172.16.29.33/30<br/>docker45 eth1 · 172.16.29.34/30"| DHCP
    R1 ---|"R1 e1/0 · 172.16.29.37/30<br/>docker46 eth1 · 172.16.29.38/30"| DNS
    R1 ---|"R1 e1/1 · 172.16.29.41/30<br/>docker47 eth1 · 172.16.29.42/30"| AAA
    R2 ---|"R2 e0/0 · 172.16.31.9/30<br/>DSW1 e0/3 · 172.16.31.10/30"| D1
    R2 ---|"R2 e0/1 · 172.16.31.13/30<br/>DSW2 e1/0 · 172.16.31.14/30"| D2
    R3 ---|"R3 e1/0 · 172.16.31.17/30<br/>DSW1 e0/1 · 172.16.31.18/30"| D1
    R3 ---|"R3 e0/0 · 172.16.31.21/30<br/>DSW2 e0/3 · 172.16.31.22/30"| D2
    D1 ===|"Port-channel · LACP previsto<br/>VLAN previstas: 10, 15, 20, 30, 40,<br/>50, 60, 99 y 999"| D2
    D1 ---|"Troncal 802.1Q<br/>VLAN previstas: 10, 99, 999"| S1
    D2 ---|"Troncal 802.1Q<br/>VLAN previstas: 10, 99, 999"| S1
    S1 ---|"Acceso · VLAN 10"| P1
    D1 ---|"Troncal 802.1Q<br/>VLAN previstas: 20, 99, 999"| S2
    D2 ---|"Troncal 802.1Q<br/>VLAN previstas: 20, 99, 999"| S2
    S2 ---|"Acceso · VLAN 20"| P2
    D1 ---|"Troncal 802.1Q<br/>VLAN previstas: 50, 99, 999"| S3
    D2 ---|"Troncal 802.1Q<br/>VLAN previstas: 50, 99, 999"| S3
    S3 ---|"Acceso · VLAN 50"| P3

    classDef router fill:#3c2c21,stroke:#e1ab73,color:#fff1da,stroke-width:3px;
    classDef multi fill:#422f29,stroke:#d49982,color:#ffebdf,stroke-width:3px;
    classDef acceso fill:#393126,stroke:#d6bb8f,color:#fff2da,stroke-width:2px;
    classDef terminal fill:#302c28,stroke:#ab9986,color:#fff4e4;
    class ISP,R1,R2,R3 router;
    class D1,D2 multi;
    class S1,S2,S3 acceso;
    class DHCP,DNS,AAA,P1,P2,P3 terminal;
```

**Troncales.** La VLAN 99 se usa para gestión y la 999 es la nativa. Las listas permitidas y el enlace LACP aparecen como previstos. Queda por verificar en los switches qué puertos físicos participan y qué VLAN permite cada troncal.

**Puertos de acceso.** El diseño contempla Port Security, PortFast y BPDU Guard en los enlaces hacia las estaciones.
