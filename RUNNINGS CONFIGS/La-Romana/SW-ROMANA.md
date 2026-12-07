# SW-ROMANA

```text
SW-ROMANA

Building configuration...

  
Current configuration : 3478 bytes
!
! Last configuration change at 18:15:54 UTC Sun Dec 6 2026 by adminlocal
!
version 15.2
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
service compress-config
!
hostname SW-ROMANA
!
boot-start-marker
boot-end-marker
!
!
!
username adminlocal privilege 15 secret 5 <CLAVE_LOCAL>
aaa new-model
!
!
aaa authentication login CONSOLA local
aaa authentication login SSH-LOCAL local
aaa authorization exec SSH-LOCAL local 
!         
!         
!         
!         
!         
!         
aaa session-id common
!         
!         
!         
!         
!         
vtp mode transparent
no ip routing
!         
!         
!         
no ip domain-lookup
ip domain-name nls.com.do
no ip cef 
no ipv6 cef
!         
!         
!         
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!         
vlan internal allocation policy ascending
!         
vlan 10   
 name OFICINA_GENERAL
!         
vlan 20   
 name VENTAS
!         
vlan 30   
 name TI  
!         
vlan 99   
 name GESTION
!         
vlan 666  
 name ESTACIONAMIENTO
!         
vlan 999  
 name NATIVA
!         
!         
!         
!         
!         
!         
!         
!         
!         
!         
!         
!         
!         
!         
interface Ethernet0/0
 description HACIA_DSW2-ROM_E0/0
 switchport trunk allowed vlan 10,20,30,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!         
interface Ethernet0/1
 description HACIA_DSW1-ROM_E0/0
 switchport trunk allowed vlan 10,20,30,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!         
interface Ethernet0/2
 description VPC1-ROM
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 switchport port-security mac-address sticky 0050.7966.6828
 switchport port-security
 spanning-tree portfast edge
 spanning-tree bpduguard enable
!         
interface Ethernet0/3
 description VPC2-ROM
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 switchport port-security mac-address sticky 0050.7966.682b
 switchport port-security
 spanning-tree portfast edge
 spanning-tree bpduguard enable
!         
interface Ethernet1/0
 description VPC3-ROM
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 switchport port-security mac-address sticky 0050.7966.682c
 switchport port-security
 spanning-tree portfast edge
 spanning-tree bpduguard enable
!         
interface Ethernet1/1
 description SIN_USO
 switchport access vlan 666
 switchport mode access
 switchport nonegotiate
 shutdown 
!         
interface Ethernet1/2
 description SIN_USO
 switchport access vlan 666
 switchport mode access
 switchport nonegotiate
 shutdown 
!         
interface Ethernet1/3
 description SIN_USO
 switchport access vlan 666
 switchport mode access
 switchport nonegotiate
 shutdown 
!         
interface Vlan99
 description GESTION
 ip address 172.16.65.164 255.255.255.240
!         
ip default-gateway 172.16.65.161
ip forward-protocol nd
!         
no ip http server
no ip http secure-server
!         
ip ssh version 2
!         
ip access-list standard ACL-VTY-ROM
 permit 172.16.65.128 0.0.0.31
 permit 172.16.65.160 0.0.0.15
 deny   any log
!         
!         
!         
!         
!         
!         
control-plane
!         
banner motd ^CAcceso exclusivo a personal autorizado de NLS.^C
!         
line con 0
 logging synchronous
 login authentication CONSOLA
line aux 0
line vty 0 4
 access-class ACL-VTY-ROM in
 authorization exec SSH-LOCAL
 login authentication SSH-LOCAL
 transport input ssh
!         
!         
end
```
