# PLAN DE  DIRECCIONAMIENTO IPv4 con VLSM

El diseño de NLS cubre 3,400 empleados actuales y 4,760 a cinco años. Las VLAN de voz de Santo Domingo y Santiago se dimensionan por separado para 1,960 terminales a cinco años. Una persona del call center ya está incluida en la plantilla aunque use una dirección para datos y otra para voz.

### BLOQUES ASIGNADOS AL GRUPO

La imagen indica 172.16.4.0/16 y 132.0.0.0/27. Con máscara 255.255.0.0, la red privada abarca 172.16.0.0–172.16.255.255. El primer bloque asignado es 172.16.4.0/22 para Ventas de HQ. Las dos VLAN de 1,260 terminales empiezan en 172.16.8.0/21 y 172.16.16.0/21. Los límites /21 avanzan de ocho en ocho en el tercer octeto.

El bloque público del laboratorio abarca 132.0.0.0–132.0.0.31. Se divide entre los tres bordes y una reserva. La loopback 8.8.8.8/32 del ISP se mantiene como destino de prueba.

### BLOQUE PRIVADOS POR SEDE

| Sede o uso | Hoy → 5 años | Bloque | Intervalo cubierto |
| --- | --- | --- | --- |
| Santo Domingo | 2,000 → 2,800 | 172.16.0.0/19 | 172.16.0.0 – 172.16.31.255 |
| Santiago | 1,200 → 1,680 | 172.16.32.0/20 | 172.16.32.0 – 172.16.47.255 |
| La Romana | 200 → 280 | 172.16.64.0/23 | 172.16.64.0 – 172.16.65.255 |
| Túneles GRE | 2 túneles | 172.16.255.0/29 | 172.16.255.0 – 172.16.255.7 |

Se conservan las cantidades de empleados por departamento de la referencia. Designamos 172.16.0.0/22 como reserva de HQ anterior al punto de partida. Para las sedes opcionales se reservan 172.16.96.0/20 (Puerto Plata) y 172.16.112.0/20 (Barahona).

### COMO SE DIMENSIONO CADA VLAN

En datos y voz aplicamos el 40 % una sola vez y redondeamos hacia arriba. Al resultado sumamos tres direcciones en las VLAN con HSRP (virtual, DSW1 y DSW2) o una en las VLAN de La Romana (router). Elegimos el prefijo más pequeño en el que caben esas direcciones después de descontar red y broadcast.

En las tablas de sede, el gateway es la primera IP útil. La última IP útil y el broadcast aparecen en columnas separadas. La capacidad útil incluye las IP de infraestructura.

*El diseño se basa en el esquema virtual de NLS en PNETLab (Word), la imagen de los bloques del grupo y el plan de referencia TI-203, secciones 4 y 5.*

## SANTO DOMINGO  — SEDE CENTRAL

Bloque 172.16.0.0/19. Las ocho VLAN de HQ pertenecen al área OSPF 0. Los dos switches multicapa de los edificios A y B comparten la puerta de enlace por HSRPv2.

### CÁLCULO DE LAS SUBREDES

| VLAN y uso | Hoy →<br>5 años | Subred y máscara | Útiles | Última IP útil | Broadcast |
| --- | --- | --- | ---: | --- | --- |
| 10 Call center | 900 → 1,260 | 172.16.8.0/21<br>255.255.248.0 | 2046 | 172.16.15.254 | 172.16.15.255 |
| 15 Voz | 900 → 1,260 | 172.16.16.0/21<br>255.255.248.0 | 2046 | 172.16.23.254 | 172.16.23.255 |
| 20 Ventas | 500 → 700 | 172.16.4.0/22<br>255.255.252.0 | 1022 | 172.16.7.254 | 172.16.7.255 |
| 30 Administración | 300 → 420 | 172.16.24.0/23<br>255.255.254.0 | 510 | 172.16.25.254 | 172.16.25.255 |
| 40 Gerencia y RR. HH. | 200 → 280 | 172.16.26.0/23<br>255.255.254.0 | 510 | 172.16.27.254 | 172.16.27.255 |
| 50 TI | 100 → 140 | 172.16.28.0/24<br>255.255.255.0 | 254 | 172.16.28.254 | 172.16.28.255 |
| 60 Servidores | 6 fijos | 172.16.29.0/27<br>255.255.255.224 | 30 | 172.16.29.30 | 172.16.29.31 |
| 99 Gestión | Equipos<br>de red | 172.16.29.64/26<br>255.255.255.192 | 62 | 172.16.29.126 | 172.16.29.127 |

### PUERTAS DE ENLACE Y POOLS DHCP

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

En las SVI de clientes y voz de ambos multicapa, usar ip helper-address 172.16.29.11. Los pools entregan la VIP y el DNS 172.16.29.10.

