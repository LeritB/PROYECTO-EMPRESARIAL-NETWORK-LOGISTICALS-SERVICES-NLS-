# SW-ROMANA

**Ubicación:** La Romana

Copia los bloques en orden en la misma sesión de consola. Sustituye los marcadores de contraseña por las claves del laboratorio antes de pegar los comandos.

## Identificación del equipo

```text
enable
configure terminal
hostname SW-ROMANA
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
no ip routing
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
```

## Enlaces troncales

```text
interface Ethernet0/0
 description DSW2-ROM_E0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,99,999
 switchport nonegotiate
 no shutdown
exit
interface Ethernet0/1
 description DSW1-ROM_E0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,99,999
 switchport nonegotiate
 no shutdown
exit
```

## Puertos de acceso

```text
interface Ethernet0/2
 description VPC1-ROM
 switchport mode access
 switchport access vlan 10
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
 switchport port-security
 switchport port-security maximum 1
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 no shutdown
exit
interface Ethernet0/3
 description VPC2-ROM
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
 switchport port-security
 switchport port-security maximum 1
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 no shutdown
exit
interface Ethernet1/0
 description VPC3-ROM
 switchport mode access
 switchport access vlan 30
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
 switchport port-security
 switchport port-security maximum 1
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 no shutdown
exit
```

## Puertos de estacionamiento

```text
interface Ethernet1/1
 description SIN_USO
 switchport mode access
 switchport access vlan 666
 switchport nonegotiate
 shutdown
exit
interface Ethernet1/2
 description SIN_USO
 switchport mode access
 switchport access vlan 666
 switchport nonegotiate
 shutdown
exit
interface Ethernet1/3
 description SIN_USO
 switchport mode access
 switchport access vlan 666
 switchport nonegotiate
 shutdown
exit
```

## Gestión del switch

```text
interface Vlan99
 ip address 172.16.65.164 255.255.255.240
 no shutdown
exit
ip default-gateway 172.16.65.161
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

Archivo de origen: `03-LA-ROMANA/SW-ROMANA/01-BASE-RECONSTRUIDA.txt`.

```text
! SW-ROMANA
! ESTADO: RECONSTRUIDO DEL REGISTRO; NO ES UNA EXPORTACION RUNNING-CONFIG
! Leer 00-LEEME.txt. Aplicar por bloques y detenerse ante el primer error.
! 
! No incluye claves RSA privadas, MAC sticky aprendidas ni datos dinamicos.
! Generar RSA solo si faltan: archivo 02. Guardar despues de comprobar: archivo 90.
```

</details>

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
