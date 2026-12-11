🍺 BURZUM BEER 

> **Sistema Integral de Gestión de Inventario, Sala y Comandas en Python**

## 🍺 Acerca del Proyecto

**BURZUM BEER** es un sistema ERP / POS diseñado para la administración operativa de un GastroPub temático (inspirado en la aviación militar de la Segunda Guerra Mundial, la cerveza artesanal y el rock/metal).

El software gestiona tres fases operativas clave de negocio:
1. **📦 Bodega e Inventario:** Control de existencias en mililitros para barriles de cerveza artesanal (`Spitfire`, `B-17 Stout`, `P-51 Mustang`) y unidades para cocina (`Alitas del Comando`, `Hamburguesa Taskita`).
2. **📍 Sala y Mesas:** Control del estado físico de las mesas (`Libre` / `Ocupada`), capacidad de comensales y seguimiento de comandas.
3. **💳 Facturación y Cierre:** Sumatoria automatizada de consumo por ítem, cálculo exacto de la cuenta a pagar y liberación inmediata de la mesa.

---

## 🎯 Requerimientos del Sistema

El desarrollo sigue los estándares formativos **SENA ADSO / ISO-IEC-IEEE 12207**:

### 📋 Requerimientos Funcionales (RF)

| Código | Requerimiento Funcional | Descripción de la Lógica de Negocio |
| :---: | :--- | :--- |
| **RF-01** | **Gestión de Catálogo** | Registrar, buscar y listar productos con ID único, nombre, precio por ml/unidad, categoría y stock inicial. |
| **RF-02** | **Control de Stock y Reposición** | Descontar existencias automáticamente tras cada pedido e ingresar nuevo stock mediante el módulo de reposición. |
| **RF-03** | **Gestión de Sala** | Marcar mesas como ocupadas/libres y listar mesas filtradas por su estado actual. |
| **RF-04** | **Registro de Comandas** | Asignar pedidos a mesas ocupadas validando previamente la disponibilidad real de productos en bodega. |
| **RF-05** | **Cierre y Facturación** | Consolidar la comanda de la mesa, calcular el total a pagar y liberar la mesa reseteando su consumo. |
| **RF-06** | **Precarga de Datos Semilla** | Inicializar el sistema con 5 productos y 5 mesas preconfiguradas para pruebas operativas inmediatas. |

### 🛡️ Requerimientos No Funcionales (RNF)

* **RNF-01 (Mantenibilidad & SOLID):** Desacoplamiento estricto entre entidades (`modelos.py`/`entidades.py`), controladores de reglas de negocio (`gestores.py`) e interfaz CLI (`main.py`).
* **RNF-02 (Robustez & Validaciones):** Manejo defensivo de excepciones (`ValueError`) impidiendo ventas en mesas libres, sobreventa sin stock o IDs duplicados.
* **RNF-03 (Rendimiento):** Operaciones de búsqueda en tiempo constante O(1) gracias al uso de tablas hash (`Dict[int, T]`).
* **RNF-04 (Portabilidad):** Ejecución multiplataforma en Windows, Linux y macOS sobre cualquier intérprete Python 3.10+.

---

## ⚡ Problemáticas que Soluciona

El sistema elimina las principales fallas operativas de los establecimientos gastronómicos tradicionales:

<details open>
<summary><b>1. 📉 Descontrol de Stock en Cerveza Artesanal</b></summary>
<br>

> **Problema:** La cerveza de barril se sirve en distintas medidas (pintas de 500ml, jarras de 1000ml, catas de 250ml), lo que suele descuadrar los conteos por litros al final de la jornada.
> 
> **Solución BURZUM BEER:** Registrar las existencias en **mililitros exactos** (ej. 50.000 ml = 50 L) y descontar la cantidad justa consumida en cada transacción.

</details>

<details open>
<summary><b>2. 🚫 Venta Fantasma en Mesas Libres</b></summary>
<br>

> **Problema:** Cargar comandas por error a mesas vacías o números inexistentes.
> 
> **Solución BURZUM BEER:** Validación en dos capas (interfaz `main.py` y controlador `gestores.py`). El sistema rechaza inmediatamente cualquier pedido dirigido a una mesa en estado `Libre`.

</details>

<details open>
<summary><b>3. ❌ Sobreventa sin Existencias (Stock Negativo)</b></summary>
<br>

