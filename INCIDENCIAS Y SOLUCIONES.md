# Incidencias y soluciones

Al cierre del proyecto, el equipo reportó que la topología de Santo Domingo, Santiago y La Romana quedó operativa. No se reportaron incidencias abiertas. Durante la integración quedó documentada la siguiente corrección en la sede central.

| Sede y equipo | Síntoma | Diagnóstico | Solución aplicada | Estado |
| --- | --- | --- | --- | --- |
| Santo Domingo · `VPC3-HQ` y `SW3-HQ` | El puesto `VPC3-HQ` presentó dificultades para obtener su dirección IP por DHCP. | El puerto del switch conservaba una dirección MAC anterior aprendida mediante Port Security en modo sticky. | Se retiró la entrada MAC antigua del puerto correspondiente en `SW3-HQ`. | Resuelto según el registro técnico del equipo. |
