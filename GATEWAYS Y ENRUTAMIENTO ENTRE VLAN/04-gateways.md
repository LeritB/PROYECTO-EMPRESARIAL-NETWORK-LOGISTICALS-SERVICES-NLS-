# 05 · Gateways y enrutamiento entre VLAN

[← Volver al README](../README.md)

Los dos switches multicapa de **cada sede**, incluida La Romana, disponen de interfaces VLAN (SVI). Los clientes utilizan la IP virtual HSRP como gateway. Los multicapa enrutan entre VLAN y los routers de borde enlazan con la WAN. La última columna identifica el activo preferido por prioridad.

| Sede | VLAN | IP virtual | IP multicapa 1 | IP multicapa 2 | Activo preferido |
| --- | --- | --- | --- | --- | --- |
| Santo Domingo | 10 | 172.16.8.1 | 172.16.8.2 | 172.16.8.3 | DSW1-HQ |
| Santo Domingo | 15 | 172.16.16.1 | 172.16.16.2 | 172.16.16.3 | DSW2-HQ |
| Santo Domingo | 20 | 172.16.4.1 | 172.16.4.2 | 172.16.4.3 | DSW2-HQ |
| Santo Domingo | 30 | 172.16.24.1 | 172.16.24.2 | 172.16.24.3 | DSW1-HQ |
| Santo Domingo | 40 | 172.16.26.1 | 172.16.26.2 | 172.16.26.3 | DSW2-HQ |
| Santo Domingo | 50 | 172.16.28.1 | 172.16.28.2 | 172.16.28.3 | DSW1-HQ |
| Santo Domingo | 60 | 172.16.29.1 | 172.16.29.2 | 172.16.29.3 | DSW2-HQ |
| Santo Domingo | 99 | 172.16.29.65 | 172.16.29.66 | 172.16.29.67 | DSW1-HQ |
| Santiago | 10 | 172.16.32.1 | 172.16.32.2 | 172.16.32.3 | SW-MULTICAPA-STI-1 |
| Santiago | 15 | 172.16.36.1 | 172.16.36.2 | 172.16.36.3 | SW-MULTICAPA-STI-2 |
| Santiago | 20 | 172.16.40.1 | 172.16.40.2 | 172.16.40.3 | SW-MULTICAPA-STI-2 |
| Santiago | 30 | 172.16.44.1 | 172.16.44.2 | 172.16.44.3 | SW-MULTICAPA-STI-1 |
| Santiago | 40 | 172.16.46.1 | 172.16.46.2 | 172.16.46.3 | SW-MULTICAPA-STI-2 |
| Santiago | 99 | 172.16.47.1 | 172.16.47.2 | 172.16.47.3 | SW-MULTICAPA-STI-1 |
| La Romana | 10 | 172.16.64.1 | 172.16.64.2 | 172.16.64.3 | DSW1-ROM |
| La Romana | 20 | 172.16.65.1 | 172.16.65.2 | 172.16.65.3 | DSW2-ROM |
| La Romana | 30 | 172.16.65.129 | 172.16.65.130 | 172.16.65.131 | DSW2-ROM |
| La Romana | 99 | 172.16.65.161 | 172.16.65.162 | 172.16.65.163 | DSW1-ROM |

## Comprobación en PNETLab

```text
show standby brief
show ip interface brief
show ip route connected
```

Comparar el activo observado con la tabla. En una prueba de relevo, comprobar que el cliente conserva el mismo gateway.

[Consultar los running-configs por sede](../RUNNINGS%20CONFIGS/)
