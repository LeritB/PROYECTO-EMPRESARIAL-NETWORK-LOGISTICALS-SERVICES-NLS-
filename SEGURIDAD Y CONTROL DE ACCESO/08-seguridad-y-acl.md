# 09 · Seguridad y control de acceso

[← Volver al README](../README.md)

## Acceso administrativo

| Destino | Orígenes admitidos por la ACL VTY | Autenticación configurada |
| --- | --- | --- |
| Equipos de HQ | TI y gestión de HQ | RADIUS con respaldo local |
| Equipos de Santiago | TI y gestión de las tres sedes | Local |
| Equipos de La Romana | TI y gestión de La Romana | Local |

Las líneas VTY empresariales utilizan SSH. HQ consulta el servidor RADIUS de 172.16.29.42; el método local es respaldo cuando el servidor no responde.

## Matriz resumida de tráfico

| Origen o punto de control | Destino | Política documentada |
| --- | --- | --- |
| VLAN de usuarios sujetas a ACL en HQ y La Romana | 172.16.29.38 | Permiten DNS, HTTP, HTTPS y correo TCP 587/993. |
| Mismas VLAN | Redes de gestión | Deniegan los accesos restantes tras las excepciones previas, incluido ICMP permitido. |
| Exterior hacia HQ o La Romana | Router de borde | ACL-WAN-IN permite protocolos de VPN desde sus pares y aplica denegación final. |
| Santiago | Tráfico entre VLAN | En los multicapa aparece el filtro administrativo VTY. La exportación no muestra un filtro inter-VLAN equivalente al de HQ. |

## Puertos de usuario

Los puertos de los VPC combinan PortFast, BPDU Guard y Port Security con una MAC sticky y modo restrict. El diseño reserva VLAN 666 para puertos sin uso y VLAN 999 como nativa. DHCP snooping y DAI siguen pendientes de acreditar en las configuraciones actualizadas.

## Comprobación en PNETLab

```text
show access-lists
show ip interface
show port-security interface Ethernet0/2
show ip ssh
```

Probar SSH desde un origen permitido y otro restringido y contrastar los contadores de la ACL.

[Consultar los running-configs por sede](../RUNNINGS%20CONFIGS/)
