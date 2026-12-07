# 10 · DHCP y servicios de red

[← Volver al README](../README.md)

En **Santo Domingo**, los multicapa reenvían las solicitudes DHCP de las VLAN 10, 15, 20, 30, 40 y 50 al servidor 172.16.29.34. La configuración interna de sus pools y exclusiones reside en el servidor. En **Santiago**, SW-MULTICAPA-STI-1 aloja los pools. En **La Romana**, R-ROMANA presta DHCP y los dos multicapa usan como helper la IP del router en su enlace, 172.16.65.177 o 172.16.65.181, respectivamente.

| Pool local | Subred | Gateway entregado | Exclusión inclusiva |
| --- | --- | --- | --- |
| STI_VLAN10 | 172.16.32.0/22 | 172.16.32.1 | 172.16.32.1 – 172.16.32.3 |
| STI_VLAN15 | 172.16.36.0/22 | 172.16.36.1 | 172.16.36.1 – 172.16.36.3 |
| STI_VLAN20 | 172.16.40.0/22 | 172.16.40.1 | 172.16.40.1 – 172.16.40.3 |
| STI_VLAN30 | 172.16.44.0/23 | 172.16.44.1 | 172.16.44.1 – 172.16.44.3 |
| STI_VLAN40 | 172.16.46.0/24 | 172.16.46.1 | 172.16.46.1 – 172.16.46.3 |
| ROM_VLAN10 | 172.16.64.0/24 | 172.16.64.1 | 172.16.64.1 – 172.16.64.3 |
| ROM_VLAN20 | 172.16.65.0/25 | 172.16.65.1 | 172.16.65.1 – 172.16.65.3 |
| ROM_VLAN30 | 172.16.65.128/27 | 172.16.65.129 | 172.16.65.129 – 172.16.65.131 |

## Servicios en Santo Domingo

| Nodo | IP de servicio | Función documentada |
| --- | --- | --- |
| docker45 | 172.16.29.34/30 | DHCP central de HQ |
| docker46 | 172.16.29.38/30 | DNS, web y correo. www.nls.com.do apunta a esta IP. |
| docker47 | 172.16.29.42/30 | AAA / FreeRADIUS. NFS figura en el alcance; falta evidencia de una exportación montada. |

Cada servidor utiliza eth1 sobre un /30 dedicado a R1_HQ. Los permisos de una ACL o los parámetros que recibe un cliente describen cómo debería llegar el tráfico; la respuesta del servicio se comprueba desde un cliente.

## Comprobación en PNETLab

```text
show ip dhcp pool
show ip dhcp binding
```

Consultar los bindings en el equipo que aloja el pool. En un cliente comprobar dirección, gateway y DNS. Desde un escritorio de la sucursal resolver www.nls.com.do y abrir la web. Para acreditar correo y NFS, adjuntar respectivamente una entrega de prueba y un montaje autorizado.

[Consultar los running-configs por sede](../RUNNINGS%20CONFIGS/)
