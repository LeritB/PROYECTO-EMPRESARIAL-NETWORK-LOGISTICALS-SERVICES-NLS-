# DSW1-ROM

```text
SW-MUTLICAPA ROMANA (1) 

Building configuration...

  
Current configuration : 4892 bytes
!
! Last configuration change at 18:26:52 UTC Sun Dec 6 2026 by adminlocal
!
version 15.2
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
service compress-config
!
hostname DSW1-ROM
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
ip cef    
no ipv6 cef
!         
!         
!         
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 10,99 priority 24576
spanning-tree vlan 20,30 priority 28672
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
interface Port-channel1
 description LACP_HACIA_DSW2-ROM
 switchport trunk allowed vlan 10,20,30,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!         
interface Ethernet0/0
 description HACIA_SW-ROMANA_E0/1
 switchport trunk allowed vlan 10,20,30,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!         
interface Ethernet0/1
 description SIN_USO
 switchport access vlan 666
 switchport mode access
 switchport nonegotiate
 shutdown 
!         
interface Ethernet0/2
 description SIN_USO
 switchport access vlan 666
 switchport mode access
 switchport nonegotiate
 shutdown 
!         
interface Ethernet0/3
 description HACIA_R-ROMANA_E0/0
 no switchport
 ip address 172.16.65.178 255.255.255.252
 ip ospf message-digest-key 1 md5 7 <CLAVE_OSPF>
 ip ospf network point-to-point
 duplex auto
!         
interface Ethernet1/0
 description SIN_USO
 switchport access vlan 666
 switchport mode access
 switchport nonegotiate
 shutdown 
!         
interface Ethernet1/1
 switchport trunk allowed vlan 10,20,30,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!         
interface Ethernet1/2
 switchport trunk allowed vlan 10,20,30,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!         
interface Ethernet1/3
 switchport trunk allowed vlan 10,20,30,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!         
interface Vlan10
 description OFICINA_GENERAL
 ip address 172.16.64.2 255.255.255.0
 ip access-group ACL-INTERVLAN-ROM in
 ip helper-address 172.16.65.177 
 standby version 2
 standby 10 ip 172.16.64.1
 standby 10 priority 110
 standby 10 preempt
!         
interface Vlan20
 description VENTAS
 ip address 172.16.65.2 255.255.255.128
 ip access-group ACL-INTERVLAN-ROM in
 ip helper-address 172.16.65.177 
 standby version 2
 standby 20 ip 172.16.65.1
 standby 20 preempt
!         
interface Vlan30
 description TI
 ip address 172.16.65.130 255.255.255.224
 ip helper-address 172.16.65.177 
 standby version 2
 standby 30 ip 172.16.65.129
 standby 30 preempt
!         
interface Vlan99
 description GESTION
 ip address 172.16.65.162 255.255.255.240
 standby version 2
 standby 99 ip 172.16.65.161
 standby 99 priority 110
 standby 99 preempt
!         
router ospf 1
 router-id 3.3.3.2
 area 2 authentication message-digest
 passive-interface default
 no passive-interface Ethernet0/3
 network 172.16.64.0 0.0.1.255 area 2
!         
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
ip access-list extended ACL-INTERVLAN-ROM
 permit udp any any eq bootps
 permit udp any host 172.16.29.38 eq domain
 permit tcp any host 172.16.29.38 eq domain
 permit tcp any host 172.16.29.38 eq www
 permit tcp any host 172.16.29.38 eq 443
 permit tcp any host 172.16.29.38 eq 587
 permit tcp any host 172.16.29.38 eq 993
 permit udp any host 172.16.29.42 eq 1812
 permit udp any host 172.16.29.42 eq 1813
 permit udp any host 172.16.29.42 eq syslog
 permit udp any host 172.16.29.42 eq ntp
 permit icmp any any
 deny   ip any 172.16.29.32 0.0.0.31 log
 deny   ip any 172.16.29.64 0.0.0.63 log
 deny   ip any 172.16.47.0 0.0.0.31 log
 deny   ip any 172.16.65.160 0.0.0.15 log
 permit tcp any 172.16.65.128 0.0.0.31 established
 deny   tcp any 172.16.65.128 0.0.0.31 log
 deny   udp any 172.16.65.128 0.0.0.31 log
 permit ip any any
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
