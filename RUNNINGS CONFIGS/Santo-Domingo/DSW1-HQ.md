# DSW1-HQ

```text
SW-MULTICAPA HQ (1)

Building configuration...

  
Current configuration : 5994 bytes
!
! Last configuration change at 00:23:24 UTC Mon Dec 7 2026
!
version 15.2
service timestamps debug datetime msec
service timestamps log datetime msec
no service password-encryption
service compress-config
!
hostname DSW1-HQ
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
aaa authentication login SSH-NLS group radius local
aaa authorization exec SSH-NLS group radius local 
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
ip domain-name nls.com.do
no ip cef 
no ipv6 cef
!         
!         
!         
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 10,30,50,99 priority 4096
spanning-tree vlan 15,20,40,60 priority 8192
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
 name GERENCIA_RRHH
!         
vlan 50   
 name TI  
!         
vlan 60   
 name SERVICIOS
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
 description ETHERCHANNEL_ENTRE_MULTICAPA_HQ
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!         
interface Ethernet0/0
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!         
interface Ethernet0/1
 description HACIA_R3_HQ_E1/0
 no switchport
 ip address 172.16.31.18 255.255.255.252
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf network point-to-point
 duplex auto
!         
interface Ethernet0/2
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!         
interface Ethernet0/3
 description HACIA_R2_HQ_E0/0
 no switchport
 ip address 172.16.31.10 255.255.255.252
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf network point-to-point
 duplex auto
!         
interface Ethernet1/0
!         
interface Ethernet1/1
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!         
interface Ethernet1/2
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!         
interface Ethernet1/3
!         
interface Ethernet2/0
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!         
interface Ethernet2/1
!         
interface Ethernet2/2
!         
interface Ethernet2/3
!         
interface Vlan10
 ip address 172.16.8.2 255.255.248.0
 ip access-group ACL-INTERVLAN-HQ in
 ip helper-address 172.16.29.34 
 standby version 2
 standby 10 ip 172.16.8.1
 standby 10 priority 110
 standby 10 preempt
!         
interface Vlan15
 ip address 172.16.16.2 255.255.248.0
 ip access-group ACL-INTERVLAN-HQ in
 ip helper-address 172.16.29.34 
 standby version 2
 standby 15 ip 172.16.16.1
 standby 15 preempt
!         
interface Vlan20
 ip address 172.16.4.2 255.255.252.0
 ip access-group ACL-INTERVLAN-HQ in
 ip helper-address 172.16.29.34 
 standby version 2
 standby 20 ip 172.16.4.1
 standby 20 preempt
!         
interface Vlan30
 ip address 172.16.24.2 255.255.254.0
 ip access-group ACL-INTERVLAN-HQ in
 ip helper-address 172.16.29.34 
 standby version 2
 standby 30 ip 172.16.24.1
 standby 30 priority 110
 standby 30 preempt
!         
interface Vlan40
 ip address 172.16.26.2 255.255.254.0
 ip access-group ACL-INTERVLAN-HQ in
 ip helper-address 172.16.29.34 
 standby version 2
 standby 40 ip 172.16.26.1
 standby 40 preempt
!         
interface Vlan50
 ip address 172.16.28.2 255.255.255.0
 ip helper-address 172.16.29.34 
 standby version 2
 standby 50 ip 172.16.28.1
 standby 50 priority 110
 standby 50 preempt
!         
interface Vlan60
 ip address 172.16.29.2 255.255.255.224
 standby version 2
 standby 60 ip 172.16.29.1
 standby 60 preempt
!         
interface Vlan99
 ip address 172.16.29.66 255.255.255.192
 standby version 2
 standby 99 ip 172.16.29.65
 standby 99 priority 110
 standby 99 preempt
!         
router ospf 1
 router-id 1.1.1.4
 passive-interface default
 no passive-interface Ethernet0/1
 no passive-interface Ethernet0/3
 network 172.16.0.0 0.0.31.255 area 0
!         
ip forward-protocol nd
!         
no ip http server
no ip http secure-server
!         
ip ssh version 2
!         
ip access-list standard ACL-VTY-HQ
 permit 172.16.28.0 0.0.0.255
 permit 172.16.29.64 0.0.0.63
 deny   any log
!         
ip access-list extended ACL-INTERVLAN-HQ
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
 permit tcp any 172.16.28.0 0.0.0.255 established
 deny   ip any 172.16.29.32 0.0.0.31 log
 deny   ip any 172.16.29.64 0.0.0.63 log
 deny   ip any 172.16.47.0 0.0.0.31 log
 deny   ip any 172.16.65.160 0.0.0.15 log
 deny   tcp any 172.16.28.0 0.0.0.255 log
 deny   udp any 172.16.28.0 0.0.0.255 log
 permit ip any any
!         
ip radius source-interface Vlan99 
!         
!         
!         
!         
radius server NLS
 address ipv4 172.16.29.42 auth-port 1812 acct-port 1813
 key <CLAVE_RADIUS> 
!         
!         
control-plane
!         
!         
line con 0
 logging synchronous
 login authentication CONSOLA
line aux 0
line vty 0 4
 access-class ACL-VTY-HQ in
 authorization exec SSH-NLS
 login authentication SSH-NLS
 transport input ssh
!         
!         
end
```
