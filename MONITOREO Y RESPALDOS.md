# Monitoreo y respaldos

En Santo Domingo, el router de borde `R1_HQ` tiene configurado el servidor `172.16.29.42` como destino de Syslog. Para los respaldos, el proyecto dispone de un script de Python que consulta por SSH los 18 routers y switches del inventario.

| Función | Uso en NLS | Estado documentado |
| --- | --- | --- |
| Descubrimiento de vecinos | Comparar los equipos y puertos vecinos con el esquema físico de cada sede. | La consulta de vecinos permite verificar el cableado lógico. Queda por adjuntar su salida. |
| Syslog | Centralizar los mensajes de `R1_HQ` en `172.16.29.42`. | El destino figura en la configuración del router y el equipo reportó la instalación del servicio. Falta evidencia de un mensaje recibido y conservado en el servidor. |
| NTP | Sincronizar los relojes para comparar la hora de un evento entre dispositivos. | Servicio propuesto, pendiente de evidencia de sincronización. |
| SNMP | Consultar desde gestión el estado y los contadores de los dispositivos. | Monitoreo propuesto, pendiente de una consulta documentada. |
| TFTP | Conservar una copia de configuración transferida desde un equipo del laboratorio. | Procedimiento preparado, pendiente de una transferencia verificada. |
| Respaldo por SSH | Guardar la configuración en uso y el resumen de interfaces de cada equipo. | Script e inventario disponibles. La ejecución completa sobre los 18 dispositivos queda pendiente de validación. |
