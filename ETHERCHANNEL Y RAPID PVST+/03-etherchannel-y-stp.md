# 04 · EtherChannel y Rapid PVST+

[← Volver al README](../README.md)

Cada pareja de distribución agrupa sus enlaces físicos en **Port-channel1** mediante LACP en modo activo. Rapid PVST+ trata Po1 como un único enlace lógico. La prioridad base más baja favorece la elección del switch raíz para cada VLAN.

| Sede | Multicapa | Miembros de Po1 | VLAN → prioridad base STP |
| --- | --- | --- | --- |
| Santo Domingo | DSW1-HQ | Ethernet1/1, Ethernet1/2 | 10,30,50,99 → 4096; 15,20,40,60 → 8192 |
| Santo Domingo | DSW2-HQ | Ethernet1/1, Ethernet1/2 | 10,30,50,99 → 8192; 15,20,40,60 → 4096 |
| Santiago | SW-MULTICAPA-STI-1 | Ethernet1/1, Ethernet1/2 | 10,30,99 → 24576; 15,20,40 → 28672 |
| Santiago | SW-MULTICAPA-STI-2 | Ethernet1/1, Ethernet1/2 | 10,30,99 → 28672; 15,20,40 → 24576 |
| La Romana | DSW1-ROM | Ethernet1/1, Ethernet1/2, Ethernet1/3 | 10,99 → 24576; 20,30 → 28672 |
| La Romana | DSW2-ROM | Ethernet1/1, Ethernet1/2, Ethernet1/3 | 10,99 → 28672; 20,30 → 24576 |

Si cae un miembro de Po1, los restantes pueden mantener el canal con menor capacidad. Ante la caída de una troncal de acceso, Rapid PVST+ puede habilitar el camino alternativo hacia distribución. La recuperación efectiva depende del estado de los enlaces.

## Comprobación en PNETLab

```text
show etherchannel summary
show lacp neighbor
show spanning-tree vlan 10
```

Comparar el Root ID y los puertos en forwarding o alternate antes y después de una prueba controlada.

[Consultar los running-configs por sede](../RUNNINGS%20CONFIGS/)
