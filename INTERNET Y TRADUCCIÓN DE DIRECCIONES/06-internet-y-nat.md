# 07 · Internet y traducción de direcciones

[← Volver al README](../README.md)

El ISP representa Internet con la loopback **8.8.8.8/32**. Cada router de borde tiene una ruta por defecto hacia el extremo ISP de su /30.

| Sede | Red WAN | IP del borde · e0/2 | Siguiente salto ISP |
| --- | --- | --- | --- |
| HQ | 132.0.0.0/30 | 132.0.0.2 | 132.0.0.1 |
| Santiago | 132.0.0.8/30 | 132.0.0.10 | 132.0.0.9 |
| La Romana | 132.0.0.12/30 | 132.0.0.14 | 132.0.0.13 |

**Estado de NAT.** R1_HQ marca Ethernet0/0 como `ip nat inside`. Las configuraciones de los tres bordes carecen de una regla PAT con sobrecarga y de una traducción estática para la web interna (172.16.29.38). El permiso HTTP de la ACL WAN de HQ únicamente filtra tráfico. En el /30 de HQ, .1 y .2 están ocupadas y .3 es broadcast. Una publicación con IP pública dedicada requeriría otra dirección enrutable.

## Comprobación en PNETLab

```text
show ip route 0.0.0.0
show ip nat statistics
show ip nat translations
```

Registrar por separado el ping del borde a 8.8.8.8 y el de un cliente privado. Solo el segundo, acompañado de una traducción observada, demuestra PAT para usuarios.

[Consultar los running-configs por sede](../RUNNINGS%20CONFIGS/)
