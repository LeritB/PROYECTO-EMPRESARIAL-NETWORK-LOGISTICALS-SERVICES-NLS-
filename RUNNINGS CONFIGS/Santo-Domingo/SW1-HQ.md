# SW1-HQ

```text
SW1-HQ

Building configuration...

  
Current configuration : 2615 bytes
!
! Last configuration change at 02:43:32 UTC Mon Dec 7 2026
!
version 15.2
service timestamps debug datetime msec
service timestamps log datetime msec
no service password-encryption
service compress-config
!
hostname SW1-HQ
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
no ip routing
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
interface Ethernet0/0
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!         
interface Ethernet0/1
 switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!         
interface Ethernet0/2
 description VPC1-HQ_CALL_CENTER
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 switchport port-security mac-address sticky 0050.7966.6824
 switchport port-security
 spanning-tree portfast edge
 spanning-tree bpduguard enable
!         
interface Ethernet0/3
 description PUERTO_SIN_USO
 switchport access vlan 666
 switchport mode access
 switchport nonegotiate
 shutdown 
!         
interface Vlan99
 ip address 172.16.29.68 255.255.255.192
 no ip route-cache
!         
ip default-gateway 172.16.29.65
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
