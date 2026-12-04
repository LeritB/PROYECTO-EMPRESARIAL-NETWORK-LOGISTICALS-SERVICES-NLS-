# Plan de direccionamiento IPv4 con VLSM

El diseño de NLS cubre 3,400 empleados actuales y 4,760 a cinco años. Las VLAN de voz de Santo Domingo y Santiago reservan capacidad para 1,960 terminales. Los agentes del centro de atención ya están incluidos en la plantilla.

### Bloques asignados al grupo

El grupo recibió 172.16.4.0/16 y 132.0.0.0/27. Con máscara 255.255.0.0, la red privada es 172.16.0.0/16. La primera subred en uso comienza en 172.16.4.0/22 (Ventas de HQ). Las dos VLAN de 1,260 terminales empiezan en 172.16.8.0/21 y 172.16.16.0/21, límites válidos de bloques /21.

El bloque público del laboratorio abarca 132.0.0.0–132.0.0.31. Se divide entre los tres bordes y una reserva. La loopback 8.8.8.8/32 del ISP se mantiene como destino de prueba.

### Bloques privados por sede

| Sede o uso | Hoy → 5 años | Bloque | Intervalo cubierto |
| --- | --- | --- | --- |
| Santo Domingo | 2,000 → 2,800 | 172.16.0.0/19 | 172.16.0.0 – 172.16.31.255 |
| Santiago | 1,200 → 1,680 | 172.16.32.0/20 | 172.16.32.0 – 172.16.47.255 |
| La Romana | 200 → 280 | 172.16.64.0/23 | 172.16.64.0 – 172.16.65.255 |
| Túneles GRE | 2 túneles | 172.16.255.0/29 | 172.16.255.0 – 172.16.255.7 |

La distribución por departamento procede del plan de referencia. Reservamos 172.16.0.0/22 para HQ, 172.16.96.0/20 para Puerto Plata y 172.16.112.0/20 para Barahona.

### Cómo se dimensionó cada VLAN

En datos y voz aplicamos el 40 % una sola vez y redondeamos hacia arriba. Al resultado sumamos tres direcciones en las VLAN con HSRP (virtual, DSW1 y DSW2) o una en las VLAN de La Romana (router). Elegimos el prefijo más pequeño en el que caben esas direcciones después de descontar red y broadcast.

En el laboratorio hay 31 nodos en total, con 19 equipos de red IOL, nueve estaciones VPCS y tres servidores. Las VPCS representan puestos de prueba. Los servidores DHCP, DNS y AAA/RADIUS se conectan directamente a R1_HQ, cada uno por una subred /30.

*El plan toma como referencia el plano actualizado de NLS en PNETLab, el inventario por sede y los requisitos de TI-203 (secciones 4 y 5).*

## Santo Domingo — Sede central

En HQ, las ocho VLAN pertenecen al bloque 172.16.0.0/19 y al área OSPF 0. Los dos multicapa comparten el gateway por HSRPv2. La VLAN 60 se reserva para servicios virtuales.

### Cálculo de las subredes

| VLAN y uso | Hoy →<br>5 años | Subred y máscara | Útiles | Última IP útil | Broadcast |
| --- | --- | --- | ---: | --- | --- |
| 10 Call center | 900 → 1,260 | 172.16.8.0/21<br>255.255.248.0 | 2046 | 172.16.15.254 | 172.16.15.255 |
| 15 Voz | 900 → 1,260 | 172.16.16.0/21<br>255.255.248.0 | 2046 | 172.16.23.254 | 172.16.23.255 |
| 20 Ventas | 500 → 700 | 172.16.4.0/22<br>255.255.252.0 | 1022 | 172.16.7.254 | 172.16.7.255 |
| 30 Administración | 300 → 420 | 172.16.24.0/23<br>255.255.254.0 | 510 | 172.16.25.254 | 172.16.25.255 |
| 40 Gerencia y RR. HH. | 200 → 280 | 172.16.26.0/23<br>255.255.254.0 | 510 | 172.16.27.254 | 172.16.27.255 |
| 50 TI | 100 → 140 | 172.16.28.0/24<br>255.255.255.0 | 254 | 172.16.28.254 | 172.16.28.255 |
| 60 Servicios virtuales | 3 IP previstas | 172.16.29.0/27<br>255.255.255.224 | 30 | 172.16.29.30 | 172.16.29.31 |
| 99 Gestión | Equipos<br>de red | 172.16.29.64/26<br>255.255.255.192 | 62 | 172.16.29.126 | 172.16.29.127 |

