[Topologia-general-HQ.md](https://github.com/user-attachments/files/35919153/Topologia-general-HQ.md)
# Topología general de HQ

**NLS · Santo Domingo** | Registro de configuración del 5 de diciembre de 2026

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#F7EAD7","primaryTextColor":"#34261D","primaryBorderColor":"#896446","lineColor":"#AF825D","edgeLabelBackground":"#F4E7D3","textColor":"#34261D","fontSize":"18px","fontFamily":"Arial, sans-serif"},"flowchart":{"curve":"linear","nodeSpacing":75,"rankSpacing":85,"padding":18,"htmlLabels":true}}}%%
flowchart TB
    DHCP["🗄️ SERVIDOR · docker45<br/><b>DHCP</b><br/>eth1 · 172.16.29.34/30"]
    DNS["🗄️ SERVIDOR · docker46<br/><b>DNS / web / correo</b><br/>eth1 · 172.16.29.38/30"]
    AAA["🗄️ SERVIDOR · docker47<br/><b>AAA / FreeRADIUS</b><br/>eth1 · 172.16.29.42/30"]

    R1["🌐 ROUTER<br/><b>R1_HQ</b><br/>Borde HQ · OSPF área 0"]
    R2["🌐 ROUTER<br/><b>R2_HQ</b><br/>Tránsito · OSPF área 0"]
    R3["🌐 ROUTER<br/><b>R3_HQ</b><br/>Tránsito · OSPF área 0"]

    D1["🔀 SWITCH MULTICAPA HQ (1)<br/><b>DSW1-HQ</b><br/>Gestión 172.16.29.66/26<br/>HSRP + Rapid PVST+"]
    D2["🔀 SWITCH MULTICAPA HQ (2)<br/><b>DSW2-HQ</b><br/>Gestión 172.16.29.67/26<br/>HSRP + Rapid PVST+"]

    A1["🔌 SWITCH DE ACCESO<br/><b>SW1-HQ</b><br/>Gestión 172.16.29.68/26<br/>e0/2 → VPC1 · acceso VLAN 10"]
    A2["🔌 SWITCH DE ACCESO<br/><b>SW2-HQ</b><br/>Gestión 172.16.29.69/26<br/>e0/2 → VPC2 · acceso VLAN 20"]
    A3["🔌 SWITCH DE ACCESO<br/><b>SW3-HQ</b><br/>Gestión 172.16.29.70/26<br/>e0/2 → VPC3 · acceso VLAN 50"]

    DHCP ---|"S1 · eth1 ↔ e0/3"| R1
    DNS ---|"S2 · eth1 ↔ e1/0"| R1
    AAA ---|"S3 · eth1 ↔ e1/1"| R1

    R1 ---|"L1 · 172.16.31.0/30"| R2
    R1 ---|"L2 · 172.16.31.4/30"| R3
    R2 ---|"L3"| D1
    R2 ---|"L4"| D2
    R3 ---|"L5"| D1
    R3 ---|"L6"| D2

    D1 ===|"Po1 · 2 enlaces LACP"| D2
    D1 ---|"T1"| A1
    D2 ---|"T2"| A1
    D1 ---|"T3"| A2
    D2 ---|"T4"| A2
    D1 ---|"T5"| A3
    D2 ---|"T6"| A3

    classDef servidor fill:#F5E9D7,stroke:#AE8659,color:#382A1F,stroke-width:2px;
    classDef router fill:#694936,stroke:#D3AB82,color:#FFF5E6,stroke-width:2px;
    classDef multicapa fill:#53372B,stroke:#CF997B,color:#FFF4E3,stroke-width:3px;
    classDef acceso fill:#EAD5B7,stroke:#A97E53,color:#36281E,stroke-width:2px;
    class DHCP,DNS,AAA servidor;
    class R1,R2,R3 router;
    class D1,D2 multicapa;
    class A1,A2,A3 acceso;

    linkStyle 0,1,2 stroke:#C09967,stroke-width:2.5px,color:#392B22;
    linkStyle 3,4,5,6,7,8 stroke:#AB7552,stroke-width:2.5px,color:#392B22;
    linkStyle 9 stroke:#C67755,stroke-width:5px,color:#392B22;
    linkStyle 10,11,12,13,14,15 stroke:#B29374,stroke-width:2px,color:#392B22;
```

**S1–S3** · Enlaces /30 de los servidores a R1_HQ.  
**L1–L6** · Enlaces enrutados /30 del núcleo.  
**Po1** · Port-channel de dos enlaces con LACP entre los switches multicapa.  
**T1–T6** · Troncales 802.1Q entre distribución y acceso.

Los cruces de líneas sin punto representan enlaces independientes. El diagrama recoge la configuración documentada.
