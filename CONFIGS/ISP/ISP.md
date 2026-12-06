# ISP

**Ubicación:** Proveedor de Internet (ISP)

Copia los bloques en orden en la misma sesión de consola.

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

<details>
<summary>Fuente y notas del compañero</summary>

Archivo de origen: `04-ISP/ISP/01-BASE-RECONSTRUIDA.txt`.

```text
! ISP
! ESTADO: RECONSTRUIDO DEL REGISTRO; NO ES UNA EXPORTACION RUNNING-CONFIG
! Leer 00-LEEME.txt. Aplicar por bloques y detenerse ante el primer error.
```

</details>

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
