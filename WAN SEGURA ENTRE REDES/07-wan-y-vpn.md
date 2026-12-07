# 08 · WAN segura entre redes

[← Volver al README](../README.md)

HQ concentra dos túneles punto a punto. GRE transporta el tráfico entre redes privadas y permite formar las adyacencias OSPF de área 0. El perfil IPsec protege el tráfico GRE al cruzar el ISP.

| Túnel | Extremos públicos HQ ↔ sucursal | Extremos privados /30 |
| --- | --- | --- |
| Tunnel0 · Santiago | 132.0.0.2 ↔ 132.0.0.10 | 172.16.255.1 ↔ 172.16.255.2 |
| Tunnel1 · La Romana | 132.0.0.2 ↔ 132.0.0.14 | 172.16.255.5 ↔ 172.16.255.6 |

La política ISAKMP 10 utiliza AES-256, clave precompartida y grupo DH 14. El perfil NLS-IPSEC aplica el conjunto NLS-GRE con ESP-AES-256 y ESP-SHA-HMAC en modo transporte. Los túneles usan Ethernet0/2 como origen, MTU 1400 y ajuste TCP MSS 1360.

## Comprobación en PNETLab

```text
show interfaces Tunnel0
show crypto isakmp sa
show crypto ipsec sa
```

Para La Romana consultar Tunnel1. Generar tráfico entre sedes y comparar los contadores de encapsulación y desencapsulación antes y después.

[Consultar los running-configs por sede](../RUNNINGS%20CONFIGS/)
