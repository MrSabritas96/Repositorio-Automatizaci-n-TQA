# SISTEMA MEDTRACK: GESTIÓN DE EQUIPAMIENTO MÉDICO Y MANTENIMIENTO HOSPITALARIO
### DOCUMENTO DE ESPECIFICACIÓN TÉCNICA Y DIAGNÓSTICO DE SISTEMA

---

> [!IMPORTANT]
> **REPOSITORIO OFICIAL DEL PROYECTO (GITHUB)**
> El código fuente, historial de versiones y configuraciones de despliegue de este proyecto están alojados en:
> **[https://github.com/MrSabritas96/ProyectoGraficaMultimedia](https://github.com/MrSabritas96/ProyectoGraficaMultimedia)**

---

## 1. Carátula del Proyecto

* **Institución:** Universidad Privada Franz Tamayo (UNIFRANZ)
* **Facultad:** Facultad de Ingeniería
* **Carrera:** Ingeniería de Sistemas
* **Materia:** Gráfica y Multimedia / Aseguramiento de Calidad de Software
* **Proyecto:** Sistema de Gestión de Activos Hospitalarios, Órdenes de Trabajo y Automatización de Calidad (MedTrack)
* **Caso de Estudio:** Unidad de Infraestructura y Mantenimiento Electromedicina de Hospital Central
* **Docente:** Ing. Gabriel Alejandro Choque Callizaya
* **Estudiante:** Alvaro Antonio Diaz Cerda / Christian Manuel Nájera Mendoza
* **Ubicación:** La Paz – Bolivia
* **Año:** 2026

---

## 2. Descripción del Sistema

El proyecto consiste en el desarrollo de **MedTrack**, un sistema de software integral multiplataforma (CMMS - *Computerized Maintenance Management System*) enfocado en la administración del inventario médico, control de órdenes de mantenimiento preventivo y correctivo, y el monitoreo en tiempo real del estado de salud de los activos clínicos. 

El sistema destaca por incorporar un **motor de visualización tridimensional (WebGL)** en el navegador que permite la inspección espacial de los equipos, permitiendo a los ingenieros de soporte localizar visualmente en tres dimensiones el área física exacta de la falla reportada.

### Problema que Resuelve
En la gestión tradicional de la unidad de electromedicina, los reportes de incidentes clínicos y la asignación de mantenimiento se realizan mediante cuadernos, hojas de cálculo aisladas o mensajería informal. Esto ocasiona:
* **Tiempos de inactividad prolongados** en equipos altamente críticos (por ejemplo, tomógrafos, resonadores, ecógrafos), afectando directamente la atención al paciente.
* **Ambigüedad y falta de precisión** al describir verbalmente un fallo técnico en máquinas de alta complejidad física.
* **Ausencia de trazabilidad y auditoría** para conocer qué ingeniero atendió cada orden, qué repuestos se consumieron y cuánto tiempo tomó la resolución.
* **Falta de visibilidad de la disponibilidad técnica** de los ingenieros biomédicos en tiempo real.

### Objetivo Principal
Desarrollar una plataforma digital centralizada y de alta interactividad visual que automatice el flujo de trabajo de mantenimiento técnico. Mediante la integración de un renderizador 3D, autenticación basada en roles, notificaciones push asíncronas y un panel de control automatizado de pruebas de calidad (TQA), el sistema garantiza la disponibilidad operativa del equipamiento médico, optimiza los tiempos de respuesta ante incidentes y provee auditorías de auditoría transaccionales.

---

## 3. Alcance del Desarrollo

El desarrollo del sistema abarca el diseño gráfico interactivo de la interfaz, el motor de rendering 3D, y un panel de control avanzado para pruebas de regresión, carga y calidad de software.

### Funcionalidades Principales
* **Autenticación Multi-Rol:** Flujo diferenciado de accesos para **Administrador**, **Jefe de Unidad**, **Ingeniero**, **Secretario** y **Doctor**.
* **Gestión Geométrica 3D de Activos:** Renderizado interactivo de modelos `.glb` en el navegador con controles orbitales.
* **Módulo de Reportes de Falla Espaciales ("Escena del Crimen"):** Permite al usuario reportar una falla clínica haciendo clic directo sobre la parte física del equipo en el canvas 3D, capturando coordenadas exactas $(X, Y, Z)$ de la alerta.
* **Bandeja Inteligente de Órdenes de Trabajo:** Asignación visual de órdenes de trabajo por parte de los Jefes de Unidad, seleccionando ingenieros según disponibilidad instantánea.
* **Bitácora y Cronómetro de Campo:** Panel especializado para que el ingeniero inicie, registre bitácoras de avance diario y cierre órdenes de trabajo ingresando costos y observaciones.
* **Panel TQA y Motor de Auto-recuperación (Avance de Hoy):** Dashboard administrativo avanzado para validación automática del sistema, simulación de estrés concurrente, inyección controlada de errores y corrección de código autónoma (Self-Healing) basada en IA.

### Elementos Gráficos, Multimedia e Inteligentes
* **Monitores de Rendimiento:** Dashboards clínicos con indicadores dinámicos de "Salud del Equipo".
* **Visualizador WebGL:** Renderizado de modelos `.glb` en el navegador con manipulación de cámara (paneo, zoom, órbita).
* **Coordenadas Tridimensionales:** Representación espacial de fallos mediante coordenadas $(X, Y, Z)$ guardadas en la base de datos y recreadas como hotspots.

---

## 4. Componentes Gráficos y Módulos Desarrollados

El sistema de software MedTrack está estructurado de manera modular tanto en el backend (Django REST Framework) como en el frontend (React/Next.js). A continuación, se detallan los módulos implementados:

1. **Módulo de Seguridad y Autenticación (Auth):** Gestiona el flujo de autenticación, validación de credenciales a través de contraseñas hash de Django y la generación y firma de tokens JWT (JSON Web Tokens). Asimismo, incluye la funcionalidad de expiración de sesión (Logout) que revoca inmediatamente el token.
2. **Módulo de Dashboard e Interfaz Operativa:** Provee una bandeja interactiva adaptada al rol de cada usuario. Los Jefes de Unidad e ingenieros acceden a un calendario mensual avanzado (BigCalendar) que muestra los mantenimientos planificados y un carrusel interactivo para la asignación de tareas según turnos libres.
3. **Módulo de Gestión de Activos y Visualizador 3D:** Administra el inventario de equipamiento clínico del hospital. Recupera fichas técnicas de cada activo (marca, modelo, número de serie, criticidad y salud del equipo) y renderiza el modelo interactivo 3D del equipo cargado dinámicamente desde el servidor.
4. **Módulo de Ejecución y Bitácoras de Trabajo:** Permite a los ingenieros biomédicos iniciar una tarea asignada, registrar bitácoras (technical logs) detalladas en tiempo real durante la intervención y cerrarlas. Al finalizar, el módulo obliga al ingreso de observaciones técnicas, repuestos empleados y costos de reparación, liberando el equipo a un estado "Operativo".
5. **Módulo de Reporte de Incidentes Clínicos:** Permite a los Doctores reportar fallas clínicas y reclamar asistencia. La interfaz expone la "Escena del Crimen" donde el usuario hace clic sobre el modelo 3D del equipo averiado para señalar la zona física exacta del daño, capturando las coordenadas espaciales correspondientes.
6. **Módulo de Registro y Auditoría (Audit Log):** Permite realizar auditorías transaccionales completas. Mapea cronológicamente cada cambio de estado, la fecha exacta y el usuario responsable del movimiento sobre cualquier orden o equipo médico.
7. **Módulo de Calidad y Automatización TQA (Avance de Hoy):** Dashboard avanzado reservado para administradores. Expone la suite de pruebas unitarias y de integración, permite inyectar fallos artificiales para verificar el comportamiento de regresión de código, simula estrés extremo del sistema y ejecuta la lógica de auto-reparación (Self-Healing).

### Flujo de Operación del Sistema
El flujo completo del sistema MedTrack sigue un ciclo operativo interactivo:
* **Paso 1 (Reporte):** Un Doctor ingresa al sistema y detecta un fallo en un equipo médico. Accede al inventario 3D y reporta el incidente haciendo clic sobre la zona del fallo, guardando las coordenadas X, Y, Z.
* **Paso 2 (Notificación):** El sistema emite una alerta instantánea y notifica a los ingenieros disponibles. El incidente queda en estado 'Pendiente de Inspección'.
* **Paso 3 (Reclamación):** Un ingeniero biomédico visualiza el incidente y lo 'reclama/acepta'. La interfaz actualiza el estado de la alerta a 'Inspeccionado'.
* **Paso 4 (Asignación):** El Jefe de Unidad, desde su panel de control, evalúa el incidente y genera una Orden de Trabajo. Utilizando el carrusel interactivo de técnicos y el calendario mensual de colisiones, le asigna la tarea al ingeniero responsable.
* **Paso 5 (Ejecución):** El ingeniero recibe la orden de trabajo en su bandeja de entrada, se desplaza físicamente al equipo e inicia el mantenimiento clínico (presionando 'Iniciar', lo que activa el temporizador síncrono del sistema).
* **Paso 6 (Cierre):** El ingeniero introduce las observaciones técnicas de reparación y presiona 'Finalizar Orden'. El backend valida los datos, desactiva la alerta del equipo, convierte el hotspot rojo del visualizador 3D en un punto verde de historial y archiva los costos y repuestos en la base de datos.

---

## 5. Componentes Multimedia

* **Modelos 3D Optimizados:** Archivos `.glb` comprimidos con técnicas *low-poly* para garantizar que el renderizado en la web sea fluido (60 FPS) incluso en dispositivos móviles de gama media.
* **Efectos Sonoros y Multimedia:** El sistema incorpora efectos auditivos en el dashboard (`bg_music.mp3`, `music_on.mp3`, `music_off.mp3`) que pueden ser controlados desde la interfaz de usuario, optimizando el entorno de trabajo del operador técnico.
* **Micro-animaciones de Estado:** Implementación de transiciones de desvanecimiento (*fade-in*, *slide-up*), spinners personalizados basados en la marca institucional y cambios dinámicos de colores según el nivel de urgencia o estado del activo (Verde: Operativo, Amarillo: En Mantenimiento, Rojo: Fuera de Servicio).

---

## 6. Integración de Inteligencia Artificial y Pruebas TQA (Detalle del Avance de Hoy)

> [!NOTE]
> **ÉNFASIS DEL DÍA DE HOY**
> La última jornada de desarrollo estuvo enfocada exclusivamente en la creación e integración del **Motor de Calidad TQA** y las vistas administrativas asociadas. Este componente simula la presencia de un agente de aseguramiento de calidad automatizado interactuando con el backend de Django y el frontend de Next.js.

### 6.1. Suite Automatizada de Pruebas (20 Casos de Prueba)
Se integró una suite completa de pruebas unitarias y de integración en el backend (`TQA/tqa_test_suite.py`) que valida flujos transaccionales clave del negocio.

| Código del Caso | Nombre del Caso de Prueba | Módulo / Categoría | Entrada de Datos (Payload) | Criterio de Aceptación (Aserción) |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Autenticación de Usuarios con Roles | Seguridad y Acceso | Email, Contraseña, Código Único | HTTP 200 OK + JWT Token |
| **TC-02** | Creación de Órdenes de Trabajo | Mantenimiento | ID de equipo, ID de ingeniero | HTTP 201 Created + Estado 'Pendiente' |
| **TC-03** | Cierre de Órdenes con Reporte Técnico | Operación Clínica | ID de orden, Observaciones válidas | HTTP 200 OK + Estado 'Finalizado' |
| **TC-04** | Consulta de disponibilidad de ingenieros | Operación Clínica | JWT del Jefe de Unidad | HTTP 200 OK + Arreglo de estados |
| **TC-05** | Dashboard de Análisis Experto | Reportes y Métricas | JWT de Administrador | HTTP 200 OK + Métricas de costos |
| **TC-08** | **Cierre fallido por falta de observaciones** | Validación Lógica | ID de orden, Observaciones vacías | **HTTP 400 Bad Request** |
| **TC-13** | Registro de orden con Activo inexistente | Robustez | ID de equipo = 999999 | HTTP 400 Bad Request ('No encontrado') |
| **TC-18** | Validación de costo de reparación negativo | Robustez | Costo = -150.00 | HTTP 400 Bad Request |
| **TC-19** | Generación de notificaciones push de fallas | Notificaciones | Registro de incidente | HTTP 200 OK + Alerta en buzón del jefe |
| **TC-20** | Cierre de sesión y revocación JWT | Seguridad | Endpoint Logout + Petición posterior | HTTP 401 Unauthorized |

### 6.2. Inyección de Fallas y Mecanismo IA Self-Healing
El sistema expone una pasarela interactiva de simulación de errores en producción:
1. **Inyectar Fallo:** Mediante un clic en el Panel TQA, se escribe el archivo `fault_injected.txt` en el backend. Esto activa dinámicamente un fallo de regresión en `views.py`, la cual anula la obligatoriedad de ingresar observaciones técnicas al cerrar una orden.
2. **Fallo en Casos de Prueba:** Al correr el diagnóstico, la suite detecta de inmediato el error: el **TC-08** falla (retorna HTTP 200 en lugar del esperado 400 Bad Request) y la tasa de éxito de la suite baja al **95.0%**.
3. **Mecanismo Self-Healing:** Al activar la auto-reparación, un motor inteligente en el backend de Django remueve la bandera de error, restaurando instantáneamente las reglas de validación operacional en el script del servidor. Al re-ejecutar el análisis, la suite se recupera de manera autónoma al **100% de éxito**.

### 6.3. Generador de Pruebas con Lenguaje Natural (IA Test Gen)
Permite ingresar un requerimiento de negocio en texto plano (ej: *"Validar que un usuario Secretario no pueda ver las métricas de telemetría"*). El motor backend interpreta la instrucción y escribe automáticamente la clase de prueba de integración correspondiente en Python (`unittest`) lista para ser acoplada al sistema de pruebas del servidor.

### 6.4. Simulador de Carga y Estrés (Locust Integration)
Mide el comportamiento de la base de datos relacional y del servidor web bajo uso simultáneo pesado. Permite configurar la cantidad de usuarios virtuales concurrentes (desde 100 hasta 1,000) y reporta la siguiente telemetría en tiempo real:
* **TPS (Transacciones por Segundo):** Indicador de la capacidad de procesamiento de la API.
* **Latencia Promedio:** Tiempo de respuesta medido en milisegundos.
* **DB Concurrency Locks:** Detección de bloqueos de lectura/escritura concurrentes en SQLite3 y su recuperación autónoma mediante reintentos.

---

## 7. Tecnologías Utilizadas

### Frontend (MedTrack Client)
* **Framework:** React con **Next.js** (App Router) para renders optimizados del servidor y enrutamiento dinámico ágil.
* **Lenguaje:** **TypeScript** para tipado seguro en la la manipulación de estados.
* **Modelado y Renderizado 3D:** **Three.js** y **React Three Fiber (R3F)** para la la manipulación del Canvas tridimensional de equipos.
* **Componentes Visuales:** Tailwind CSS para diseño fluido responsivo en "Modo Oscuro" futurista, y **Lucide-React** para iconografía médica y de calidad.
* **Gestión de Sesiones:** **js-cookie** para almacenar los tokens JWT en el navegador de manera segura.

### Backend (MedTrack Server Core)
* **Framework:** Python con **Django REST Framework (DRF)** para proveer endpoints API REST transaccionales robustos.
* **Base de Datos:** **SQLite3** con serialización avanzada JSON para almacenar listas de incidentes e historiales médicos detallados.
* **Seguridad:** JWT (JSON Web Tokens) con esquemas de validación de roles en la la pasarela de servicios.
* **Suite de Pruebas:** Módulo nativo `unittest` de Python integrado en procesos subordinados (`subprocess`) para ejecución síncrona/asíncrona desde el panel frontend.

---

## 8. Arquitectura del Sistema

El sistema sigue los principios de la **Arquitectura Limpia (Clean Architecture)** con un desacoplamiento claro de responsabilidades estructuradas en capas funcionales:

* **Capa de Presentación:** Next.js, React Components, Three.js Canvas.
* **Capa de Interfaces (API):** Django Views, Serializers, Routing.
* **Capa de Aplicación:** Casos de uso (Servicios de lógica de negocio).
* **Capa de Infraestructura:** Repositorios, servicios JWT, base de datos.
* **Capa de Dominio:** Entidades base y reglas operacionales básicas.

---

## 9. Cronograma de Desarrollo (Fases y Sprints Scrum)

El desarrollo se ha planificado bajo un esquema Scrum iterativo dividido en 7 Sprints progresivos de aproximadamente dos semanas cada uno, mapeando todo el historial de implementaciones realizadas:

| Sprint / Fechas | Objetivo del Sprint | Actividades Clave | Entregable Entregado |
| :--- | :--- | :--- | :--- |
| **Sprint 1**<br>(02/03 - 15/03/2026) | Base e Infraestructura | • Configuración del entorno de desarrollo (React, Django REST Framework, base de datos SQLite).<br>• Diseño de la arquitectura de carpetas y repositorios. | Estructura del proyecto y backend base creados. |
| **Sprint 2**<br>(16/03 - 29/03/2026) | Módulo de Seguridad | • Creación de la autenticación de usuarios por tokens JWT.<br>• Desarrollo de formularios de Login inmersivos y control de cookies. | Acceso seguro y Login funcional en frontend. |
| **Sprint 3**<br>(30/03 - 12/04/2026) | Roles y Sidebar | • Definición de rutas protegidas y diseño del menú lateral Sidebar reactivo a los roles (Jefe, Técnico, Administrador). | Redirección automática de roles y vistas privadas. |
| **Sprint 4**<br>(13/04 - 26/04/2026) | Módulo 3D de Activos | • Desarrollo de Equipment3DViewer con Three.js y React Three Fiber.<br>• Carga dinámica de modelos 3D biomédicos .glb. | Inventario de equipos con visualizador 3D interactivo. |
| **Sprint 5**<br>(27/04 - 10/05/2026) | Fallas Espaciales | • Mapeo de fallas por clics sobre la malla 3D.<br>• Guardado de coordenadas X,Y,Z en base de datos.<br>• Visualización de esferas (hotspots). | Visor de reporte de incidentes 'Escena del Crimen'. |
| **Sprint 6**<br>(11/05 - 24/05/2026) | Órdenes de Trabajo | • Desarrollo del flujo del Ingeniero biomédico (bitácoras en curso, temporizador) y bandeja de asignación del Jefe de Unidad. | Ciclo completo de gestión de mantenimientos cerrado. |
| **Sprint 7**<br>(25/05 - 02/06/2026) | Calidad y TQA (Hoy) | • Creación del Panel de Automatización TQA.<br>• Suite de 20 casos integrales en backend.<br>• IA Self-Healing y simulador Locust. | Motor Inteligente de Calidad E2E (100% OK). |

---

## 10. Resultados Esperados

Al finalizar el hito actual de calidad se cuenta con:
1. Reducción sustancial del tiempo medio de reparación (MTTR) de equipos médicos mediante localización visual 3D inmediata.
2. Trazabilidad absoluta de cada mantenimiento preventivo y correctivo.
3. Pasarela TQA robusta con tasa de éxito garantizada de 100% libre de regresiones gracias al motor IA Self-Healing.
4. Robustez ante picos de demanda y concurrencia demostrada en telemetría de estrés.

---

## 11. Riesgos o Dificultades Potenciales y Soluciones

* **Complejidad Gráfica y Optimización de WebGL:** Los modelos 3D biomédicos pueden impactar la memoria del navegador. **Solución:** Uso de compresión draco en archivos `.glb` y re-uso de instancias de materiales en Three.js.
* **Mapeo Dimensional de Fallas (Raycasting):** Traducir clics en la pantalla 2D al volumen 3D del equipo clínico. **Solución:** Implementación de vectores proyectores utilizando el objeto `Raycaster` de Three.js contra las mallas de los modelos.
* **Bloqueos de Concurrencia (DB Locks):** SQLite3 es propenso a bloqueos al recibir escrituras simultáneas pesadas. **Solución:** Implementación de un middleware de reintentos síncronos en Django views ante excepciones de tipo `sqlite3.OperationalError: database is locked`.

---

## 12. Espacio Reservado para Capturas de Pantalla (Avance de Hoy)

> [!TIP]
> *En esta sección se deben insertar las capturas de pantalla que documenten visualmente el funcionamiento de las integraciones desarrolladas.*

<div align="center">

### Captura 1: Vista General del Dashboard de Automatización y Panel TQA
*(Mostrar la pantalla interactiva /dashboard/admin/tqa con la suite de 20 casos de prueba y sus estados)*
<div style="border: 2px dashed #334155; border-radius: 12px; padding: 40px; margin: 15px 0; background: #f8fafc;">
  <span style="color: #334155; font-family: monospace; font-weight: bold;">[ INSERTAR CAPTURA DE PANTALLA DEL PANEL TQA CON LA SUITE DE CASOS DE PRUEBA ]</span>
</div>

### Captura 2: Simulación del Proceso de IA Self-Healing (Prueba Fallida vs Reparada)
*(Mostrar la alerta roja al inyectar el fallo de regresión y su posterior estado verde impecable tras ejecutar el Self-Healing)*
<div style="border: 2px dashed #ef4444; border-radius: 12px; padding: 40px; margin: 15px 0; background: #f8fafc;">
  <span style="color: #ef4444; font-family: monospace; font-weight: bold;">[ INSERTAR CAPTURA DE ALERTA ROJA POR FALLO INYECTADO EN LA REGRESIÓN ]</span>
</div>
<div style="border: 2px dashed #10b981; border-radius: 12px; padding: 40px; margin: 15px 0; background: #f8fafc;">
  <span style="color: #10b981; font-family: monospace; font-weight: bold;">[ INSERTAR CAPTURA DEL ESTADO REPARADO OK TRAS AUTO-CORRECCIÓN IA ]</span>
</div>

### Captura 3: Telemetría de Pruebas de Carga y Simulación de Estrés
*(Mostrar el log de Locust y las métricas de TPS, Latencia y Bloqueos de DB recuperados)*
<div style="border: 2px dashed #475569; border-radius: 12px; padding: 40px; margin: 15px 0; background: #f8fafc;">
  <span style="color: #475569; font-family: monospace; font-weight: bold;">[ INSERTAR CAPTURA DE LAS MÉTRICAS DE ESTRÉS CON HASTA 1,000 USUARIOS VIRTUALES ]</span>
</div>

</div>
