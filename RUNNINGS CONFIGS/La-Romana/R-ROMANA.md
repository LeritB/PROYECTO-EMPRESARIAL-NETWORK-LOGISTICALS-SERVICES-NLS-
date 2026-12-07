# R-ROMANA

```text
R-ROMANA

Building configuration...

Current configuration : 3918 bytes
!
! Last configuration change at 18:54:31 UTC Sun Dec 6 2026 by adminlocal
!
version 15.4
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
!
hostname R-ROMANA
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
ip dhcp excluded-address 172.16.64.1 172.16.64.3
ip dhcp excluded-address 172.16.65.1 172.16.65.3
ip dhcp excluded-address 172.16.65.129 172.16.65.131
!         
ip dhcp pool ROM_VLAN10
 network 172.16.64.0 255.255.255.0
 default-router 172.16.64.1 
 dns-server 172.16.29.38 
 domain-name nls.com.do
!         
ip dhcp pool ROM_VLAN20
 network 172.16.65.0 255.255.255.128
 default-router 172.16.65.1 
 dns-server 172.16.29.38 
 domain-name nls.com.do
!         
ip dhcp pool ROM_VLAN30
 network 172.16.65.128 255.255.255.224
 default-router 172.16.65.129 
 dns-server 172.16.29.38 
 domain-name nls.com.do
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
interface Tunnel1
 description VPN_GRE_IPSEC_HACIA_HQ
 ip address 172.16.255.6 255.255.255.252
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
 description HACIA_DSW1-ROM_E0/3
 ip address 172.16.65.177 255.255.255.252
 ip ospf message-digest-key 1 md5 7 <CLAVE_OSPF>
 ip ospf network point-to-point
!         
interface Ethernet0/1
 description HACIA_DSW2-ROM_E0/3
 ip address 172.16.65.181 255.255.255.252
 ip ospf message-digest-key 1 md5 7 <CLAVE_OSPF>
 ip ospf network point-to-point
!         
interface Ethernet0/2
 description HACIA_ISP_E0/2
 ip address 132.0.0.14 255.255.255.252
 ip access-group ACL-WAN-IN in
!         
interface Ethernet0/3
 no ip address
 shutdown 
!         
router ospf 1
 router-id 3.3.3.1
 area 2 authentication message-digest
 passive-interface default
 no passive-interface Ethernet0/0
 no passive-interface Ethernet0/1
 no passive-interface Tunnel1
 network 172.16.65.176 0.0.0.3 area 2
 network 172.16.65.180 0.0.0.3 area 2
!         
ip forward-protocol nd
!         
!         
no ip http server
no ip http secure-server
ip route 0.0.0.0 0.0.0.0 132.0.0.13
!         
ip access-list standard ACL-VTY-ROM
 permit 172.16.65.128 0.0.0.31
 permit 172.16.65.160 0.0.0.15
 deny   any log
!         
ip access-list extended ACL-WAN-IN
 permit udp host 132.0.0.2 host 132.0.0.14 eq isakmp
 permit udp host 132.0.0.2 host 132.0.0.14 eq non500-isakmp
 permit esp host 132.0.0.2 host 132.0.0.14
 permit gre host 132.0.0.2 host 132.0.0.14
 permit icmp 132.0.0.12 0.0.0.3 host 132.0.0.14
 permit icmp host 8.8.8.8 host 132.0.0.14 echo-reply
 permit icmp host 8.8.8.8 172.16.64.0 0.0.1.255 echo-reply
 permit icmp host 132.0.0.2 host 132.0.0.14 echo-reply
 permit tcp any host 132.0.0.14 established
 permit tcp any 172.16.64.0 0.0.1.255 established
 permit udp any host 132.0.0.14 gt 1023
 deny   ip 10.0.0.0 0.255.255.255 any log
 deny   ip 172.16.0.0 0.15.255.255 any log
 deny   ip 192.168.0.0 0.0.255.255 any log
 deny   ip any any log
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
 access-class ACL-VTY-ROM in
 authorization exec SSH-LOCAL
 login authentication SSH-LOCAL
 transport input ssh
!         
!         
end
```
