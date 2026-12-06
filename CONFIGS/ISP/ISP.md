# ISP

**Ubicación:** Proveedor de Internet (ISP)

## Identificación del equipo

```text
enable
configure terminal
hostname ISP
no ip domain-lookup
```

## Enlaces del ISP con las sedes

### Santo Domingo · E0/0

```text
interface Ethernet0/0
 description R1_HQ_E0/2
 ip address 132.0.0.1 255.255.255.252
 no shutdown
exit
```

### Santiago · E0/1

```text
interface Ethernet0/1
 description R-SANTIAGO_E0/2
 ip address 132.0.0.9 255.255.255.252
 no shutdown
exit
```

### La Romana · E0/2

```text
interface Ethernet0/2
 description R-ROMANA_E0/2
 ip address 132.0.0.13 255.255.255.252
 no shutdown
exit
```

## Loopback de Internet simulado

```text
interface Loopback0
 description INTERNET_SIMULADA
 ip address 8.8.8.8 255.255.255.255
exit
end
```