> **Problema:** Vender productos o cervezas agotados en bodega.
> 
> **Solución BURZUM BEER:** La entidad `Producto` verifica el stock disponible antes de agregarlo a la mesa. Si el pedido supera la existencia, lanza una excepción `ValueError` y cancela la operación.

</details>

<details open>
<summary><b>4. 📊 Errores en la Sumatoria de la Cuenta</b></summary>
<br>

> **Problema:** Cobros erróneos por cálculos manuales al momento de entregar la factura al cliente.
> 
> **Solución BURZUM BEER:** Cálculo automático mediante `calcular_total()` sumando de forma inmutable los subtotales de la comanda.

</details>

---

## 🏗️ Arquitectura del Sistema y Diagramas de Flujo

El proyecto sigue una estructura modular limpia orientada a objetos en 3 capas:

```text
Burzum_Beer_Python/
│
├── 📄 modelos.py / entidades.py  # Capa de Dominio (Clases Producto y Mesa)
├── ⚙️ gestores.py               # Capa de Control (GestorInventario y GestorMesas)
├── 🧪 prueba_integracion.py     # Suite de Pruebas y Validación de Excepciones
└── 🖥️ main.py                   # Capa de Presentación (Interfaz CLI Interactiva)
```

---

### 🔀 1. Diagrama de Flujo Principal del Sistema (Renderizado en GitHub con Mermaid)

> *GitHub renderizará este bloque directamente como un gráfico vectorial interactivo:*

```mermaid
flowchart TD
    %% Estilos de Nodos
    classDef inicio fill:#1f2937,stroke:#3b82f6,stroke-width:2px,color:#fff;
    classDef menu fill:#1e293b,stroke:#64748b,stroke-width:2px,color:#fff;
    classDef proceso fill:#0f172a,stroke:#38bdf8,stroke-width:1px,color:#fff;
    classDef decision fill:#312e81,stroke:#818cf8,stroke-width:2px,color:#fff;
    classDef exito fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#fff;
    classDef error fill:#7f1d1d,stroke:#f87171,stroke-width:2px,color:#fff;

    Inicio([🚀 Inicio main.py]):::inicio --> InitGestores[📦 Inicializar GestorInventario & GestorMesas]:::proceso
    InitGestores --> CargaSeed[🌱 Cargar Datos Iniciales: 5 Productos, 5 Mesas]:::proceso
    CargaSeed --> Menu[🖥️ Mostrar Menú Principal 1-7]:::menu

    %% Opción 1: Ver Sala
    Menu -->|Opción 1| VerSala[📍 Listar Mesas Libres y Ocupadas]:::proceso
    VerSala --> Menu

    %% Opción 2: Ocupar Mesa
    Menu -->|Opción 2| PedirMesaOcupar[Ingrese ID de Mesa]:::proceso
    PedirMesaOcupar --> BuscarMesaOcupar{¿Mesa existe?}:::decision
    BuscarMesaOcupar -->|No| ErrMesaNoExiste[❌ ValueError: Mesa no existe]:::error
    BuscarMesaOcupar -->|Sí| ValEstadoOcupar{¿Está Libre?}:::decision
    ValEstadoOcupar -->|No| ErrMesaYaOcupada[❌ ValueError: Mesa ya ocupada]:::error
    ValEstadoOcupar -->|Sí| OcuparMesaAct[🟢 Cambiar ocupada = True]:::exito
    OcuparMesaAct --> Menu

    %% Opción 3: Agregar Pedido
    Menu -->|Opción 3| PedirMesaPedido[Ingrese ID de Mesa]:::proceso
    PedirMesaPedido --> ValMesaExistePedido{¿Mesa existe?}:::decision
    ValMesaExistePedido -->|No| ErrMesaNoExiste:::error
    ValMesaExistePedido -->|Sí| ValMesaOcupadaPedido{¿Está Ocupada?}:::decision
    ValMesaOcupadaPedido -->|No| ErrMesaLibrePedido[⚠️ Mesa LIBRE: Ocupar primero]:::error
    ValMesaOcupadaPedido -->|Sí| MostrarCat[📋 Mostrar Catálogo y Pedir ID Producto y Cantidad]:::proceso
    MostrarCat --> ValStock{¿Stock suficiente?}:::decision
    ValStock -->|No| ErrStock[❌ ValueError: Stock insuficiente]:::error
    ValStock -->|Sí| DescontarStock[📉 producto.descontar_stock]:::proceso
    DescontarStock --> AgregarComanda[📝 mesa.agregar_pedido]:::exito
    AgregarComanda --> Menu

    %% Opción 4: Cerrar Cuenta
    Menu -->|Opción 4| PedirMesaCierre[Ingrese ID de Mesa a cerrar]:::proceso
    PedirMesaCierre --> ValMesaCierre{¿Mesa Ocupada?}:::decision
    ValMesaCierre -->|No| ErrMesaYaLibre[⚠️ Mesa ya está libre]:::error
    ValMesaCierre -->|Sí| ImprimirComanda[🧾 Mostrar desglose de consumo]:::proceso
    ImprimirComanda --> CalcTotal[💰 mesa.calcular_total]:::proceso
    CalcTotal --> LiberarMesa[🧹 mesa.liberar: limpia consumo y ocupada = False]:::exito
    LiberarMesa --> Menu

    %% Opción 5 y 6: Inventario
    Menu -->|Opción 5| VerInventario[📦 Listar productos y stock en ml/unidades]:::proceso
    VerInventario --> Menu
    Menu -->|Opción 6| ReponerStock[🚚 producto.reponer_stock]:::exito
    ReponerStock --> Menu

    %% Opción 7: Salir
    Menu -->|Opción 7| Salir([👋 Salir del Sistema]):::inicio

    ErrMesaNoExiste --> Menu
    ErrMesaYaOcupada --> Menu
    ErrMesaLibrePedido --> Menu
    ErrStock --> Menu
    ErrMesaYaLibre --> Menu
```

