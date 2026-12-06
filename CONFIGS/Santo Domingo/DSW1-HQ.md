# DSW1-HQ

**Ubicación:** Santo Domingo · Sede central (HQ)

Copia los bloques en orden en la misma sesión de consola. Sustituye los marcadores de contraseña por las claves del laboratorio antes de pegar los comandos.

## Identificación del equipo

```text
enable
configure terminal
hostname DSW1-HQ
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
 name CALL_CENTER
exit
vlan 15
 name VOZ
exit
vlan 20
 name VENTAS
exit
vlan 30
 name ADMINISTRACION
exit
vlan 40
 name GERENCIA_RRHH
exit
vlan 50
 name TI
exit
vlan 60
 name SERVICIOS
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
spanning-tree vlan 10,30,50,99 priority 4096
spanning-tree vlan 15,20,40,60 priority 8192
```

## Reenvío de paquetes (CEF)

```text
no ip cef
```

## Enlaces troncales

```text
interface Ethernet2/0
 description SW1-HQ_E0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport nonegotiate
 spanning-tree guard root
 no shutdown
exit
interface Ethernet0/0
 description SW2-HQ_E0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport nonegotiate
 spanning-tree guard root
 no shutdown
exit
interface Ethernet0/2
 description SW3-HQ_E0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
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
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport nonegotiate
 channel-group 1 mode active
 no shutdown
exit
interface Ethernet1/2
 description LACP_OTRO_DSW
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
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
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport nonegotiate
 no shutdown
exit
```

## Interfaces VLAN y HSRP

### VLAN 10 · CALL_CENTER

```text
interface Vlan10
 description CALL_CENTER
 ip address 172.16.8.2 255.255.248.0
 standby version 2
 standby 10 ip 172.16.8.1
 standby 10 priority 110
 standby 10 preempt
 ip ospf 1 area 0
 ip helper-address 172.16.29.34
 no shutdown
exit
```

### VLAN 15 · VOZ

```text
interface Vlan15
 description VOZ
 ip address 172.16.16.2 255.255.248.0
 standby version 2
 standby 15 ip 172.16.16.1
 standby 15 priority 100
 standby 15 preempt
 ip ospf 1 area 0
 ip helper-address 172.16.29.34
 no shutdown
exit
```

### VLAN 20 · VENTAS

```text
interface Vlan20
 description VENTAS
 ip address 172.16.4.2 255.255.252.0
 standby version 2
 standby 20 ip 172.16.4.1
 standby 20 priority 100
 standby 20 preempt
 ip ospf 1 area 0
 ip helper-address 172.16.29.34
 no shutdown
exit
```

### VLAN 30 · ADMINISTRACION

```text
interface Vlan30
 description ADMINISTRACION
 ip address 172.16.24.2 255.255.254.0
 standby version 2
 standby 30 ip 172.16.24.1
 standby 30 priority 110
 standby 30 preempt
 ip ospf 1 area 0
 ip helper-address 172.16.29.34
 no shutdown
exit
```

### VLAN 40 · GERENCIA_RRHH

```text
interface Vlan40
 description GERENCIA_RRHH
 ip address 172.16.26.2 255.255.254.0
 standby version 2
 standby 40 ip 172.16.26.1
 standby 40 priority 100
 standby 40 preempt
 ip ospf 1 area 0
 ip helper-address 172.16.29.34
 no shutdown
exit
```

### VLAN 50 · TI

```text
interface Vlan50
 description TI
 ip address 172.16.28.2 255.255.255.0
 standby version 2
 standby 50 ip 172.16.28.1
 standby 50 priority 110
 standby 50 preempt
 ip ospf 1 area 0
 ip helper-address 172.16.29.34
 no shutdown
exit
```

### VLAN 60 · SERVICIOS

```text
interface Vlan60
 description SERVICIOS
 ip address 172.16.29.2 255.255.255.224
 standby version 2
 standby 60 ip 172.16.29.1
 standby 60 priority 100
 standby 60 preempt
 ip ospf 1 area 0
 no shutdown
exit
```

### VLAN 99 · GESTION

```text
interface Vlan99
 description GESTION
 ip address 172.16.29.66 255.255.255.192
 standby version 2
 standby 99 ip 172.16.29.65
 standby 99 priority 110
 standby 99 preempt
 ip ospf 1 area 0
 no shutdown
exit
```

## Enlaces internos de capa 3

```text
interface Ethernet0/3
 description R2_HQ
 no switchport
 ip address 172.16.31.10 255.255.255.252
 ip ospf network point-to-point
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf 1 area 0
 no shutdown
exit
interface Ethernet0/1
 description R3_HQ
 no switchport
 ip address 172.16.31.18 255.255.255.252
 ip ospf network point-to-point
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf 1 area 0
 no shutdown
exit
```

## Enrutamiento OSPF

```text
router ospf 1
 router-id 1.1.1.4
 passive-interface default
 no passive-interface Ethernet0/3
 no passive-interface Ethernet0/1
exit
```

## Autenticación con RADIUS

```text
radius server NLS
 address ipv4 172.16.29.42 auth-port 1812 acct-port 1813
 key <CLAVE_RADIUS>
exit
ip radius source-interface Vlan99
aaa authentication login SSH-NLS group radius local
aaa authorization exec SSH-NLS group radius local
```

## Acceso por SSH

```text
ip ssh version 2
```

## Líneas VTY y salida

```text
line vty 0 4
 login authentication SSH-NLS
 authorization exec SSH-NLS
 transport input ssh
 exec-timeout 10 0
exit
end
```

<details>
<summary>Fuente y notas del compañero</summary>

Archivo de origen: `01-HQ/DSW1-HQ/01-BASE-RECONSTRUIDA.txt`.

```text
! DSW1-HQ
! ESTADO: RECONSTRUIDO DEL REGISTRO; NO ES UNA EXPORTACION RUNNING-CONFIG
! Leer 00-LEEME.txt. Aplicar por bloques y detenerse ante el primer error.
! Puertos HQ segun mapa documentado; cotejar con show cdp neighbors antes de reconstruir.
! No incluye claves RSA privadas, MAC sticky aprendidas ni datos dinamicos.
! Generar RSA solo si faltan: archivo 02. Guardar despues de comprobar: archivo 90.
```

</details>

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
