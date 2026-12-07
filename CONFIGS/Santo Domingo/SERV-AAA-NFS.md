# SERV-AAA-NFS

eth1 · 172.16.29.42/30 · siguiente salto interno 172.16.29.41. RADIUS se probó en HQ. La lista de clientes incluye equipos previstos para ampliación. NFS tiene una exportación de solo lectura documentada; falta verificar el montaje desde 172.16.29.38. Syslog figura como instalado según el equipo, pendiente de verificar recepción y persistencia. NTP, TFTP y SNMP siguen propuestos.

## FreeRADIUS · clientes

```text
client R1_HQ {
 ipaddr = 172.16.29.41
 secret = <CLAVE_RADIUS>
}
client R2_HQ {
 ipaddr = 172.16.31.2
 secret = <CLAVE_RADIUS>
}
client R3_HQ {
 ipaddr = 172.16.31.6
 secret = <CLAVE_RADIUS>
}
client DSW1_HQ {
 ipaddr = 172.16.29.66
 secret = <CLAVE_RADIUS>
}
client DSW2_HQ {
 ipaddr = 172.16.29.67
 secret = <CLAVE_RADIUS>
}
client SW1_HQ {
 ipaddr = 172.16.29.68
 secret = <CLAVE_RADIUS>
}
client SW2_HQ {
 ipaddr = 172.16.29.69
 secret = <CLAVE_RADIUS>
}
client SW3_HQ {
 ipaddr = 172.16.29.70
 secret = <CLAVE_RADIUS>
}
client R_SANTIAGO {
 ipaddr = 172.16.47.33
 secret = <CLAVE_RADIUS>
}
client SW_MULTICAPA_STI_1 {
 ipaddr = 172.16.47.2
 secret = <CLAVE_RADIUS>
}
client SW_MULTICAPA_STI_2 {
 ipaddr = 172.16.47.3
 secret = <CLAVE_RADIUS>
}
client SW_STI_1 {
 ipaddr = 172.16.47.4
 secret = <CLAVE_RADIUS>
}
client SW_STI_2 {
 ipaddr = 172.16.47.5
 secret = <CLAVE_RADIUS>
}
client SW_STI_3 {
 ipaddr = 172.16.47.6
 secret = <CLAVE_RADIUS>
}
client R_ROMANA {
 ipaddr = 172.16.65.177
 secret = <CLAVE_RADIUS>
}
client DSW1_ROM {
 ipaddr = 172.16.65.162
 secret = <CLAVE_RADIUS>
}
client DSW2_ROM {
 ipaddr = 172.16.65.163
 secret = <CLAVE_RADIUS>
}
client SW_ROMANA {
 ipaddr = 172.16.65.164
 secret = <CLAVE_RADIUS>
}
```

## FreeRADIUS · usuarios

```text
denzel Cleartext-Password := "<CLAVE_USUARIO>"
    Service-Type = NAS-Prompt-User,
    Cisco-AVPair = "shell:priv-lvl=15"

andres Cleartext-Password := "<CLAVE_USUARIO>"
    Service-Type = NAS-Prompt-User,
    Cisco-AVPair = "shell:priv-lvl=15"

ricardo Cleartext-Password := "<CLAVE_USUARIO>"
    Service-Type = NAS-Prompt-User,
    Cisco-AVPair = "shell:priv-lvl=15"

marcos Cleartext-Password := "<CLAVE_USUARIO>"
    Service-Type = NAS-Prompt-User,
    Cisco-AVPair = "shell:priv-lvl=15"

jasiel Cleartext-Password := "<CLAVE_USUARIO>"
    Service-Type = NAS-Prompt-User,
    Cisco-AVPair = "shell:priv-lvl=1"

lindsey Cleartext-Password := "<CLAVE_USUARIO>"
    Service-Type = NAS-Prompt-User,
    Cisco-AVPair = "shell:priv-lvl=1"

```

## NFS · exportación

```text
/srv/nfs/nls 172.16.29.38(ro,sync,root_squash,no_subtree_check,fsid=10)
```
