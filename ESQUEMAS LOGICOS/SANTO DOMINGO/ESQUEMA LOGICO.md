# 🗺️ Topología general de Santo Domingo · HQ

En la parte superior del esquema aparecen los tres servidores conectados al router de borde **R1_HQ**. **docker45** asigna direcciones IP mediante DHCP, **docker46** reúne los servicios de DNS, web y correo, y **docker47** gestiona la autenticación con FreeRADIUS.

Desde **R1_HQ** se pueden seguir dos caminos hacia la red interna, uno por **R2_HQ** y otro por **R3_HQ**. Cada router conecta con los dos switches multicapa, **DSW1-HQ** y **DSW2-HQ**. Estos comparten la puerta de enlace de cada VLAN mediante HSRP y están unidos por **Po1**, que agrupa dos enlaces físicos con LACP.

En la parte inferior, **SW1-HQ** conecta el puesto del centro de atención a la **VLAN 10**, **SW2-HQ** conecta el de Ventas a la **VLAN 20** y **SW3-HQ** conecta el de TI a la **VLAN 50**. Cada switch de acceso tiene un enlace troncal hacia cada switch multicapa.

![Esquema lógico de Santo Domingo](../../imagenes/ESQUEMA%20LOGICO.png)
