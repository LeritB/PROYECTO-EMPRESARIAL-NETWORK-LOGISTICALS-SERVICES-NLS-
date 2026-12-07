# R-SANTIAGO

```text
R-SANTIAGO

Building configuration...

Current configuration : 2998 bytes
!
! Last configuration change at 01:51:10 UTC Mon Dec 7 2026 by adminlocal
!
version 15.4
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
!
hostname R-SANTIAGO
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
aaa authentication login SSH-LOCAL local
aaa authorization exec SSH-LOCAL local 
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
no ip domain lookup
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
crypto isakmp policy 10
 encr aes 256
 authentication pre-share
 group 14 
crypto isakmp key <CLAVE_VPN> address 132.0.0.2      
!         
!         
crypto ipsec transform-set NLS-GRE esp-aes 256 esp-sha-hmac 
 mode transport
!         
crypto ipsec profile NLS-IPSEC
 set transform-set NLS-GRE 
!         
!         
!         
!         
!         
!         
!         
interface Tunnel0
 description VPN_GRE_IPSEC_HACIA_HQ
 ip address 172.16.255.2 255.255.255.252
 ip mtu 1400
 ip tcp adjust-mss 1360
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 7 <CLAVE_OSPF>
 ip ospf network point-to-point
 ip ospf 1 area 0
 tunnel source Ethernet0/2
 tunnel destination 132.0.0.2
 tunnel protection ipsec profile NLS-IPSEC
!         
interface Ethernet0/0
 description HACIA_MULTICAPA-STI-1_E0/3
 ip address 172.16.47.33 255.255.255.252
 ip ospf message-digest-key 1 md5 7 <CLAVE_OSPF>
 ip ospf network point-to-point
!         
interface Ethernet0/1
 description HACIA_MULTICAPA-STI-2_E0/3
 ip address 172.16.47.37 255.255.255.252
 ip ospf message-digest-key 1 md5 7 <CLAVE_OSPF>
 ip ospf network point-to-point
!         
interface Ethernet0/2
 description HACIA_ISP_E0/1
 ip address 132.0.0.10 255.255.255.252
!         
interface Ethernet0/3
 no ip address
 shutdown 
!         
router ospf 1
 router-id 2.2.2.1
 area 1 authentication message-digest
 passive-interface default
 no passive-interface Ethernet0/0
 no passive-interface Ethernet0/1
 no passive-interface Tunnel0
 network 172.16.47.32 0.0.0.7 area 1
!         
ip forward-protocol nd
!         
!         
no ip http server
no ip http secure-server
ip route 0.0.0.0 0.0.0.0 132.0.0.9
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
control-plane
!         
!         
!         
!         
!         
!         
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
