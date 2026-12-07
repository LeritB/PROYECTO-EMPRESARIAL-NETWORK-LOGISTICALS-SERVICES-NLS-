# R1_HQ

```text
R1_HQ 

Building configuration...

Current configuration : 4946 bytes
!
! Last configuration change at 23:42:42 UTC Sun Dec 6 2026 by adminlocal
!
version 15.4
service timestamps debug datetime msec
service timestamps log datetime msec
no service password-encryption
!
hostname R1_HQ
!
boot-start-marker
boot-end-marker
!
!
logging buffered 16384 informational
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
no ip cef 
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
crypto isakmp key <CLAVE_VPN> address 132.0.0.10     
crypto isakmp key <CLAVE_VPN> address 132.0.0.14     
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
 description VPN_GRE_IPSEC_HACIA_SANTIAGO
 ip address 172.16.255.1 255.255.255.252
 ip mtu 1400
 ip tcp adjust-mss 1360
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf network point-to-point
 ip ospf 1 area 0
 tunnel source Ethernet0/2
 tunnel destination 132.0.0.10
 tunnel protection ipsec profile NLS-IPSEC
!         
interface Tunnel1
 description VPN_GRE_IPSEC_HACIA_ROMANA
 ip address 172.16.255.5 255.255.255.252
 ip mtu 1400
 ip tcp adjust-mss 1360
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf network point-to-point
 ip ospf 1 area 0
 tunnel source Ethernet0/2
 tunnel destination 132.0.0.14
 tunnel protection ipsec profile NLS-IPSEC
!         
interface Ethernet0/0
 description HACIA_R2_HQ
 ip address 172.16.31.1 255.255.255.252
 ip nat inside
 ip virtual-reassembly in
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf network point-to-point
 ip ospf 1 area 0
!         
interface Ethernet0/1
 description HACIA_R3_HQ_E0/2
 ip address 172.16.31.5 255.255.255.252
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 <CLAVE_OSPF>
 ip ospf network point-to-point
 ip ospf 1 area 0
!         
interface Ethernet0/2
 description HACIA_ISP_E0/0
 ip address 132.0.0.2 255.255.255.252
 ip access-group ACL-WAN-IN in
!         
interface Ethernet0/3
 description SERVIDOR_DHCP
 ip address 172.16.29.33 255.255.255.252
 ip ospf 1 area 0
!         
interface Ethernet1/0
 description SERVIDOR_DNS_WEB_CORREO
 ip address 172.16.29.37 255.255.255.252
 ip ospf 1 area 0
!         
interface Ethernet1/1
 description SERVIDOR_AAA_RADIUS_NFS
 ip address 172.16.29.41 255.255.255.252
 ip ospf 1 area 0
!         
interface Ethernet1/2
 no ip address
 shutdown 
!         
interface Ethernet1/3
 no ip address
 shutdown 
!         
interface Ethernet2/0
 no ip address
 shutdown 
!         
interface Ethernet2/1
 no ip address
 shutdown 
!         
interface Ethernet2/2
 no ip address
 shutdown 
!         
interface Ethernet2/3
 no ip address
 shutdown 
!         
interface Ethernet3/0
 no ip address
 shutdown 
!         
interface Ethernet3/1
 no ip address
 shutdown 
!         
interface Ethernet3/2
 no ip address
 shutdown 
!         
interface Ethernet3/3
 no ip address
 shutdown 
!         
router ospf 1
 router-id 1.1.1.1
 passive-interface default
 no passive-interface Ethernet0/0
 no passive-interface Ethernet0/1
 no passive-interface Tunnel0
 no passive-interface Tunnel1
!         
ip forward-protocol nd
!         
!         
no ip http server
no ip http secure-server
ip route 0.0.0.0 0.0.0.0 132.0.0.1
!         
ip access-list standard ACL-VTY-HQ
 permit 172.16.28.0 0.0.0.255
 permit 172.16.29.64 0.0.0.63
 deny   any log
!         
ip access-list extended ACL-WAN-IN
 permit udp host 132.0.0.10 host 132.0.0.2 eq isakmp
 permit udp host 132.0.0.10 host 132.0.0.2 eq non500-isakmp
 permit esp host 132.0.0.10 host 132.0.0.2
 permit gre host 132.0.0.10 host 132.0.0.2
 permit udp host 132.0.0.14 host 132.0.0.2 eq isakmp
 permit udp host 132.0.0.14 host 132.0.0.2 eq non500-isakmp
 permit esp host 132.0.0.14 host 132.0.0.2
 permit gre host 132.0.0.14 host 132.0.0.2
 permit icmp 132.0.0.0 0.0.0.3 host 132.0.0.2
 permit icmp host 8.8.8.8 host 132.0.0.2 echo-reply
 permit icmp host 132.0.0.10 host 132.0.0.2 echo-reply
 permit icmp host 132.0.0.14 host 132.0.0.2 echo-reply
 permit tcp any host 132.0.0.2 eq www
 permit tcp any host 132.0.0.2 established
 permit tcp any 172.16.0.0 0.0.255.255 established
 permit udp any host 132.0.0.2 gt 1023
 deny   ip 10.0.0.0 0.255.255.255 any log
 deny   ip 172.16.0.0 0.15.255.255 any log
 deny   ip 192.168.0.0 0.0.255.255 any log
 deny   ip any any log
!         
ip radius source-interface Ethernet1/1 
logging source-interface Ethernet1/1
logging host 172.16.29.42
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
