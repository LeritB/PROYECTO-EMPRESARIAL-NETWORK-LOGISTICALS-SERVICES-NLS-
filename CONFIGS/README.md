# Configuraciones básicas de NLS

Sustituye las dos claves de ejemplo antes de usar la consola. Aplica los bloques de cada equipo en orden, en la misma sesión. Para ampliar el archivo en GitHub, pulsa el lápiz y añade un apartado con sus comandos.

## ISP

- [ISP](./ISP/ISP.md)

## La Romana

- [DSW1-ROM](./La-Romana/DSW1-ROM.md)
- [DSW2-ROM](./La-Romana/DSW2-ROM.md)
- [R-ROMANA](./La-Romana/R-ROMANA.md)
- [SW-ROMANA](./La-Romana/SW-ROMANA.md)

## Santiago

- [DSW1-STI](./Santiago/DSW1-STI.md)
- [DSW2-STI](./Santiago/DSW2-STI.md)
- [R-SANTIAGO](./Santiago/R-SANTIAGO.md)
- [SW1-STI](./Santiago/SW1-STI.md)
- [SW2-STI](./Santiago/SW2-STI.md)
- [SW3-STI](./Santiago/SW3-STI.md)

## Santo Domingo

- [DSW1-HQ](./Santo-Domingo/DSW1-HQ.md)
- [DSW2-HQ](./Santo-Domingo/DSW2-HQ.md)
- [R1-HQ](./Santo-Domingo/R1-HQ.md)
- [R2-HQ](./Santo-Domingo/R2-HQ.md)
- [R3-HQ](./Santo-Domingo/R3-HQ.md)
- [SW1-HQ](./Santo-Domingo/SW1-HQ.md)
- [SW2-HQ](./Santo-Domingo/SW2-HQ.md)
- [SW3-HQ](./Santo-Domingo/SW3-HQ.md)

## Guía de consola

Empieza en R1_HQ, en Santo Domingo. Su archivo es Santo-Domingo/R1-HQ.md.
Los 19 archivos contienen comandos para aplicar desde la consola de cada nodo.

1. En PNETLab, inicia R1_HQ y abre su consola. Pulsa Enter. Si es un equipo
   nuevo y ofrece el diálogo de configuración inicial, contesta no. Cuando veas
   Router> o Switch>, escribe enable. Si ya ves el signo #, estás listo.

2. En la consola con #, escribe:
       show running-config | include ^line vty
   Cada archivo usa line vty 0 4. Si también ves line vty 5 15, cambia la
   línea de la plantilla a line vty 0 15 para cubrir ambas series. Si ves otra
   numeración, repite el bloque de tiempo de espera para los rangos que muestre
   tu equipo. En las VTY solo se ajusta el tiempo de inactividad.

3. Antes de pegar los comandos, sustituye <CLAVE_ENABLE> y <CLAVE_LOCAL> por dos claves privadas distintas.

4. Desde el signo #, pega el bloque del documento Markdown, desde configure terminal hasta
   end. Revisa que el prompt cambie al nombre correcto y que IOS acepte las
   líneas. En la consola HTML de PNETLab, si el pegado normal no responde,
   Ctrl + Alt + Shift abre el panel del portapapeles.

5. Comprueba el resultado desde el signo #:
       show running-config | include ^hostname
       show running-config | section ^line con
       show running-config | section ^line vty
   Debes ver el nombre del nodo, login local en consola y exec-timeout 5 0
   en todas las líneas configuradas (cinco minutos de inactividad).

6. Guarda y comprueba:
       copy running-config startup-config
   Pulsa Enter cuando IOS pregunte por Destination filename. Después escribe:
       show startup-config | include ^hostname
   Para la primera evidencia, toma una captura del hostname guardado y del
   bloque de consola. Si quieres probar el ingreso, guarda primero,
   escribe exit desde # y vuelve a la consola. Debes ver el
   banner y Username:. Entra con nlsadmin y su clave. Desde >, escribe enable
   y usa la misma clave para llegar a #.

7. Repite el proceso en los demás nodos de la lista. Para la entrega del
   profesor, recoge la running-config real de cada equipo tras aplicar los
   cambios. Usa el hostname como nombre del archivo y conserva el original
   en privado. En una copia pública oculta credenciales y hashes.
