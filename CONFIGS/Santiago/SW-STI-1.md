# SW-STI-1

**Ubicación:** Santiago

Copia los bloques en orden en la misma sesión de consola. Sustituye los marcadores de contraseña por las claves del laboratorio antes de pegar los comandos.

## Identificación del equipo

```text
enable
configure terminal
hostname SW-STI-1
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
```

## Enlaces troncales

```text
interface range e0/0 - 1
 description Uplinks troncales hacia multicapas Santiago
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport nonegotiate
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,99,999
 no shutdown
exit
```

## Puertos de acceso

```text
interface e0/2
 description VPC1-STI
 switchport mode access
 switchport access vlan 10
 switchport nonegotiate
 switchport port-security
 switchport port-security maximum 1
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
exit
```

## Enrutamiento IP

```text
no ip routing
```

## Gestión del switch

```text
interface vlan 99
 ip address 172.16.47.4 255.255.255.224
 no shutdown
exit
ip default-gateway 172.16.47.1
end
```

## Puertos de estacionamiento

```text
configure terminal
interface e0/3
 description SIN_USO
 switchport mode access
 switchport access vlan 666
 switchport nonegotiate
 shutdown
exit
end
```

## Descripción de los enlaces

```text
configure terminal
interface e0/0
 description Hacia SW-MULTICAPA-STI-1 e0/0
exit
interface e0/1
 description Hacia SW-MULTICAPA-STI-2 e0/1
exit
end
```

## Acceso por SSH

```text
configure terminal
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

Archivo de origen: `02-SANTIAGO/SW-STI-1/01-BASE-RECONSTRUIDA.txt`.

```text
! SW-STI-1
! ESTADO: RECONSTRUIDO DEL REGISTRO; NO ES UNA EXPORTACION RUNNING-CONFIG
! Leer 00-LEEME.txt. Aplicar por bloques y detenerse ante el primer error.
! Santiago actualizado con VPN y no ip cef de ambos multicapa. NAT separado de la base.
! No incluye claves RSA privadas, MAC sticky aprendidas ni datos dinamicos.
! Generar RSA solo si faltan: archivo 02. Guardar despues de comprobar: archivo 90.
```

</details>

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