Asignar 172.16.29.68, 172.16.29.69 y 172.16.29.70 a SW1-HQ, SW2-HQ y SW3-HQ, respectivamente, en la VLAN 99.

## SANTIAGO

Bloque 172.16.32.0/20. Las seis VLAN de Santiago pertenecen al área OSPF 1. R-SANTIAGO une esa área con el área 0 a través de Tunnel0.

### CALCULO DE LAS SUBREDES

| VLAN y uso | Hoy →<br>5 años | Subred y máscara | Útiles | Última IP útil | Broadcast |
| --- | --- | --- | ---: | --- | --- |
| 10 Call center | 500 → 700 | 172.16.32.0/22<br>255.255.252.0 | 1022 | 172.16.35.254 | 172.16.35.255 |
| 15 Voz | 500 → 700 | 172.16.36.0/22<br>255.255.252.0 | 1022 | 172.16.39.254 | 172.16.39.255 |
| 20 Ventas | 400 → 560 | 172.16.40.0/22<br>255.255.252.0 | 1022 | 172.16.43.254 | 172.16.43.255 |
| 30 Administración | 200 → 280 | 172.16.44.0/23<br>255.255.254.0 | 510 | 172.16.45.254 | 172.16.45.255 |
| 40 TI | 100 → 140 | 172.16.46.0/24<br>255.255.255.0 | 254 | 172.16.46.254 | 172.16.46.255 |
| 99 Gestión | Equipos<br>de red | 172.16.47.0/27<br>255.255.255.224 | 30 | 172.16.47.30 | 172.16.47.31 |

### PUERTAS DE ENLACE Y POOLS DHCP

| VLAN | Gateway HSRP | DSW1 | DSW2 | DHCP inicial | DHCP final |
| ---: | --- | --- | --- | --- | --- |
| 10 | 172.16.32.1 | 172.16.32.2 | 172.16.32.3 | 172.16.32.4 | 172.16.35.254 |
| 15 | 172.16.36.1 | 172.16.36.2 | 172.16.36.3 | 172.16.36.4 | 172.16.39.254 |
| 20 | 172.16.40.1 | 172.16.40.2 | 172.16.40.3 | 172.16.40.4 | 172.16.43.254 |
| 30 | 172.16.44.1 | 172.16.44.2 | 172.16.44.3 | 172.16.44.4 | 172.16.45.254 |
| 40 | 172.16.46.1 | 172.16.46.2 | 172.16.46.3 | 172.16.46.4 | 172.16.46.254 |
| 99 | 172.16.47.1 | 172.16.47.2 | 172.16.47.3 | Estática | Estática |

Con HSRPv2 y preempt, DSW1 es el activo y la raíz STP de las VLAN 10, 30, 99. DSW2 cumple ambas funciones para las VLAN 15, 20, 40.

DSW1-STI aloja los pools DHCP locales en sus SVI de datos y voz. Ambos multicapa tienen las direcciones físicas de la tabla. Los pools excluyen las tres IP de HSRP e indican la VIP como gateway y 172.16.29.10 como DNS. Concentrar DHCP en DSW1 mantiene una sola autoridad para estas concesiones.

Los tres switches de acceso usan 172.16.47.4, 172.16.47.5 y 172.16.47.6 en la VLAN 99. La VIP de gestión es 172.16.47.1.

En HQ y Santiago, la VLAN 15 aporta una IP por terminal de voz del call center. El marcado DSCP EF y la cola de prioridad LLQ se aplican al tráfico de voz sobre los mismos enlaces WAN.

## LA ROMANA

Bloque 172.16.64.0/23. Las cuatro VLAN usan subinterfaces 802.1Q de R-ROMANA como gateway. Sus prefijos pertenecen al área OSPF 2 y el túnel hacia HQ al área 0.

### CALCULO DE LAS SUBREDES

| VLAN y uso | Hoy →<br>5 años | Subred y máscara | Útiles | Última IP útil | Broadcast |
| --- | --- | --- | ---: | --- | --- |
| 10 Oficina general | 120 → 168 | 172.16.64.0/24<br>255.255.255.0 | 254 | 172.16.64.254 | 172.16.64.255 |
| 20 Ventas | 60 → 84 | 172.16.65.0/25<br>255.255.255.128 | 126 | 172.16.65.126 | 172.16.65.127 |
| 30 TI | 20 → 28 | 172.16.65.128/27<br>255.255.255.224 | 30 | 172.16.65.158 | 172.16.65.159 |
| 99 Gestión | Equipos<br>de red | 172.16.65.160/28<br>255.255.255.240 | 14 | 172.16.65.174 | 172.16.65.175 |

### SUBINTERFACES Y POOLS LOCALES DE R-ROMANA

