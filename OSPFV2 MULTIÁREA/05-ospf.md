# 06 · OSPFv2 multiárea

[← Volver al README](../README.md)

El proceso OSPF 1 utiliza el área 0 en el núcleo de HQ y en ambos túneles, el área 1 en Santiago y el área 2 en La Romana. Los enlaces públicos quedan fuera del proceso. En Santiago y La Romana se configura autenticación por resumen de mensaje para el área local. Los túneles también tienen autenticación OSPF.

| Equipo | Router ID | Interfaces habilitadas para vecinos |
| --- | --- | --- |
| R-SANTIAGO | 2.2.2.1 | Ethernet0/0, Ethernet0/1, Tunnel0 |
| SW-MULTICAPA-STI-1 | 2.2.2.2 | Ethernet0/3 |
| SW-MULTICAPA-STI-2 | 2.2.2.3 | Ethernet0/3 |
| R-ROMANA | 3.3.3.1 | Ethernet0/0, Ethernet0/1, Tunnel1 |
| DSW1-ROM | 3.3.3.2 | Ethernet0/3 |
| DSW2-ROM | 3.3.3.3 | Ethernet0/3 |
| R1_HQ | 1.1.1.1 | Ethernet0/0, Ethernet0/1, Tunnel0, Tunnel1 |
| R2_HQ | 1.1.1.2 | Ethernet0/0, Ethernet0/1, Ethernet0/2 |
| R3_HQ | 1.1.1.3 | Ethernet0/0, Ethernet0/2, Ethernet1/0 |
| DSW1-HQ | 1.1.1.4 | Ethernet0/1, Ethernet0/3 |
| DSW2-HQ | 1.1.1.5 | Ethernet0/3, Ethernet1/0 |

Con **passive-interface default**, las demás interfaces participantes pueden anunciar su red sin formar vecinos. Se esperan adyacencias de R1_HQ con R2_HQ y R3_HQ, de cada router interno con los dos multicapa de HQ, de cada borde de sucursal con sus dos multicapa y de HQ con cada sucursal por el túnel correspondiente.

**Ruta por defecto.** R1_HQ tiene una ruta estática hacia 132.0.0.1. Su proceso OSPF carece de `default-information originate`; el anuncio solicitado queda pendiente.

## Comprobación en PNETLab

```text
show ip ospf neighbor
show ip ospf interface brief
show ip route ospf
show ip ospf database external 0.0.0.0
```

Confirmar vecinos FULL y buscar el anuncio externo de la ruta por defecto.

[Consultar los running-configs por sede](../RUNNINGS%20CONFIGS/)
