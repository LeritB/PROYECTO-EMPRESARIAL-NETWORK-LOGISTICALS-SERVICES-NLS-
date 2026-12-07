# SW-STI-2

```text
SW2 SANTIAGO

Building configuration...

  
Current configuration : 2577 bytes
!
! Last configuration change at 01:04:09 UTC Mon Dec 7 2026 by adminlocal
!
version 15.2
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
service compress-config
!
hostname SW-STI-2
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
vlan 20   
 name VENTAS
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
 switchport trunk allowed vlan 20,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!         
interface Ethernet0/1
 switchport trunk allowed vlan 20,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!         
interface Ethernet0/2
 description VPC2-STI
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 switchport port-security mac-address sticky 0050.7966.6826
 switchport port-security
 spanning-tree portfast edge
 spanning-tree bpduguard enable
!         
interface Ethernet0/3
 description SIN_USO
 switchport access vlan 666
 switchport mode access
 shutdown 
!         
interface Vlan99
 description GESTION
 ip address 172.16.47.5 255.255.255.224
!         
ip default-gateway 172.16.47.1
ip forward-protocol nd
!         
no ip http server
no ip http secure-server
!         
ip ssh version 2
!         
ip access-list standard NLS-VTY-ADMIN
 remark TI_HQ
 permit 172.16.28.0 0.0.0.255
 remark GESTION_HQ
 permit 172.16.29.64 0.0.0.63
 remark TI_SANTIAGO
 permit 172.16.46.0 0.0.0.255
 remark GESTION_SANTIAGO
 permit 172.16.47.0 0.0.0.31
 remark TI_ROMANA
 permit 172.16.65.128 0.0.0.31
 remark GESTION_ROMANA
 permit 172.16.65.160 0.0.0.15
 deny   any log
!         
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
 access-class NLS-VTY-ADMIN in
 authorization exec SSH-LOCAL
 login authentication SSH-LOCAL
 transport input ssh
!         
!         
end       
          
```
