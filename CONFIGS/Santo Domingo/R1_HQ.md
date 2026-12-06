# R1_HQ

**Ubicación:** Santo Domingo · Sede central (HQ)

Copia los bloques en orden en la misma sesión de consola. Sustituye los marcadores de contraseña por las claves del laboratorio antes de pegar los comandos.

## Identificación del equipo

```text
enable
configure terminal
hostname R1_HQ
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
interface Ethernet0/0
 description HACIA_R2_HQ_E0/2
 ip address 172.16.31.1 255.255.255.252
 ip ospf network point-to-point
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf 1 area 0
 no shutdown
exit
interface Ethernet0/1
 description HACIA_R3_HQ_E0/2
 ip address 172.16.31.5 255.255.255.252
 ip ospf network point-to-point
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf 1 area 0
 no shutdown
exit
```

## Enlace con el ISP

```text
interface Ethernet0/2
 description HACIA_ISP_E0/0
 ip address 132.0.0.2 255.255.255.252
 no shutdown
exit
```

## Enlaces con los servidores

### DHCP · E0/3

```text
interface Ethernet0/3
 description DHCP
 ip address 172.16.29.33 255.255.255.252
 no shutdown
exit
interface Ethernet0/3
 ip ospf 1 area 0
exit
```

### DNS, web y correo · E1/0

```text
interface Ethernet1/0
 description DNS_WEB_CORREO
 ip address 172.16.29.37 255.255.255.252
 no shutdown
exit
interface Ethernet1/0
 ip ospf 1 area 0
exit
```

### AAA · E1/1

```text
interface Ethernet1/1
 description AAA
 ip address 172.16.29.41 255.255.255.252
 no shutdown
exit
interface Ethernet1/1
 ip ospf 1 area 0
exit
```

## Ruta por defecto

```text
ip route 0.0.0.0 0.0.0.0 132.0.0.1
```

## Reenvío de paquetes (CEF)

```text
no ip cef
```

## Política IKE y claves precompartidas

```text
crypto isakmp policy 10
 encryption aes 256
 hash sha
 authentication pre-share
 group 14
 lifetime 86400
exit
crypto isakmp key <CLAVE_VPN> address 132.0.0.10
crypto isakmp key <CLAVE_VPN> address 132.0.0.14
```

## Protección IPsec

```text
crypto ipsec transform-set NLS-GRE esp-aes 256 esp-sha-hmac
 mode transport
exit
crypto ipsec profile NLS-IPSEC
 set transform-set NLS-GRE
exit
```

## Túneles GRE sobre IPsec

### Tunnel0

```text
interface Tunnel0
 description VPN_GRE_IPSEC_132.0.0.10
 ip address 172.16.255.1 255.255.255.252
 ip mtu 1400
 ip tcp adjust-mss 1360
 tunnel source Ethernet0/2
 tunnel destination 132.0.0.10
 tunnel mode gre ip
 tunnel protection ipsec profile NLS-IPSEC
 ip ospf network point-to-point
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf 1 area 0
 no shutdown
exit
```

### Tunnel1

```text
interface Tunnel1
 description VPN_GRE_IPSEC_132.0.0.14
 ip address 172.16.255.5 255.255.255.252
 ip mtu 1400
 ip tcp adjust-mss 1360
 tunnel source Ethernet0/2
 tunnel destination 132.0.0.14
 tunnel mode gre ip
 tunnel protection ipsec profile NLS-IPSEC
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
 router-id 1.1.1.1
 passive-interface default
 no passive-interface Ethernet0/0
 no passive-interface Ethernet0/1
 no passive-interface Tunnel0
 no passive-interface Tunnel1
exit
```

## Autenticación con RADIUS

```text
radius server NLS
 address ipv4 172.16.29.42 auth-port 1812 acct-port 1813
 key <CLAVE_RADIUS>
exit
ip radius source-interface Ethernet1/1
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

Archivo de origen: `01-HQ/R1_HQ/01-BASE-RECONSTRUIDA.txt`.

```text
! R1_HQ
! ESTADO: RECONSTRUIDO DEL REGISTRO; NO ES UNA EXPORTACION RUNNING-CONFIG
! Leer 00-LEEME.txt. Aplicar por bloques y detenerse ante el primer error.
! no ip cef fue introducido durante diagnostico NAT; no acredita que NAT funcione.
! No incluye claves RSA privadas, MAC sticky aprendidas ni datos dinamicos.
! Generar RSA solo si faltan: archivo 02. Guardar despues de comprobar: archivo 90.
```

</details>

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
