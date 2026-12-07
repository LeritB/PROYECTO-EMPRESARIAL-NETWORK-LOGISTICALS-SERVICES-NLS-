# R3_HQ

```text
R3_HQ

Building configuration...

Current configuration : 2381 bytes
!
version 15.4
service timestamps debug datetime msec
service timestamps log datetime msec
no service password-encryption
!
hostname R3_HQ
!
boot-start-marker
boot-end-marker
!
!
!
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
aaa session-id common
mmi polling-interval 60
no mmi auto-configure
no mmi pvc
mmi snmp-timeout 180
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
ip domain name nls.com.do
ip cef    
no ipv6 cef
!         
multilink bundle-name authenticated
!         
!         
!         
!         
!         
!         
!         
!         
username adminlocal privilege 15 secret 5 <CLAVE_LOCAL>
!         
redundancy
!         
!         
ip ssh version 2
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
 description HACIA_DSW2_HQ_E0/3
 ip address 172.16.31.21 255.255.255.252
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf network point-to-point
 ip ospf 1 area 0
!         
interface Ethernet0/1
 no ip address
 shutdown 
!         
interface Ethernet0/2
 description HACIA_R1_HQ_E0/1
 ip address 172.16.31.6 255.255.255.252
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf network point-to-point
 ip ospf 1 area 0
!         
interface Ethernet0/3
 no ip address
 shutdown 
!         
interface Ethernet1/0
 description HACIA_DSW1_HQ_E0/1
 ip address 172.16.31.17 255.255.255.252
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf network point-to-point
 ip ospf 1 area 0
!         
interface Ethernet1/1
 no ip address
 shutdown 
!         
interface Ethernet1/2
 no ip address
 shutdown 
!         
interface Ethernet1/3
 no ip address
 shutdown 
!         
router ospf 1
 router-id 1.1.1.3
 passive-interface default
 no passive-interface Ethernet0/0
 no passive-interface Ethernet0/2
 no passive-interface Ethernet1/0
!         
ip forward-protocol nd
!         
!         
no ip http server
no ip http secure-server
!         
ip access-list standard ACL-VTY-HQ
 permit 172.16.28.0 0.0.0.255
 permit 172.16.29.64 0.0.0.63
 deny   any log
!         
ip radius source-interface Ethernet0/2 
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
!         
!         
!         
!         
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