---

### 🎨 2. Diagrama de Arquitectura de Capas & Flujo Visual (Esquema Integrado Unicode)

```text
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   🖥️ CAPA DE PRESENTACIÓN (main.py)                             │
├──────────────────────────────────────────────────────────────────────────────────────────────────┤
│  • Captura entrada de usuario mediante menú interactivo (Opciones 1 - 7).                       │
│  • Manejo global de excepciones (try ... except ValueError) para una UX amigable y fluida.       │
└─────────────────────────────────┬────────────────────────────────────────────────────────────────┘
                                  │
                                  ▼ Invocación de Métodos de Control
┌─────────────────────────────────┴────────────────────────────────────────────────────────────────┐
│                                    ⚙️ CAPA DE CONTROL (gestores.py)                              │
├──────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                  │
│  ┌─────────────────────────────────────────┐     ┌────────────────────────────────────────────┐  │
│  │           GestorInventario              │     │                GestorMesas                 │  │
│  ├─────────────────────────────────────────┤     ├────────────────────────────────────────────┤  │
│  │ • self.productos: Dict[int, Producto]   │     │ • self.mesas: Dict[int, Mesa]              │  │
│  │ • agregar_producto(producto)            │     │ • agregar_mesa(mesa)                       │  │
│  │ • buscar_producto(id) -> Producto       │     │ • buscar_mesa(id) -> Mesa                  │  │
│  │ • reponer_stock(id, cantidad)           │     │ • ocupar_mesa(id)                          │  │
│  │ • listar_productos() -> List[Producto]  │     │ • agregar_pedido_a_mesa(id, prod, cant)    │  │
│  └──────────────────┬──────────────────────┘     │ • liberar_mesa(id) -> float               │  │
│                     │                            └─────────────────────┬──────────────────────┘  │
└─────────────────────┼──────────────────────────────────────────────────┼─────────────────────────┘
                      │                                                  │
                      ▼ Opera y Modifica                                 ▼ Coordina y Almacena
┌─────────────────────┴──────────────────────────────────────────────────┴─────────────────────────┐
│                                  📄 CAPA DE DOMINIO (modelos.py / entidades.py)                  │
├──────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                  │
│  ┌─────────────────────────────────────────┐     ┌────────────────────────────────────────────┐  │
│  │                Producto                 │     │                    Mesa                    │  │
│  ├─────────────────────────────────────────┤     ├────────────────────────────────────────────┤  │
│  │ • id_producto: int                      │     │ • id_mesa: int                             │  │
│  │ • nombre: str                           │     │ • capacidad: int                           │  │
│  │ • precio: float                         │     │ • ocupada: bool                            │  │
│  │ • categoria: str                        │     │ • consumo: List[Dict]                      │  │
│  │ • stock: float (ml / unidades)          │     ├────────────────────────────────────────────┤  │
│  ├─────────────────────────────────────────┤     │ • ocupar()                                 │  │
│  │ • descontar_stock(cantidad)             │ ◄───┤ • agregar_pedido(producto, cantidad)      │  │
│  │ • reponer_stock(cantidad)               │     │ • calcular_total() -> float                │  │
│  └─────────────────────────────────────────┘     │ • liberar()                                │  │
│                                                  └────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

### ⏱️ 3. Diagrama de Secuencia UML (Proceso de Venta y Validación de Comanda)

> *Este diagrama representa la interacción dinámica en tiempo de ejecución entre los objetos:*

```mermaid
sequenceDiagram
    autonumber
    actor ClienteMesero as 🤵 Mesero / Usuario
    participant CLI as 🖥️ main.py
    participant GM as ⚙️ GestorMesas
    participant M as 📍 Mesa #1
    participant P as 🍺 Producto (Spitfire)

    ClienteMesero->>CLI: Selecciona Opción 3 (Agregar Pedido)
    CLI->>ClienteMesero: Solicita ID de Mesa (#1)
    CLI->>GM: buscar_mesa(1)
    GM-->>CLI: Retorna Mesa #1
    
    alt Mesa está LIBRE
        CLI-->>ClienteMesero: ⚠️ "La mesa está LIBRE. Debe ocuparla primero."
    else Mesa está OCUPADA
        CLI->>ClienteMesero: Muestra Catálogo y solicita ID Producto (1) y Cantidad (1000 ml)
        CLI->>GM: agregar_pedido_a_mesa(id_mesa=1, producto, cantidad=1000)
        
        rect rgb(15, 23, 42)
            note over GM,P: Verificación de Reglas de Negocio & Stock
            GM->>P: descontar_stock(1000)
            alt Stock Insuficiente (< 1000 ml)
                P-->>GM: ❌ raise ValueError("Stock insuficiente")
                GM-->>CLI: Captura ValueError
                CLI-->>ClienteMesero: ❌ "ERROR: Stock insuficiente en bodega"
            else Stock Suficiente (>= 1000 ml)
                P->>P: Resta stock (stock -= 1000)
                P-->>GM: Stock actualizado OK
                GM->>M: agregar_pedido(producto, 1000)
                M->>M: Calcula subtotal y añade a self.consumo
                M-->>GM: Pedido registrado OK
                GM-->>CLI: Confirmación exitosa
                CLI-->>ClienteMesero: ✅ "¡1000 ml de Spitfire agregados con éxito a Mesa #1!"
            end
        end
    end
```

---

## 🚀 Guía de Instalación y Ejecución

### Requisitos
* Python 3.10 o superior instalado.

### Pasos de Ejecución

1. **Abrir la terminal en la carpeta del proyecto:**
   ```bash
   cd Burzum_Beer_Python
   ```

2. **Ejecutar la suite de pruebas de integración:**
   ```bash
   python prueba_integracion.py
   # En Windows si usas el lanzador nativo:
   py prueba_integracion.py
   ```

3. **Iniciar la interfaz del sistema (CLI):**
   ```bash
   python main.py
   ```

---

## 🚀 Proyección Futura (Roadmap)

- [x] **Fase 1: Core CLI In-Memory (Completada)**
  - Modelado de clases POO en Python con principios SOLID.
  - Validación de stock en ml, gestión de mesas y cobro de comandas.
  - Interfaz de menú interactivo en consola y pruebas automatizadas.

- [ ] **Fase 2: Persistencia de Datos Relacional**
  - Implementación de base de datos **SQLite / PostgreSQL**.
  - Integración de Mapeo Objeto-Relacional con **SQLAlchemy**.
  - Histórico de transacciones, caja diaria y reportes de ventas.

- [ ] **Fase 3: Backend API RESTful & GUI Web**
  - Creación de servicios web con **FastAPI** / **Flask**.
  - Interfaz web interactiva para meseros desarrollada en **React / Vue.js**.
  - Tablero de control de sala dinámico con mapa visual de mesas.

- [ ] **Fase 4: Innovación IoT — BURZUM SQUADRON (Smart Taps & Flight App)**
  - Integración con válvulas IoT en tiradores de cerveza artesanal (*Smart Taps*).
  - Aplicación Móvil (*Flight App*) para autoservicio de clientes y pago sin contacto.
  - Telemetría en tiempo real de barriles (temperatura, presión y volumen restante).

---

<p align="center">
  <sub>Desarrollado por Gonzalo Lizcano para BURZUM BEER • 2026</sub>
</p>

