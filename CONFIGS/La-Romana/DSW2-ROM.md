# DSW2-ROM

**Ubicación:** La Romana

Copia los bloques en orden en la misma sesión de consola. Sustituye los marcadores de contraseña por las claves del laboratorio antes de pegar los comandos.

## Identificación del equipo

```text
enable
configure terminal
hostname DSW2-ROM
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
```

## Enrutamiento IP

```text
ip routing
```

## VLAN y modo VTP

```text
vtp mode transparent
vlan 10
 name OFICINA_GENERAL
exit
vlan 20
 name VENTAS
exit
vlan 30
 name TI
exit
vlan 99
 name GESTION
exit
vlan 666
 name ESTACIONAMIENTO
exit
vlan 999
 name NATIVA
exit
```

## Rapid PVST+

```text
spanning-tree mode rapid-pvst
spanning-tree vlan 20,30 root primary
spanning-tree vlan 10,99 root secondary
```

## Reenvío de paquetes (CEF)

```text
no ip cef
```

## Enlaces troncales

```text
interface Ethernet0/0
 description SW-ROMANA
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,99,999
 switchport nonegotiate
 spanning-tree guard root
 no shutdown
exit
```

## EtherChannel con LACP

### Puertos físicos

```text
interface Ethernet1/1
 description LACP_OTRO_DSW
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,99,999
 switchport nonegotiate
 channel-group 1 mode active
 no shutdown
exit
interface Ethernet1/2
 description LACP_OTRO_DSW
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,99,999
 switchport nonegotiate
 channel-group 1 mode active
 no shutdown
exit
interface Ethernet1/3
 description LACP_OTRO_DSW
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,99,999
 switchport nonegotiate
 channel-group 1 mode active
 no shutdown
exit
```

### Interfaz lógica Port-channel1

```text
interface Port-channel1
 description LACP_OTRO_DSW
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,99,999
 switchport nonegotiate
 no shutdown
exit
```

## Interfaces VLAN y HSRP

### VLAN 10 · OFICINA_GENERAL

```text
interface Vlan10
 description OFICINA_GENERAL
 ip address 172.16.64.3 255.255.255.0
 standby version 2
 standby 10 ip 172.16.64.1
 standby 10 priority 100
 standby 10 preempt
 ip ospf 1 area 2
 ip helper-address 172.16.65.181
 no shutdown
exit
```

### VLAN 20 · VENTAS

```text
interface Vlan20
 description VENTAS
 ip address 172.16.65.3 255.255.255.128
 standby version 2
 standby 20 ip 172.16.65.1
 standby 20 priority 110
 standby 20 preempt
 ip ospf 1 area 2
 ip helper-address 172.16.65.181
 no shutdown
exit
```

### VLAN 30 · TI

```text
interface Vlan30
 description TI
 ip address 172.16.65.131 255.255.255.224
 standby version 2
 standby 30 ip 172.16.65.129
 standby 30 priority 110
 standby 30 preempt
 ip ospf 1 area 2
 ip helper-address 172.16.65.181
 no shutdown
exit
```

### VLAN 99 · GESTION

```text
interface Vlan99
 description GESTION
 ip address 172.16.65.163 255.255.255.240
 standby version 2
 standby 99 ip 172.16.65.161
 standby 99 priority 100
 standby 99 preempt
 ip ospf 1 area 2
 no shutdown
exit
```

## Puertos de estacionamiento

```text
interface Ethernet0/1
 description SIN_USO
 switchport mode access
 switchport access vlan 666
 switchport nonegotiate
 shutdown
exit
interface Ethernet0/2
 description SIN_USO
 switchport mode access
 switchport access vlan 666
 switchport nonegotiate
 shutdown
exit
interface Ethernet1/0
 description SIN_USO
 switchport mode access
 switchport access vlan 666
 switchport nonegotiate
 shutdown
exit
```

## Enlaces internos de capa 3

```text
interface Ethernet0/3
 description R-ROMANA
 no switchport
 ip address 172.16.65.182 255.255.255.252
 ip ospf network point-to-point
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf 1 area 2
 no shutdown
exit
```

## Enrutamiento OSPF

```text
router ospf 1
 router-id 3.3.3.3
 passive-interface default
 no passive-interface Ethernet0/3
exit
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

Archivo de origen: `03-LA-ROMANA/DSW2-ROM/01-BASE-RECONSTRUIDA.txt`.

```text
! DSW2-ROM
! ESTADO: RECONSTRUIDO DEL REGISTRO; NO ES UNA EXPORTACION RUNNING-CONFIG
! Leer 00-LEEME.txt. Aplicar por bloques y detenerse ante el primer error.
! 
! No incluye claves RSA privadas, MAC sticky aprendidas ni datos dinamicos.
! Generar RSA solo si faltan: archivo 02. Guardar despues de comprobar: archivo 90.
```

</details>

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
