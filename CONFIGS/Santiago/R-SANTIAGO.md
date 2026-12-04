# R-SANTIAGO

**Ubicación:** Santiago

Aplica los bloques en orden desde el modo privilegiado. Sustituye los marcadores de contraseña antes de pegarlos en la consola.

## Identificación del equipo

```text
configure terminal
hostname R-SANTIAGO
no ip domain-lookup
```

## Acceso local y contraseñas

```text
enable secret <CLAVE_ENABLE>
username nlsadmin secret <CLAVE_LOCAL>
service password-encryption
```

## Mensaje de acceso

```text
banner motd #NLS - Acceso exclusivo para personal autorizado.#
```

## Consola

```text
line console 0
 logging synchronous
 exec-timeout 5 0
 login local
 exit
```

## Líneas VTY y salida

```text
line vty 0 4
 exec-timeout 5 0
 exit
end
```

## Próxima configuración

<!-- Añade aquí el siguiente apartado y sus comandos. -->