### Puertas de enlace y pools DHCP

| VLAN | Gateway HSRP | DSW1 | DSW2 | DHCP inicial | DHCP final |
| ---: | --- | --- | --- | --- | --- |
| 10 | 172.16.8.1 | 172.16.8.2 | 172.16.8.3 | 172.16.8.4 | 172.16.15.254 |
| 15 | 172.16.16.1 | 172.16.16.2 | 172.16.16.3 | 172.16.16.4 | 172.16.23.254 |
| 20 | 172.16.4.1 | 172.16.4.2 | 172.16.4.3 | 172.16.4.4 | 172.16.7.254 |
| 30 | 172.16.24.1 | 172.16.24.2 | 172.16.24.3 | 172.16.24.4 | 172.16.25.254 |
| 40 | 172.16.26.1 | 172.16.26.2 | 172.16.26.3 | 172.16.26.4 | 172.16.27.254 |
| 50 | 172.16.28.1 | 172.16.28.2 | 172.16.28.3 | 172.16.28.4 | 172.16.28.254 |
| 60 | 172.16.29.1 | 172.16.29.2 | 172.16.29.3 | Estática | Estática |
| 99 | 172.16.29.65 | 172.16.29.66 | 172.16.29.67 | Estática | Estática |

Con HSRPv2 y preempt, DSW1 es el activo y la raíz STP de las VLAN 10, 30, 50, 99. DSW2 cumple ambas funciones para las VLAN 15, 20, 40, 60.

En las SVI de datos y voz de ambos multicapa, usar ip helper-address 172.16.29.34. Cada pool entrega el gateway virtual de su VLAN y el DNS 172.16.29.38.

En la VLAN 99, SW1-HQ usa 172.16.29.68, SW2-HQ usa 172.16.29.69 y SW3-HQ usa 172.16.29.70. Cada switch de acceso conecta una VPC.

## Centro de datos de Santo Domingo

El sector «Área 4» del plano contiene tres servidores. Cada cable une un servidor con un puerto enrutado distinto de R1_HQ. Cada enlace recibe una red /30 con dos IP útiles. La primera corresponde al puerto del router y sirve de gateway. La segunda se configura en el servidor con dirección estática.

### Direcciones de los tres enlaces

| Servidor | Subred | Gateway en R1_HQ | IP del servidor | Broadcast |
| --- | --- | --- | --- | --- |
| DHCP | 172.16.29.32/30 | 172.16.29.33 | 172.16.29.34 | 172.16.29.35 |
| DNS | 172.16.29.36/30 | 172.16.29.37 | 172.16.29.38 | 172.16.29.39 |
| AAA/RADIUS | 172.16.29.40/30 | 172.16.29.41 | 172.16.29.42 | 172.16.29.43 |

Los tres servidores usan la máscara 255.255.255.252. R1_HQ anuncia los tres /30 en el área OSPF 0 mediante interfaces pasivas. Los vecinos OSPF se forman entre equipos de red. En estos tres enlaces el gateway es R1_HQ y su disponibilidad depende de ese router.

### Cambios respecto al plan anterior

| Parámetro | IP anterior | IP actual | Dónde se aplica |
| --- | --- | --- | --- |
| Destino del relay DHCP | 172.16.29.11 | 172.16.29.34 | SVI de clientes y voz en los dos multicapa de HQ. |
| Servidor DNS | 172.16.29.10 | 172.16.29.38 | Opción DNS de los pools de las tres sedes y de los equipos con IP fija. |
| Servidor RADIUS | 172.16.29.14 | 172.16.29.42 | Clientes AAA y ACL que autorizan la autenticación de los equipos. |

