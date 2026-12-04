## 🗺️ DISEÑO Y ELECCIÓN DE LA TOPOLOGÍA

Antes de elaborar el presupuesto, diseñamos un esquema para conectar la sede central de NLS en Santo Domingo con las sucursales de Santiago y La Romana a través del proveedor de Internet (ISP). Tomamos en cuenta la cantidad de empleados por sede, los servicios que utilizaría cada departamento y el crecimiento previsto del **40 % en cinco años**. También consideramos cómo trabajaría el personal de TI al localizar una falla o incorporar nuevos puestos de trabajo.

### 🖧 TOPOLOGÍA VIRTUAL (PNETLab)

Comenzamos en **PNETLab** para definir qué equipos necesitaría cada sede y cómo se conectarían. En Santo Domingo, los switches de acceso de los **edificios A y B** conectan los puestos de trabajo con dos switches de distribución. Desde allí, el tráfico puede llegar al router de borde `R1_HQ` a través de los routers internos `R2_HQ` y `R3_HQ`. Elegimos esta distribución para disponer de caminos alternativos. Por ejemplo, si un switch de acceso pierde uno de sus enlaces hacia distribución, puede utilizar el otro una vez que la red complete la recuperación.

En el **edificio central de Santo Domingo** incorporamos el **centro de datos**, identificado en el plano como **Área 4**. El esquema muestra tres servidores conectados a `R1_HQ`. El servidor **DHCP** asigna direcciones IP a los equipos de la sede, el servidor **DNS** permite localizar los servicios por nombre y el servidor **AAA/RADIUS** centraliza la autenticación de quienes administran la red.

En **Santiago**, el router de borde conecta con dos switches de distribución que dan servicio a **tres switches de acceso**, cada uno con una estación de trabajo representada. En **La Romana**, las **tres estaciones** comparten **un solo switch de acceso**, conectado a los dos switches de distribución. Esta diferencia también influye en la atención de fallas. Si falla uno de los enlaces hacia distribución, La Romana dispone de otro camino. Si falla el propio switch de acceso, las tres estaciones pierden la conexión.

[![Topología virtual de NLS en PNETLab con las tres sedes, los edificios A y B, el ISP y el centro de datos del Área 4](./imagenes/topologia-pnetlab.png)](./imagenes/topologia-pnetlab.png)

Elegimos esta estructura porque permite ampliar cada sede por etapas. Por ejemplo, si Santiago incorpora más agentes a su centro de atención, el equipo de TI puede habilitar puestos en los puertos disponibles o añadir otro switch de acceso al par de distribución. El plan VLSM ya contempla el crecimiento de usuarios. Antes de ampliar la instalación, también se deberá comprobar que haya suficientes puertos y capacidad en los enlaces.

### 🏢 MODELO FÍSICO PROPUESTO

Con la estructura virtual definida, trasladamos el diseño a un **plano en planta**. En Santo Domingo se distinguen los puestos de trabajo de los **edificios A y B**, los routers del **edificio central** y la sala del **centro de datos**, donde aparecen los servidores DHCP, DNS y AAA/RADIUS. En Santiago se muestran los puestos atendidos por los tres switches de acceso. En La Romana se aprecia cómo los tres escritorios se conectan al mismo switch.

[![Plano físico de NLS con los edificios A y B de Santo Domingo, el centro de datos y los puestos de trabajo de Santiago y La Romana](./imagenes/plano%20fisico.png)](./imagenes/plano%20fisico.png)

El plano físico permite identificar en qué edificio o sala se ubicaría cada equipo. Para consultar los enlaces exactos y los caminos de respaldo utilizamos la vista de PNETLab. En ella se observa que **cada sede tiene su propia conexión con el ISP**, incluida Santiago. Ambas vistas sirven de base para identificar los equipos del inventario y estimar el cableado, los puestos de trabajo y la adecuación de los espacios en el presupuesto.
