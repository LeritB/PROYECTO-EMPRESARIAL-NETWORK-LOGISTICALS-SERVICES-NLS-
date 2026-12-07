# SW-MULTICAPA-STI-2

```text
SW-MULTICAPA-SANTIAGO (2)

Building configuration...

  
Current configuration : 4715 bytes
!
! Last configuration change at 01:43:40 UTC Mon Dec 7 2026 by adminlocal
!
version 15.2
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
service compress-config
!
hostname SW-MULTICAPA-STI-2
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
spanning-tree vlan 10,30,99 priority 28672
spanning-tree vlan 15,20,40 priority 24576
!         
vlan internal allocation policy ascending
!         
vlan 10   
 name CALL_CENTER
!         
vlan 15   
 name VOZ 
!         
vlan 20   
 name VENTAS
!         
vlan 30   
 name ADMINISTRACION
!         
vlan 40   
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
interface Port-channel1
 switchport trunk allowed vlan 10,15,20,30,40,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!         
interface Ethernet0/0
 description HACIA_SW-STI-2_E0/1
 switchport trunk allowed vlan 10,15,20,30,40,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!         
interface Ethernet0/1
 description HACIA_SW-STI-1_E0/1
 switchport trunk allowed vlan 10,15,20,30,40,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!         
interface Ethernet0/2
 description HACIA_SW-STI-3_E0/0
 switchport trunk allowed vlan 10,15,20,30,40,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!         
interface Ethernet0/3
 description ENLACE_A_R-SANTIAGO_E0/1
 no switchport
 ip address 172.16.47.38 255.255.255.252
 ip ospf message-digest-key 1 md5 7 <CLAVE_OSPF>
 ip ospf network point-to-point
 duplex auto
!         
interface Ethernet1/0
!         
interface Ethernet1/1
 switchport trunk allowed vlan 10,15,20,30,40,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!         
interface Ethernet1/2
 switchport trunk allowed vlan 10,15,20,30,40,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!         
interface Ethernet1/3
!         
interface Ethernet2/0
!         
interface Ethernet2/1
!         
interface Ethernet2/2
!         
interface Ethernet2/3
!         
interface Vlan10
 description CALL_CENTER
 ip address 172.16.32.3 255.255.252.0
 standby version 2
 standby 10 ip 172.16.32.1
 standby 10 preempt
!         
interface Vlan15
 description VOZ
 ip address 172.16.36.3 255.255.252.0
 standby version 2
 standby 15 ip 172.16.36.1
 standby 15 priority 110
 standby 15 preempt
!         
interface Vlan20
 description VENTAS
 ip address 172.16.40.3 255.255.252.0
 standby version 2
 standby 20 ip 172.16.40.1
 standby 20 priority 110
 standby 20 preempt
!         
interface Vlan30
 description ADMINISTRACION
 ip address 172.16.44.3 255.255.254.0
 standby version 2
 standby 30 ip 172.16.44.1
 standby 30 preempt
!         
interface Vlan40
 description TI
 ip address 172.16.46.3 255.255.255.0
 standby version 2
 standby 40 ip 172.16.46.1
 standby 40 priority 110
 standby 40 preempt
!         
interface Vlan99
 description GESTION
 ip address 172.16.47.3 255.255.255.224
 standby version 2
 standby 99 ip 172.16.47.1
 standby 99 preempt
!         
router ospf 1
 router-id 2.2.2.3
 area 1 authentication message-digest
 passive-interface default
 no passive-interface Ethernet0/3
 network 172.16.32.0 0.0.15.255 area 1
!         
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