En cada servidor se configura como ruta por defecto el gateway de su propia fila. El servicio DHCP debe aceptar las solicitudes retransmitidas por los multicapa de HQ. Las ACL entre redes deben permitir DHCP, DNS y RADIUS hacia las nuevas IP según corresponda.

### Reserva para cinco años

El bloque 172.16.29.32/27 permite ocho enlaces /30. Los tres primeros cubren el plano actual. Al aplicar el 40 % a tres servidores se obtienen 4,2, que se redondean a cinco. Los dos próximos enlaces serían 172.16.29.44/30 y 172.16.29.48/30, si hay puertos disponibles en R1_HQ.

*El bloque /27 agrupa los enlaces para planificarlos. Cada puerto usa únicamente el /30 de su fila. La VLAN 60 ocupa 172.16.29.0/27 y la VLAN 99 empieza en 172.16.29.64/26.*

## Santiago

Bloque 172.16.32.0/20. Las seis VLAN de Santiago pertenecen al área OSPF 1. R-SANTIAGO une esa área con el área 0 a través de Tunnel0.

### Cálculo de las subredes

| VLAN y uso | Hoy →<br>5 años | Subred y máscara | Útiles | Última IP útil | Broadcast |
| --- | --- | --- | ---: | --- | --- |
| 10 Call center | 500 → 700 | 172.16.32.0/22<br>255.255.252.0 | 1022 | 172.16.35.254 | 172.16.35.255 |
| 15 Voz | 500 → 700 | 172.16.36.0/22<br>255.255.252.0 | 1022 | 172.16.39.254 | 172.16.39.255 |
| 20 Ventas | 400 → 560 | 172.16.40.0/22<br>255.255.252.0 | 1022 | 172.16.43.254 | 172.16.43.255 |
| 30 Administración | 200 → 280 | 172.16.44.0/23<br>255.255.254.0 | 510 | 172.16.45.254 | 172.16.45.255 |
| 40 TI | 100 → 140 | 172.16.46.0/24<br>255.255.255.0 | 254 | 172.16.46.254 | 172.16.46.255 |
| 99 Gestión | Equipos<br>de red | 172.16.47.0/27<br>255.255.255.224 | 30 | 172.16.47.30 | 172.16.47.31 |

### Puertas de enlace y pools DHCP

| VLAN | Gateway HSRP | DSW1 | DSW2 | DHCP inicial | DHCP final |
| ---: | --- | --- | --- | --- | --- |
| 10 | 172.16.32.1 | 172.16.32.2 | 172.16.32.3 | 172.16.32.4 | 172.16.35.254 |
| 15 | 172.16.36.1 | 172.16.36.2 | 172.16.36.3 | 172.16.36.4 | 172.16.39.254 |
| 20 | 172.16.40.1 | 172.16.40.2 | 172.16.40.3 | 172.16.40.4 | 172.16.43.254 |
| 30 | 172.16.44.1 | 172.16.44.2 | 172.16.44.3 | 172.16.44.4 | 172.16.45.254 |
| 40 | 172.16.46.1 | 172.16.46.2 | 172.16.46.3 | 172.16.46.4 | 172.16.46.254 |
| 99 | 172.16.47.1 | 172.16.47.2 | 172.16.47.3 | Estática | Estática |

Con HSRPv2 y preempt, DSW1 es el activo y la raíz STP de las VLAN 10, 30, 99. DSW2 cumple ambas funciones para las VLAN 15, 20, 40.

DSW1-STI entrega DHCP local a las VLAN de datos y voz. Los pools excluyen las tres IP de HSRP, entregan la IP virtual como gateway y 172.16.29.38 como DNS. Si DSW1 queda fuera de servicio, DSW2 puede asumir el gateway. Las nuevas concesiones requieren que el servicio DHCP esté disponible.

Cada uno de los tres switches de acceso conecta una VPC. Para administrar los switches se usan 172.16.47.4, 172.16.47.5 y 172.16.47.6 en la VLAN 99. Su gateway virtual es 172.16.47.1.

La VLAN 15 de HQ y Santiago reserva una IP por terminal de voz. Con un auricular USB, el teléfono por software puede usar la IP de la PC. Para el tráfico de voz en la WAN se prevén marcado DSCP EF y cola de prioridad LLQ.

