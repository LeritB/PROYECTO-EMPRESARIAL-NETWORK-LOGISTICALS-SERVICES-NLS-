# SW-MULTICAPA-STI-1

**Ubicación:** Santiago

Copia los bloques en orden en la misma sesión de consola. Sustituye los marcadores de contraseña por las claves del laboratorio antes de pegar los comandos.

## Identificación del equipo

```text
enable
configure terminal
hostname SW-MULTICAPA-STI-1
no ip domain-lookup
```

## Acceso local y contraseñas

```text
service password-encryption
username adminlocal privilege 15 secret <CLAVE_LOCAL>
aaa new-model
aaa authentication login CONSOLA local
aaa authentication login SSH-LOCAL local
aaa authorization exec SSH-LOCAL local
```

## Mensaje de acceso

```text
banner motd #Acceso exclusivo a personal autorizado de NLS.#
```

## Nombre de dominio

```text
ip domain-name nls.com.do
```

## Consola

```text
line console 0
 login authentication CONSOLA
 exec-timeout 10 0
 logging synchronous
exit
end
```

## VLAN y modo VTP

```text
configure terminal
vtp mode transparent
vlan 10
 name CALL_CENTER
vlan 15
 name VOZ
vlan 20
 name VENTAS
vlan 30
 name ADMINISTRACION
vlan 40
 name TI
vlan 99
 name GESTION
vlan 666
 name ESTACIONAMIENTO
vlan 999
 name NATIVA
exit
```

## Rapid PVST+

```text
spanning-tree mode rapid-pvst
spanning-tree vlan 10,30,99 root primary
spanning-tree vlan 15,20,40 root secondary
```

## Enlaces troncales

```text
interface range e0/0 - 2
 description Troncal hacia switches de acceso Santiago
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport nonegotiate
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,99,999
 spanning-tree guard root
 no shutdown
exit
```

## EtherChannel con LACP

### Puertos físicos

```text
interface range e1/1 - 2
 description EtherChannel LACP hacia SW-MULTICAPA SANTIAGO (2)
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport nonegotiate
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,99,999
 channel-group 1 mode active
 no shutdown
exit
```

### Interfaz lógica port-channel 1

```text
interface port-channel 1
 description EtherChannel hacia SW-MULTICAPA SANTIAGO (2)
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport nonegotiate
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,99,999
end
```

## Enrutamiento IP

```text
configure terminal
ip routing
```

## Interfaces VLAN y HSRP

### VLAN 10 · CALL_CENTER

```text
interface vlan 10
 description CALL_CENTER
 ip address 172.16.32.2 255.255.252.0
 standby version 2
 standby 10 ip 172.16.32.1
 standby 10 priority 110
 standby 10 preempt
 no shutdown
```

### VLAN 15 · VOZ

```text
interface vlan 15
 description VOZ
 ip address 172.16.36.2 255.255.252.0
 standby version 2
 standby 15 ip 172.16.36.1
 standby 15 priority 100
 standby 15 preempt
 no shutdown
```

### VLAN 20 · VENTAS

```text
interface vlan 20
 description VENTAS
 ip address 172.16.40.2 255.255.252.0
 standby version 2
 standby 20 ip 172.16.40.1
 standby 20 priority 100
 standby 20 preempt
 no shutdown
```

### VLAN 30 · ADMINISTRACION

```text
interface vlan 30
 description ADMINISTRACION
 ip address 172.16.44.2 255.255.254.0
 standby version 2
 standby 30 ip 172.16.44.1
 standby 30 priority 110
 standby 30 preempt
 no shutdown
```

### VLAN 40 · TI

```text
interface vlan 40
 description TI
 ip address 172.16.46.2 255.255.255.0
 standby version 2
 standby 40 ip 172.16.46.1
 standby 40 priority 100
 standby 40 preempt
 no shutdown
```

### VLAN 99 · GESTION

```text
interface vlan 99
 description GESTION
 ip address 172.16.47.2 255.255.255.224
 standby version 2
 standby 99 ip 172.16.47.1
 standby 99 priority 110
 standby 99 preempt
 no shutdown
exit
```

## DHCP

### Exclusiones

```text
ip dhcp excluded-address 172.16.32.1 172.16.32.3
ip dhcp excluded-address 172.16.36.1 172.16.36.3
ip dhcp excluded-address 172.16.40.1 172.16.40.3
ip dhcp excluded-address 172.16.44.1 172.16.44.3
ip dhcp excluded-address 172.16.46.1 172.16.46.3
```

### Pool STI_VLAN10

```text
ip dhcp pool STI_VLAN10
 network 172.16.32.0 255.255.252.0
 default-router 172.16.32.1
 dns-server 172.16.29.38
 domain-name nls.com.do
```

### Pool STI_VLAN15

```text
ip dhcp pool STI_VLAN15
 network 172.16.36.0 255.255.252.0
 default-router 172.16.36.1
 dns-server 172.16.29.38
 domain-name nls.com.do
```

### Pool STI_VLAN20

```text
ip dhcp pool STI_VLAN20
 network 172.16.40.0 255.255.252.0
 default-router 172.16.40.1
 dns-server 172.16.29.38
 domain-name nls.com.do
```

### Pool STI_VLAN30

```text
ip dhcp pool STI_VLAN30
 network 172.16.44.0 255.255.254.0
 default-router 172.16.44.1
 dns-server 172.16.29.38
 domain-name nls.com.do
```

### Pool STI_VLAN40

```text
ip dhcp pool STI_VLAN40
 network 172.16.46.0 255.255.255.0
 default-router 172.16.46.1
 dns-server 172.16.29.38
 domain-name nls.com.do
end
```

## Enlaces internos de capa 3

```text
configure terminal
interface e0/3
 description Enlace hacia R-SANTIAGO
 no switchport
 ip address 172.16.47.34 255.255.255.252
 ip ospf network point-to-point
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 no shutdown
exit
```

## Enrutamiento OSPF

```text
router ospf 1
 router-id 2.2.2.2
 area 1 authentication message-digest
 network 172.16.32.0 0.0.15.255 area 1
 passive-interface default
 no passive-interface e0/3
end
```

## Descripción de los enlaces

```text
configure terminal
interface e0/0
 description Hacia SW-STI-1 e0/0
exit
interface e0/1
 description Hacia SW-STI-2 e0/0
exit
interface e0/2
 description Hacia SW-STI-3 e0/1
exit
end
```

## Reenvío de paquetes (CEF)

```text
configure terminal
no ip cef
```

## Acceso por SSH

```text
ip ssh version 2
```

## Líneas VTY y salida

```text
line vty 0 4
 login authentication SSH-LOCAL
 authorization exec SSH-LOCAL
 transport input ssh
 exec-timeout 10 0
exit
end
```

<details>
<summary>Fuente y notas del compañero</summary>

Archivo de origen: `02-SANTIAGO/SW-MULTICAPA-STI-1/01-BASE-RECONSTRUIDA.txt`.

```text
! SW-MULTICAPA-STI-1
! ESTADO: RECONSTRUIDO DEL REGISTRO; NO ES UNA EXPORTACION RUNNING-CONFIG
! Leer 00-LEEME.txt. Aplicar por bloques y detenerse ante el primer error.
! Santiago actualizado con VPN y no ip cef de ambos multicapa. NAT separado de la base.
! No incluye claves RSA privadas, MAC sticky aprendidas ni datos dinamicos.
! Generar RSA solo si faltan: archivo 02. Guardar despues de comprobar: archivo 90.
```

</details>

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
