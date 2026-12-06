# SW2-HQ

**Ubicación:** Santo Domingo · Sede central (HQ)

Copia los bloques en orden en la misma sesión de consola. Sustituye los marcadores de contraseña por las claves del laboratorio antes de pegar los comandos.

## Identificación del equipo

```text
enable
configure terminal
hostname SW2-HQ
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
```

## Enlaces troncales

```text
interface Ethernet0/0
 description UPLINK_DISTRIBUCION
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport nonegotiate
 no shutdown
exit
interface Ethernet0/1
 description UPLINK_DISTRIBUCION
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport nonegotiate
 no shutdown
exit
```

## Puertos de acceso

```text
interface Ethernet0/2
 description VPC2-HQ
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
```

## Puertos de estacionamiento

```text
interface Ethernet0/3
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
 ip address 172.16.29.69 255.255.255.192
 no shutdown
exit
ip default-gateway 172.16.29.65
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

Archivo de origen: `01-HQ/SW2-HQ/01-BASE-RECONSTRUIDA.txt`.

```text
! SW2-HQ
! ESTADO: RECONSTRUIDO DEL REGISTRO; NO ES UNA EXPORTACION RUNNING-CONFIG
! Leer 00-LEEME.txt. Aplicar por bloques y detenerse ante el primer error.
! 
! No incluye claves RSA privadas, MAC sticky aprendidas ni datos dinamicos.
! Generar RSA solo si faltan: archivo 02. Guardar despues de comprobar: archivo 90.
```

</details>

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