## La Romana

Las cuatro VLAN de La Romana se agrupan en 172.16.64.0/23. R-ROMANA enruta entre VLAN mediante subinterfaces 802.1Q. Sus redes locales pertenecen al área OSPF 2 y el túnel a HQ pertenece al área 0.

### Cálculo de las subredes

| VLAN y uso | Hoy →<br>5 años | Subred y máscara | Útiles | Última IP útil | Broadcast |
| --- | --- | --- | ---: | --- | --- |
| 10 Oficina general | 120 → 168 | 172.16.64.0/24<br>255.255.255.0 | 254 | 172.16.64.254 | 172.16.64.255 |
| 20 Ventas | 60 → 84 | 172.16.65.0/25<br>255.255.255.128 | 126 | 172.16.65.126 | 172.16.65.127 |
| 30 TI | 20 → 28 | 172.16.65.128/27<br>255.255.255.224 | 30 | 172.16.65.158 | 172.16.65.159 |
| 99 Gestión | Equipos<br>de red | 172.16.65.160/28<br>255.255.255.240 | 14 | 172.16.65.174 | 172.16.65.175 |

### Subinterfaces y pools locales de R-ROMANA

| VLAN | Subinterfaz propuesta | Gateway | DHCP inicial | DHCP final |
| ---: | --- | --- | --- | --- |
| 10 | e0/0.10 | 172.16.64.1 | 172.16.64.2 | 172.16.64.254 |
| 20 | e0/1.20 | 172.16.65.1 | 172.16.65.2 | 172.16.65.126 |
| 30 | e0/1.30 | 172.16.65.129 | 172.16.65.130 | 172.16.65.158 |
| 99 | e0/0.99 | 172.16.65.161 | Estática | Estática |

Por el troncal hacia DSW1-ROM se asignan las VLAN 10 y 99. Por el de DSW2-ROM se asignan las VLAN 20 y 30. El enlace entre los multicapa transporta las cuatro. Cada VLAN tiene una única subinterfaz de gateway en R-ROMANA.

R-ROMANA entrega DHCP local con DNS 172.16.29.38. En TI, el /27 ofrece 30 IP útiles. Después de reservar el gateway quedan 29 concesiones para 28 equipos proyectados.

En la VLAN 99 se asignan 172.16.65.162 a DSW1-ROM, 172.16.65.163 a DSW2-ROM y 172.16.65.164 a SW-ROMANA. El gateway de gestión es 172.16.65.161.

### Tres VPCS en el mismo switch de acceso

| Estación | VLAN de acceso propuesta | Ejemplo por DHCP | Gateway esperado |
| --- | --- | --- | --- |
| VPC1-ROM | 10 · Oficina general | 172.16.64.2 | 172.16.64.1 |
| VPC2-ROM | 20 · Ventas | 172.16.65.2 | 172.16.65.1 |
| VPC3-ROM | 30 · TI | 172.16.65.130 | 172.16.65.129 |

Los tres puertos de SW-ROMANA se asignan a las VLAN indicadas. La IP concreta depende de la concesión DHCP. Si falla este switch, las tres estaciones pierden acceso.

## Tránsito interno y túneles entre sedes

R1_HQ llega al par de distribución por R2_HQ y R3_HQ. Los seis enlaces internos de HQ y los dos enlaces de R-SANTIAGO a sus multicapa reciben un /30 por enlace. DSW1 y DSW2 identifican a los switches de distribución (1) y (2) de cada sede.

### Enlaces internos de capa 3