| VLAN | Subinterfaz propuesta | Gateway | DHCP inicial | DHCP final |
| ---: | --- | --- | --- | --- |
| 10 | e0/0.10 | 172.16.64.1 | 172.16.64.2 | 172.16.64.254 |
| 20 | e0/1.20 | 172.16.65.1 | 172.16.65.2 | 172.16.65.126 |
| 30 | e0/1.30 | 172.16.65.129 | 172.16.65.130 | 172.16.65.158 |
| 99 | e0/0.99 | 172.16.65.161 | Estática | Estática |

El plano tiene dos enlaces del router hacia los multicapa. Proponemos llevar las VLAN 10 y 99 al router por el troncal hacia DSW1-ROM, y las VLAN 20 y 30 por el troncal hacia DSW2-ROM. El troncal entre los switches transporta las cuatro VLAN. Cada VLAN tiene una única subinterfaz con su gateway.

R-ROMANA entrega DHCP a los clientes locales. En TI, 20 empleados pasan a 28. Un /27 aporta 30 IP útiles. Tras reservar 172.16.65.129 para el router quedan 29 concesiones, de 172.16.65.130 a 172.16.65.158. Así queda una disponible después del crecimiento.

La gestión es estática. DSW1-ROM usa 172.16.65.162, DSW2-ROM usa 172.16.65.163 y SW-ROMANA usa 172.16.65.164. Estos switches usan 172.16.65.161 como gateway de gestión. Los enlaces 802.1Q se contabilizan como troncales de capa 2.

Configurar la lista de VLAN permitidas por troncal y aplicar PortFast y BPDU Guard en puertos de usuario. DHCP snooping, DAI y port-security se aplican según el tipo de puerto. Estos controles utilizan las VLAN ya dimensionadas.

## Tránsito interno y túneles entre sedes

En el esquema de PNETLab, R1_HQ llega al par de distribución a través de R2_HQ y R3_HQ. Se asigna un /30 a cada uno de los seis enlaces de HQ. En Santiago, R-SANTIAGO tiene dos enlaces de capa 3, uno hacia cada multicapa. DSW1 y DSW2 identifican a los multicapa (1) y (2) de cada sede.

### ENLACES INTERNOS DE CAPA 3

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

### DIRECCIONES INTERNAS DE LOS TUNELES GRE SOBRE IPSEC

| Subred /30 | Extremo HQ | Extremo sucursal | Broadcast | Área |
| --- | --- | --- | --- | ---: |
| 172.16.255.0/30 | R1_HQ / Tunnel0<br>172.16.255.1 | R-SANTIAGO / Tunnel0<br>172.16.255.2 | 172.16.255.3 | 0 |
| 172.16.255.4/30 | R1_HQ / Tunnel1<br>172.16.255.5 | R-ROMANA / Tunnel1<br>172.16.255.6 | 172.16.255.7 | 0 |

Todos los /30 de estas tablas usan 255.255.255.252 y ofrecen dos IP útiles. Los túneles usan el área 0 y las IP públicas de los routers como origen y destino exteriores. Sus IP internas se emplean para formar las adyacencias OSPF.

Los EtherChannel entre multicapa y los enlaces de acceso funcionan en capa 2. Configurar VLAN 999 como nativa y VLAN 666 para estacionamiento, ambas sin SVI direccionada. La VLAN 99 de gestión sí tiene direccionamiento.

## BORES PUBLICOS Y SERVIDORES

El ISP termina tres redes distintas dentro de 132.0.0.0/27 (máscara 255.255.255.224). El enlace de HQ usa un /29 para alojar al ISP, al router y a la traducción estática del servidor web. Los otros dos enlaces necesitan dos IP útiles cada uno.

| Enlace | Red y máscara | IP del ISP | IP del borde | Broadcast |
| --- | --- | --- | --- | --- |
| R1_HQ | 132.0.0.0/29<br>255.255.255.248 | 132.0.0.1 | 132.0.0.2 | 132.0.0.7 |
| R-SANTIAGO | 132.0.0.8/30<br>255.255.255.252 | 132.0.0.9 | 132.0.0.10 | 132.0.0.11 |
| R-ROMANA | 132.0.0.12/30<br>255.255.255.252 | 132.0.0.13 | 132.0.0.14 | 132.0.0.15 |

En HQ, 132.0.0.3 se reserva para la NAT estática y 132.0.0.4–132.0.0.6 quedan libres. El bloque 132.0.0.16/28 queda íntegro para expansión. La Loopback0 del ISP usa 8.8.8.8/32. Los enlaces públicos quedan fuera de OSPF.

###SALIDA  INTERNET Y TRANSPORTE DE LA VPN

