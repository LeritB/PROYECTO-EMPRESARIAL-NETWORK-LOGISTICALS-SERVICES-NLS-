# R3_HQ

**Ubicación:** Santo Domingo · Sede central (HQ)

Copia los bloques en orden en la misma sesión de consola. Sustituye los marcadores de contraseña por las claves del laboratorio antes de pegar los comandos.

## Identificación del equipo

```text
enable
configure terminal
hostname R3_HQ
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

## Enlaces internos de capa 3

```text
interface Ethernet0/2
 description R1_HQ
 ip address 172.16.31.6 255.255.255.252
 ip ospf network point-to-point
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf 1 area 0
 no shutdown
exit
interface Ethernet1/0
 description DSW1-HQ
 ip address 172.16.31.17 255.255.255.252
 ip ospf network point-to-point
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf 1 area 0
 no shutdown
exit
interface Ethernet0/0
 description DSW2-HQ
 ip address 172.16.31.21 255.255.255.252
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
 router-id 1.1.1.3
 passive-interface default
 no passive-interface Ethernet0/2
 no passive-interface Ethernet1/0
 no passive-interface Ethernet0/0
exit
```

## Autenticación con RADIUS

```text
radius server NLS
 address ipv4 172.16.29.42 auth-port 1812 acct-port 1813
 key <CLAVE_RADIUS>
exit
ip radius source-interface Ethernet0/2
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

Archivo de origen: `01-HQ/R3_HQ/01-BASE-RECONSTRUIDA.txt`.

```text
! R3_HQ
! ESTADO: RECONSTRUIDO DEL REGISTRO; NO ES UNA EXPORTACION RUNNING-CONFIG
! Leer 00-LEEME.txt. Aplicar por bloques y detenerse ante el primer error.
! 
! No incluye claves RSA privadas, MAC sticky aprendidas ni datos dinamicos.
! Generar RSA solo si faltan: archivo 02. Guardar despues de comprobar: archivo 90.
```

</details>

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