| Subred /30 | Extremo A | Extremo B | Broadcast | Área |
| --- | --- | --- | --- | ---: |
| 172.16.31.0/30 | R1_HQ<br>172.16.31.1 | R2_HQ<br>172.16.31.2 | 172.16.31.3 | 0 |
| 172.16.31.4/30 | R1_HQ<br>172.16.31.5 | R3_HQ<br>172.16.31.6 | 172.16.31.7 | 0 |
| 172.16.31.8/30 | R2_HQ<br>172.16.31.9 | DSW1-HQ<br>172.16.31.10 | 172.16.31.11 | 0 |
| 172.16.31.12/30 | R2_HQ<br>172.16.31.13 | DSW2-HQ<br>172.16.31.14 | 172.16.31.15 | 0 |
| 172.16.31.16/30 | R3_HQ<br>172.16.31.17 | DSW1-HQ<br>172.16.31.18 | 172.16.31.19 | 0 |
| 172.16.31.20/30 | R3_HQ<br>172.16.31.21 | DSW2-HQ<br>172.16.31.22 | 172.16.31.23 | 0 |
| 172.16.47.32/30 | R-SANTIAGO<br>172.16.47.33 | DSW1-STI<br>172.16.47.34 | 172.16.47.35 | 1 |
| 172.16.47.36/30 | R-SANTIAGO<br>172.16.47.37 | DSW2-STI<br>172.16.47.38 | 172.16.47.39 | 1 |

### Direcciones internas de los túneles GRE sobre IPsec

| Subred /30 | Extremo HQ | Extremo sucursal | Broadcast | Área |
| --- | --- | --- | --- | ---: |
| 172.16.255.0/30 | R1_HQ / Tunnel0<br>172.16.255.1 | R-SANTIAGO / Tunnel0<br>172.16.255.2 | 172.16.255.3 | 0 |
| 172.16.255.4/30 | R1_HQ / Tunnel1<br>172.16.255.5 | R-ROMANA / Tunnel1<br>172.16.255.6 | 172.16.255.7 | 0 |

Cada /30 usa la máscara 255.255.255.252. Las adyacencias OSPF de los túneles se forman con sus IP internas en el área 0. Las IP públicas de los routers son los extremos exteriores. Los tres enlaces directos a servidores se detallan en la sección del centro de datos.

Los EtherChannel LACP entre multicapa funcionan en capa 2. En los troncales 802.1Q se especifican las VLAN permitidas. La VLAN 999 es nativa y la 666 es de estacionamiento, ambas sin IP. La VLAN 99 permite administrar los switches y respaldar sus configuraciones por script.

En puertos de usuario se aplican PortFast, BPDU Guard y port-security. Root Guard protege los enlaces hacia acceso. DHCP snooping y DAI se aplican según la función de cada puerto.

## Bordes públicos y servidores

El ISP termina tres redes distintas dentro de 132.0.0.0/27 (máscara 255.255.255.224). El enlace de HQ usa un /29 para alojar al ISP, al router y a la traducción estática del servidor web. Los otros dos enlaces necesitan dos IP útiles cada uno.

| Enlace | Red y máscara | IP del ISP | IP del borde | Broadcast |
| --- | --- | --- | --- | --- |
| R1_HQ | 132.0.0.0/29<br>255.255.255.248 | 132.0.0.1 | 132.0.0.2 | 132.0.0.7 |
| R-SANTIAGO | 132.0.0.8/30<br>255.255.255.252 | 132.0.0.9 | 132.0.0.10 | 132.0.0.11 |
| R-ROMANA | 132.0.0.12/30<br>255.255.255.252 | 132.0.0.13 | 132.0.0.14 | 132.0.0.15 |

En HQ se reserva 132.0.0.3 para la NAT estática del web. El intervalo 132.0.0.4–132.0.0.6 y el bloque 132.0.0.16/28 quedan disponibles. La loopback del ISP es 8.8.8.8/32. Los enlaces públicos quedan fuera de OSPF.

### Salida a Internet y transporte de la VPN

Cada borde usa PAT con su IP WAN y como siguiente salto la IP del ISP de su fila. R1_HQ anuncia su ruta por defecto mediante default-information originate. Cada sucursal usa su ruta local al ISP para Internet y para alcanzar el extremo público del túnel.

Tunnel0 usa 132.0.0.2 ↔ 132.0.0.10 y Tunnel1 usa 132.0.0.2 ↔ 132.0.0.14. Se excluye del PAT el tráfico privado entre sedes. Para GRE sobre IPsec se prevé IKE con AES, SHA y grupo DH 14 o el mayor que admita el simulador.

### Servicios de HQ y direcciones de destino

