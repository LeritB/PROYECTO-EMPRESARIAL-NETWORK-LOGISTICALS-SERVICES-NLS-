# SERV-DHCP

## dhcpd.conf

```text
authoritative;
default-lease-time 86400;
max-lease-time 172800;
option domain-name "nls.com.do";
option domain-name-servers 172.16.29.38;
subnet 172.16.29.32 netmask 255.255.255.252 { }
subnet 172.16.8.0 netmask 255.255.248.0 {
 range 172.16.8.4 172.16.15.254;
 option routers 172.16.8.1;
}
subnet 172.16.16.0 netmask 255.255.248.0 {
 range 172.16.16.4 172.16.23.254;
 option routers 172.16.16.1;
}
subnet 172.16.4.0 netmask 255.255.252.0 {
 range 172.16.4.4 172.16.7.254;
 option routers 172.16.4.1;
}
subnet 172.16.24.0 netmask 255.255.254.0 {
 range 172.16.24.4 172.16.25.254;
 option routers 172.16.24.1;
}
subnet 172.16.26.0 netmask 255.255.254.0 {
 range 172.16.26.4 172.16.27.254;
 option routers 172.16.26.1;
}
subnet 172.16.28.0 netmask 255.255.255.0 {
 range 172.16.28.4 172.16.28.254;
 option routers 172.16.28.1;
}
```
