# Topología general de HQ

**NLS / HQ · Santo Domingo**  
Registro de configuración · 05 dic 2026

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#E6DCCD","primaryTextColor":"#38291D","primaryBorderColor":"#9A8975","lineColor":"#886F55","edgeLabelBackground":"#F5ECDD","textColor":"#38291D"}}}%%
block-beta
  columns 7
  S1["SERVIDOR · docker45<br/>DHCP<br/>eth1 172.16.29.34/30"]:2 space S2["SERVIDOR · docker46<br/>DNS / web / correo<br/>eth1 172.16.29.38/30"] space S3["SERVIDOR · docker47<br/>AAA / FreeRADIUS<br/>eth1 172.16.29.42/30"]:2
  space:7
  space:3 R1["ROUTER<br/>R1_HQ<br/>Borde HQ · OSPF área 0"] space:3
  space:7
  space R2["ROUTER<br/>R2_HQ<br/>Tránsito · OSPF área 0"]:2 space R3["ROUTER<br/>R3_HQ<br/>Tránsito · OSPF área 0"]:2 space
  space:7
  space D1["SW MULTICAPA HQ (1)<br/>DSW1-HQ<br/>Gestión 172.16.29.66/26<br/>HSRP + Rapid PVST+"]:2 space D2["SW MULTICAPA HQ (2)<br/>DSW2-HQ<br/>Gestión 172.16.29.67/26<br/>HSRP + Rapid PVST+"]:2 space
  space:7
  A1["SWITCH DE ACCESO<br/>SW1-HQ<br/>Gestión 172.16.29.68/26<br/>e0/2 → VPC1 · acceso VLAN 10"]:2 space A2["SWITCH DE ACCESO<br/>SW2-HQ<br/>Gestión 172.16.29.69/26<br/>e0/2 → VPC2 · acceso VLAN 20"] space A3["SWITCH DE ACCESO<br/>SW3-HQ<br/>Gestión 172.16.29.70/26<br/>e0/2 → VPC3 · acceso VLAN 50"]:2

  S1 -- "S1 · e0/3 ↔ eth1" --> R1
  S2 -- "S2 · e1/0" --> R1
  S3 -- "S3 · e1/1 ↔ eth1" --> R1
  R1 -- "L1 · 172.16.31.0/30" --> R2
  R1 -- "L2 · 172.16.31.4/30" --> R3
  R2 -- "L3" --> D1
  R2 -- "L4" --> D2
  R3 -- "L5" --> D1
  R3 -- "L6" --> D2
  D1 -- "Po1 · 2 enlaces LACP" --> D2
  D1 -- "T1" --> A1
  D2 -- "T2" --> A1
  D1 -- "T3" --> A2
  D2 -- "T4" --> A2
  D1 -- "T5" --> A3
  D2 -- "T6" --> A3

  classDef equipo fill:#E6DCCD,stroke:#9A8975,color:#38291D,stroke-width:1px
  class S1,S2,S3,R1,R2,R3,D1,D2,A1,A2,A3 equipo
```

**S1–S3** · Enlaces /30 a servidores. **L1–L6** · Enlaces enrutados /30. **Po1** · Port-channel con LACP. **T1–T6** · Troncales 802.1Q.
