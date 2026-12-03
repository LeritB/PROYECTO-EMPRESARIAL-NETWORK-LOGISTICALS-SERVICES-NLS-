## 🗺️ DISEÑO Y ELECCIÓN DE LA TOPOLOGÍA

Antes de elaborar el presupuesto, diseñamos un primer esquema para decidir cómo conectaríamos la sede central de NLS en Santo Domingo con las sucursales de Santiago y La Romana. Tomamos en cuenta la cantidad de empleados de cada sede, las necesidades de sus departamentos y el crecimiento previsto para los próximos cinco años. También consideramos cómo trabajaría el personal de TI cuando tuviera que atender una falla o incorporar un nuevo departamento.

### 🖧 TOPOLOGIA VIRTUAL (PNET LAB)

Comenzamos en PNETLab para definir dónde ubicar los routers y switches y qué enlaces necesitaría cada sede. Una de las primeras decisiones fue conectar cada switch de acceso a dos switches de distribución. Por ejemplo, si se interrumpe uno de los enlaces que da servicio al edificio A de Santo Domingo, queda un segundo camino para que sus usuarios alcancen el resto de la red una vez que los protocolos de redundancia completen la recuperación.

[![Topología virtual de NLS con la segmentación por áreas, edificios y sedes](./imagenes/topologia-pnetlab.png)](./imagenes/topologia-pnetlab.png)

Elegimos esta estructura porque podemos repetirla a medida que crezca la empresa. Si Santiago amplía su centro de atención, podemos incorporar otro switch de acceso y conectarlo al par de distribución existente, siempre que haya puertos y capacidad disponibles. Así podemos ampliar una sede por etapas y concentrar la inversión donde aumente la demanda.

### 🏢 Modelo físico propuesto

Con la estructura virtual definida, trasladamos el diseño a un plano en planta. En Santo Domingo ubicamos los equipos de acceso en los edificios A y B. En Santiago y La Romana representamos la distribución de cada sucursal y sus puestos de trabajo. El plano reúne las tres sedes en una misma vista para que se pueda seguir el recorrido desde una computadora hasta el router que conecta su oficina con el proveedor de Internet.

[![Plano físico de NLS en Santo Domingo, Santiago y La Romana](./imagenes/plano%20fisico.png)](./imagenes/plano%20fisico.png)

La vista de PNETLab conserva la segmentación por áreas y el detalle de los enlaces redundantes. El plano físico simplifica el cableado para mostrar dónde se ubicaría cada equipo. Con ambas vistas definimos el modelo que usamos como base para el inventario y el presupuesto de NLS.
