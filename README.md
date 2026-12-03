![NLS · RED EMPRESARIAL MULTISEDE](./imagenes/portada-nls.gif)

<p align="center"><strong>Proyecto final de Conmutación y Enrutamiento</strong> · TI-203</p>

## DESCRIPCIÓN GENERAL

En este proyecto diseñaremos e implementaremos en **PNETLab** la red empresarial de **NLS**, que conectará la sede central de Santo Domingo con las sucursales de Santiago y La Romana. La red dará soporte a los departamentos de cada sede, a las llamadas del centro de atención y a los servicios de la empresa. El diseño contempla enlaces redundantes y un crecimiento del **40 % en cinco años**.

| APARTADOS | IMPLEMENTACIONES |
|---|---|
| 📈 **Direccionamiento y crecimiento** | Diseñar las subredes con **VLSM** según la cantidad de equipos de cada departamento y reservar direcciones para el crecimiento previsto. |
| 🗂️ **Segmentación por departamento** | Crear una **VLAN** por departamento, una VLAN de gestión y una VLAN nativa distinta de la VLAN 1. Especificar qué VLAN pueden circular por cada troncal **802.1Q**. |
| 🔁 **Puerta de enlace redundante** | Configurar **HSRPv2** con `preempt` en Santo Domingo y Santiago. Distribuir el rol de gateway activo por VLAN entre los dos switches multicapa. En La Romana, utilizar **router-on-a-stick** para el enrutamiento entre VLAN. |
| 🔗 **Redundancia de enlaces** | Agrupar los enlaces entre switches de distribución mediante **EtherChannel con LACP**. Configurar **Rapid PVST+** y hacer coincidir el switch raíz de cada VLAN con su gateway HSRP activo donde corresponda. |
| 🧭 **Enrutamiento entre sedes** | Implementar **OSPFv2 multiárea**. Asignar el área **0** al núcleo de Santo Domingo y a los túneles, el área **1** a Santiago y el área **2** a La Romana. Configurar autenticación OSPF y anunciar la ruta por defecto desde el router de borde de Santo Domingo. |
| 🌐 **Salida a Internet** | Configurar **PAT** en el borde de cada sede y **NAT estática** en Santo Domingo para publicar el servidor web. Usar la interfaz loopback `8.8.8.8/32` del ISP como destino para las pruebas de conectividad. |
| 🔐 **Conexión segura entre sedes** | Crear dos túneles **GRE sobre IPsec** desde Santo Domingo, uno hacia Santiago y otro hacia La Romana. Ejecutar OSPF sobre ambos para intercambiar rutas entre las sedes. |
| 🔑 **Control de acceso y administración segura** | Aplicar **ACL nombradas** para controlar el tráfico entre VLAN y el acceso a los servidores. Restringir el acceso VTY a las VLAN de TI y gestión. Configurar **SSHv2**, **AAA con RADIUS**, un usuario local de respaldo, un banner y el cierre de sesiones inactivas. |
| 🛡️ **Seguridad de capa 2** | Aplicar **Port Security**, **DHCP Snooping**, **DAI**, **PortFast**, **BPDU Guard** y **Root Guard** según la función de cada puerto. Desactivar **DTP** y asignar los puertos sin uso a una VLAN de estacionamiento antes de apagarlos. |
| 🖥️ **Servicios de red** | Alojar los servicios de **DNS, web, correo y NFS/RADIUS** en Santo Domingo. Usar **DHCP relay** para que las VLAN de la sede central alcancen su servidor DHCP. En Santiago y La Romana, asignar las direcciones mediante DHCP local. |
| 🎧 **Calidad de servicio para voz** | Priorizar las llamadas del centro de atención mediante marcado **DSCP EF** y una cola de prioridad **LLQ**. Documentar la política de **QoS** prevista si el simulador limita su implementación. |
| 📊 **Monitoreo y respaldo** | Identificar equipos vecinos con **CDP/LLDP**, sincronizar la hora con **NTP**, centralizar eventos con **Syslog**, supervisar los dispositivos con **SNMP** y guardar copias de las configuraciones en **TFTP**. |
| ⚙️ **Automatización y virtualización** | Crear un script de **Python** o un playbook de **Ansible** para consultar equipos o respaldar sus configuraciones. Proponer cómo alojar los servidores del centro de datos en máquinas virtuales. |
