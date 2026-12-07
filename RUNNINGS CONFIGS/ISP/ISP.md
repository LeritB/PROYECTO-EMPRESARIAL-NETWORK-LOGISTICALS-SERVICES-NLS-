# ISP

```text
ISP

Building configuration...

Current configuration : 1319 bytes
!
! Last configuration change at 18:41:29 UTC Sun Dec 6 2026
!
version 15.4
service timestamps debug datetime msec
service timestamps log datetime msec
no service password-encryption
!
hostname ISP
!
boot-start-marker
boot-end-marker
!
!
!
no aaa new-model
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
!         
redundancy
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
!         
interface Loopback0
 description INTERNET_SIMULADA
 ip address 8.8.8.8 255.255.255.255
!         
interface Ethernet0/0
 description HACIA_R1_HQ_E0/2
 ip address 132.0.0.1 255.255.255.252
!         
interface Ethernet0/1
 description HACIA_R-SANTIAGO_E0/2
 ip address 132.0.0.9 255.255.255.252
!         
interface Ethernet0/2
 description HACIA_R-ROMANA_E0/2
 ip address 132.0.0.13 255.255.255.252
!         
interface Ethernet0/3
 no ip address
 shutdown 
!         
interface Ethernet1/0
 no ip address
 shutdown 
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
ip forward-protocol nd
!         
!         
no ip http server
no ip http secure-server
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
!         
line con 0
 logging synchronous
line aux 0
line vty 0 4
 login    
 transport input none
!         
!         
end   
```