Cada borde usa PAT con su IP WAN. El siguiente salto de su ruta por defecto es la IP del ISP en la misma fila. R1_HQ origina la ruta por defecto en OSPF con default-information originate. Cada sucursal usa su salida local para Internet y mantiene por el ISP el alcance a la IP pública del otro extremo del túnel.

Tunnel0 usa 132.0.0.2 ↔ 132.0.0.10 y Tunnel1 usa 132.0.0.2 ↔ 132.0.0.14. Excluir el tráfico privado entre sedes de la política de PAT para conservar las direcciones internas en la VPN. El enunciado especifica IKE con AES, SHA y grupo DH 14 o el mayor que admita la imagen del laboratorio.

### ASIGNICACIONES ESTATICAS HQ, DE LA VLAN 60

| Servidor | IPv4 privada | Función |
| --- | --- | --- |
| DNS | 172.16.29.10 | Resolución interna del dominio de la empresa. |
| DHCP | 172.16.29.11 | Pools de HQ y destino del relay de sus VLAN. |
| Web | 172.16.29.12 | Servicio publicado mediante NAT estática. |
| Correo | 172.16.29.13 | Buzones y acceso interno al servicio de correo. |
| NFS y RADIUS | 172.16.29.14 | Archivos compartidos y autenticación AAA. |
| Syslog, NTP, SNMP y TFTP | 172.16.29.15 | Registros, hora, gestión y copias de configuración. |

El gateway de los seis servidores es 172.16.29.1 y el DNS interno es 172.16.29.10. La publicación web traduce 132.0.0.3 ↔ 172.16.29.12. La VLAN 60 dispone de 27 IP después de reservar las tres de HSRP, suficientes también para nueve servidores si los seis actuales crecen un 40 %.

## ENRUTAMIENTO, GESTION Y CONFIRMACION

### Áreas y router ID

El Word rotula los sectores del dibujo como AREA 0 a AREA 3. Para las interfaces OSPF se sigue la numeración técnica solicitada, con el núcleo de HQ y túneles en área 0, Santiago en área 1 y La Romana en área 2.

| Sede | Equipo y router ID manual |
| --- | --- |
| Santo Domingo | R1_HQ = 1.1.1.1, R2_HQ = 1.1.1.2, R3_HQ = 1.1.1.3, DSW1-HQ = 1.1.1.4 y DSW2-HQ = 1.1.1.5. |
| Santiago | R-SANTIAGO = 2.2.2.1, DSW1-STI = 2.2.2.2 y DSW2-STI = 2.2.2.3. |
| La Romana | R-ROMANA = 3.3.3.1. Los switches multicapa de esta sede conmutan las VLAN en capa 2. |

Los router ID son identificadores lógicos. Activar OSPF con autenticación en cada enlace entre vecinos y en los túneles. Anunciar las VLAN internas con interfaces pasivas. R-SANTIAGO y R-ROMANA son ABR. Los bloques de sede permiten resumir en los límites de área correspondientes.

### USO DE LAS REDES PARA ADMINISTRACION

Las ACL de acceso VTY admiten las subredes de TI y gestión. En HQ son 172.16.28.0/24 y 172.16.29.64/26. En Santiago son 172.16.46.0/24 y 172.16.47.0/27. En La Romana son 172.16.65.128/27 y 172.16.65.160/28. Aplicar SSHv2 con RADIUS 172.16.29.14 y usuario local de respaldo. El servidor de gestión y TFTP usa 172.16.29.15. El script de consulta o respaldo puede acceder a los switches mediante sus IP de gestión.

### PRUEBAS QUE PUEDEN PROBAR LOS DE FUERA (CONFIRMAR QUE LA TOPOLOGIA FUNCIONA)

| Prueba | Resultado esperado |
| --- | --- |
| Concesión DHCP | Una VPC recibe una IP del pool de su VLAN, su máscara, el gateway de la sede y DNS 172.16.29.10. |
| HSRP y rutas | Al apagar el switch activo de una VLAN en HQ o Santiago se recupera acceso por la misma VIP. Verificar vecinos OSPF y rutas privadas entre sedes. |
| VPN entre sedes | Generar tráfico entre una VPC de HQ y otra de la sucursal. Los contadores IPsec del túnel correspondiente aumentan. |
| Internet y web | Hacer ping y traceroute desde las VLAN hacia otra sede, los servidores y 8.8.8.8. Verificar PAT en el borde local y, desde el ISP, el sitio en 132.0.0.3. |
| ACL y servicios | Probar SSH desde TI y desde una VLAN de usuarios. Registrar el permiso y la denegación, y comprobar acceso a DNS y a los servidores autorizados. |

*Las 18 subredes de VLAN con IP, los ocho tránsitos internos, los dos túneles y las tres redes públicas son disjuntos. Los pools admiten los terminales proyectados y excluyen las direcciones fijas. Las pruebas de conectividad corresponden al laboratorio.*