| Servicio | IPv4 privada | Función |
| --- | --- | --- |
| DNS | 172.16.29.38 | Nodo directo a R1_HQ. Resuelve empresa.com.do. |
| DHCP | 172.16.29.34 | Nodo directo a R1_HQ. Atiende el relay de las VLAN de HQ. |
| AAA/RADIUS | 172.16.29.42 | Nodo directo a R1_HQ. Se propone alojar NFS en este mismo servidor. |
| Web | 172.16.29.12 | Previsto en la VLAN 60. NAT estática con 132.0.0.3 para www.empresa.com.do. |
| Correo | 172.16.29.13 | Previsto en la VLAN 60, con un buzón por integrante. |
| Syslog, NTP, SNMP y TFTP | 172.16.29.15 | Previstos en la VLAN 60 para registros, hora, monitoreo y respaldos. |

Para habilitar los servicios previstos, conectar sus interfaces virtuales a un puerto o grupo de puertos de la VLAN 60. Usan máscara /27 y gateway HSRP 172.16.29.1. El inventario actual cuenta tres servidores. La publicación web se podrá probar cuando la VM responda en 172.16.29.12.

## Enrutamiento, gestión y comprobación

### Áreas y router ID

«Área 1» en los edificios A/B, «Área 3» en La Romana y «Área 4» en el centro de datos identifican sectores del plano. En OSPF, HQ, sus enlaces a servidores y ambos túneles usan el área 0. Santiago usa el área 1 y La Romana el área 2.

| Sede | Equipo y router ID manual |
| --- | --- |
| Santo Domingo | R1_HQ = 1.1.1.1, R2_HQ = 1.1.1.2, R3_HQ = 1.1.1.3, DSW1-HQ = 1.1.1.4 y DSW2-HQ = 1.1.1.5. |
| Santiago | R-SANTIAGO = 2.2.2.1, DSW1-STI = 2.2.2.2 y DSW2-STI = 2.2.2.3. |
| La Romana | R-ROMANA = 3.3.3.1. Los switches multicapa de esta sede conmutan las VLAN en capa 2. |

R-SANTIAGO y R-ROMANA enlazan sus áreas con el área 0 y actúan como ABR. Configurar router ID manual y autenticación entre vecinos. Anunciar las redes de usuarios, gestión y servidores mediante interfaces pasivas.

### Uso de las redes de administración

Las ACL de acceso VTY admiten TI y Gestión. En HQ son 172.16.28.0/24 y 172.16.29.64/26. En Santiago son 172.16.46.0/24 y 172.16.47.0/27. En La Romana son 172.16.65.128/27 y 172.16.65.160/28. Usar SSHv2, RADIUS 172.16.29.42 y usuario local de respaldo. El destino previsto de Syslog, NTP y TFTP es 172.16.29.15.

### Pruebas que deben registrarse en PNETLab

| Prueba | Resultado esperado |
| --- | --- |
| DHCP y VLAN | Comprobar la IP, máscara, gateway y DNS 172.16.29.38 en cada VPC de La Romana. Desde HQ, verificar una concesión por relay al servidor 172.16.29.34. |
| Centro de datos | Desde cada servidor, hacer ping a su gateway. Desde TI de una sucursal, consultar el DNS 172.16.29.38. Verificar RADIUS desde un equipo autorizado y las rutas a los tres /30. |
| HSRP y VPN | Al interrumpir el gateway activo, verificar la misma IP virtual en el otro multicapa. Generar tráfico entre sedes y comprobar vecinos OSPF y contadores IPsec. |
| Internet y web | Hacer ping y traceroute entre sedes, hacia sus servidores y a 8.8.8.8. Verificar PAT. Con la VM web activa, abrir 132.0.0.3 desde la red del ISP. |
| Acceso y respaldo | Probar SSH desde TI y desde una VLAN de usuarios. Registrar el acceso autorizado y el rechazo. Con TFTP activo, verificar el respaldo en 172.16.29.15. |

*El plan contiene 34 subredes sin solapamientos (18 de VLAN, 8 de tránsito, 3 de servidores, 2 de túneles y 3 WAN públicas). Los pools admiten el 40 % de crecimiento y excluyen los gateways. Las pruebas de conectividad se realizarán en PNETLab.*
