"""
Guías paso a paso por Dashboard WebAdmin para Sophos Firewall OS (SFOS) v22.0.

Inyecta el campo `gui_steps["sophos"]` en todos los pasos de todas las tecnologías
donde Sophos está habilitado, complementando la Consola CLI con el flujo exacto
en el WebAdmin de SFOS v22 (Monitor & analyze, Protect, Configure, System).
"""

from typing import Dict, Any

SFOS_VERSION = "Sophos Firewall OS (SFOS) v22.0 — WebAdmin"


def _g(menu_path: str, steps: list, verify: str, tip: str = "") -> Dict[str, Any]:
    return {
        "version": SFOS_VERSION,
        "menu_path": menu_path,
        "steps": steps,
        "verify": verify,
        "tip": tip or "En SFOS v22 puedes usar Monitor & analyze > Diagnostics > Policy tester y Log files / CTR (Audit Log) para correlacionar cambios antes/después.",
    }


# ==============================================================================
# 1. GUÍAS ESPECÍFICAS POR STEP KEY (NIVEL GRANULAR)
# ==============================================================================
STEP_SPECIFIC_SOPHOS_V22: Dict[str, Dict[str, Any]] = {
    # --- Descubrimiento L1-L7 (Sophos & Master Universal) ---
    "sophos_l1": _g(
        "Configure > Network > Interfaces  |  Monitor & analyze > Control center",
        [
            "Inicia sesión en WebAdmin de SFOS v22 y revisa el panel **Monitor & analyze > Control center > System health** (Health Check v22).",
            "Ve a **Configure > Network > Interfaces** y verifica el indicador de enlace (verde = Connected / rojo = Disconnected) en cada puerto físico y SFP.",
            "Haz clic en el puerto afectado para validar velocidad/dúplex negociada, MTU configurado y estado administrativo (Enabled).",
            "Ve a **Monitor & analyze > Diagnostics > System graphs > Interface** para observar errores físicos, drops y utilización en tiempo real.",
        ],
        "Interfaz en estado Connected (verde), velocidad/dúplex acorde al enlace y sin incremento de errores/drops en System graphs.",
        "Si es enlace de fibra SFP/SFP+, complementa la lectura de potencia óptica DDM desde CLI (Option 5 > 3: ethtool -m PortX).",
    ),
    "univ_l1": _g(
        "Configure > Network > Interfaces  |  Monitor & analyze > Diagnostics > System graphs",
        [
            "Ve a **Configure > Network > Interfaces** y confirma que la interfaz física/SFP esté habilitada y en estado **Connected**.",
            "Abre el detalle del puerto para verificar MTU, negociación automática o velocidad forzada y zona asignada.",
            "Revisa **Monitor & analyze > Diagnostics > System graphs** para detectar saturación o pérdidas físicas en la interfaz.",
        ],
        "Puerto físico UP/Connected, MTU consistente con el vecino y gráficas de tráfico sin descartes.",
    ),
    "sophos_l2": _g(
        "Configure > Network > Interfaces (Add VLAN / LAG / Bridge)  |  Configure > Network > Neighbors (ARP-NDP)",
        [
            "Ve a **Configure > Network > Interfaces** y expande el puerto padre para verificar todas las subinterfaces **VLAN (802.1Q)**, **LAG (LACP)** y **Bridges**.",
            "Haz clic en la VLAN o LAG para confirmar que el **VLAN ID**, el puerto padre y el modo LACP (802.3ad) coincidan con el switch adyacente.",
            "Ve a **Configure > Network > Neighbors (ARP-NDP)** para confirmar resolución de direcciones MAC/IP en el segmento L2.",
            "Si usas virtualización o HA, revisa **Configure > Network > Virtual MAC**.",
        ],
        "Subinterfaces VLAN y LAG en estado Connected y tabla ARP-NDP resolviendo la MAC esperada del vecino.",
    ),
    "univ_l2": _g(
        "Configure > Network > Interfaces  |  Configure > Network > Neighbors (ARP-NDP)",
        [
            "En **Configure > Network > Interfaces**, expande el puerto troncal para revisar VLAN IDs, interfaces Bridge y agregados LAG.",
            "En **Configure > Network > Neighbors (ARP-NDP)**, filtra por la interfaz o IP para validar el aprendizaje de direcciones MAC.",
        ],
        "VLANs y agregados LACP activos con entradas ARP/MAC válidas y sin flapping.",
    ),
    "sophos_l3": _g(
        "Configure > Network > Interfaces  |  Configure > Routing > Information  |  Monitor & analyze > Diagnostics > Tools",
        [
            "En **Configure > Network > Interfaces**, valida la dirección IP/máscara y la **Zona de Seguridad** (LAN, WAN, DMZ, VPN) de la interfaz.",
            "Ve a **Configure > Routing > Gateways** para confirmar que el Gateway WAN/MPLS esté en estado **Active (verde)** y pase su health-check.",
            "Ve a **Configure > Routing > Information** para consultar la tabla de enrutamiento activa (RIB/FIB).",
            "Ejecuta pruebas en **Monitor & analyze > Diagnostics > Tools > Route lookup**, **Ping** y **Traceroute** seleccionando la interfaz origen.",
        ],
        "Gateway activo (verde), ruta correcta en Route lookup y respuesta ICMP exitosa hacia el salto siguiente.",
    ),
    "univ_l3": _g(
        "Configure > Routing > Static routing / Gateways / Information  |  Monitor & analyze > Diagnostics > Tools",
        [
            "Verifica direccionamiento IP y zona en **Configure > Network > Interfaces**.",
            "Consulta la tabla de rutas en **Configure > Routing > Information** y el estado de gateways en **Configure > Routing > Gateways**.",
            "Valida el camino exacto con **Monitor & analyze > Diagnostics > Tools > Route lookup** y **Ping/Traceroute**.",
        ],
        "Route lookup devuelve la interfaz y gateway correctos para el prefijo destino.",
    ),
    "sophos_l4": _g(
        "Monitor & analyze > Current activities > Live connections  |  Monitor & analyze > Log viewer",
        [
            "Ve a **Monitor & analyze > Current activities > Live connections** y filtra por IP origen/destino o puerto TCP/UDP.",
            "Verifica en la fila de la conexión el **Firewall Rule ID**, el **NAT Rule ID** aplicado y el estado de la sesión (ESTABLISHED / SYN_SENT).",
            "Abre **Monitor & analyze > Log viewer**, selecciona el filtro **Firewall** y filtra por `Source IP` o `Destination IP` para detectar descartes (`Denied` / `Invalid traffic`).",
            "Usa **Monitor & analyze > Diagnostics > Policy tester** para simular el flujo sin afectar producción.",
        ],
        "Sesión visible en Live connections con regla Firewall/NAT esperada y sin eventos Denied en Log viewer.",
        "En SFOS v22, Policy tester permite validar qué regla Firewall/Web/IPS aplicará a un flujo específico en segundos.",
    ),
    "univ_l4": _g(
        "Monitor & analyze > Current activities > Live connections  |  Monitor & analyze > Log viewer",
        [
            "Abre **Monitor & analyze > Current activities > Live connections** y busca la IP del cliente o servidor.",
            "Inspecciona el puerto, protocolo, estado de conexión, Firewall Rule ID y NAT Rule ID.",
            "Revisa **Monitor & analyze > Log viewer** (módulo Firewall) para identificar paquetes descartados.",
        ],
        "Conexión activa en tabla stateful y tráfico permitido por la regla correspondiente.",
    ),
    "sophos_l5": _g(
        "System > System services > Services  |  System > Sophos Central  |  Configure > VPN",
        [
            "Ve a **System > System services > Services** y verifica que todos los servicios críticos (Firewall, IPS, Routing, VPN, Authentication) estén en estado **Running**.",
            "Ve a **System > Sophos Central** para confirmar que la sincronización con Sophos Central esté **Registered / Connected**.",
            "Para sesiones VPN activas, revisa **Monitor & analyze > Current activities > IPsec connections** y **SSL VPN**.",
        ],
        "Daemons del sistema en Running, estado de Sophos Central conectado y túneles VPN activos.",
    ),
    "univ_l5": _g(
        "System > System services > Services  |  Monitor & analyze > Current activities",
        [
            "Revisa el estado de los servicios del firewall en **System > System services > Services**.",
            "Valida túneles y sesiones activas en **Monitor & analyze > Current activities > IPsec connections / Live users**.",
        ],
        "Servicios operativos y sesiones de túnel/usuario activas sin reinicios inesperados.",
    ),
    "sophos_l6": _g(
        "Monitor & analyze > Log viewer  |  Protect > Rules and policies > SSL/TLS inspection rules",
        [
            "Abre **Monitor & analyze > Log viewer** y cambia el selector de módulo entre **Firewall**, **SSL/TLS**, **IPS**, **Authentication** y **System**.",
            "Para fallos de certificados o inspección HTTPS, ve a **Protect > Rules and policies > SSL/TLS inspection rules** y verifica exclusiones o perfiles de descifrado.",
            "Para auditar cambios recientes de configuración (antes y después), ve a **Monitor & analyze > Log viewer > Admin** o **Diagnostics > Log files / CTR**.",
        ],
        "Logs sin errores de handshake TLS ni bloqueos inesperados por perfil SSL/TLS.",
    ),
    "univ_l6": _g(
        "Protect > Rules and policies > SSL/TLS inspection rules  |  Monitor & analyze > Log viewer",
        [
            "En **Monitor & analyze > Log viewer**, selecciona **SSL/TLS** y **System** para detectar errores de certificados o descifrado.",
            "Verifica las reglas de inspección en **Protect > Rules and policies > SSL/TLS inspection rules**.",
        ],
        "Tráfico cifrado procesado correctamente y eventos visibles en Log viewer.",
    ),
    "sophos_l7": _g(
        "Monitor & analyze > Diagnostics > Packet capture  |  Monitor & analyze > Log viewer (IPS / App Filter)",
        [
            "Ve a **Monitor & analyze > Diagnostics > Packet capture**.",
            "Haz clic en **Configure**, ingresa un filtro BPF (ej. `host <ip_address> and port 443`), habilita **Capture** y reproduce el tráfico.",
            "Observa en tiempo real la columna **Status** (`Forwarded` vs `Violation / Dropped`) y el motivo exacto del descarte o descarga el `.pcap` para Wireshark.",
            "Complementa revisando **Monitor & analyze > Log viewer** en los módulos **IPS**, **Web filter** y **Application filter**.",
        ],
        "Paquetes visibles con Status = Forwarded (o causa exacta de Violation identificada para ajustar la política L7).",
        "Packet capture en el WebAdmin de SFOS v22 muestra directamente si el paquete fue Forwarded o Dropped y por qué módulo.",
    ),
    "univ_l7": _g(
        "Monitor & analyze > Diagnostics > Packet capture  |  Monitor & analyze > Diagnostics > Policy tester",
        [
            "Abre **Monitor & analyze > Diagnostics > Packet capture**, define el filtro BPF (`host <ip_address>`) y activa la captura.",
            "Analiza la dirección, interfaz de entrada/salida y si el firewall reenvía o descarta la trama; descarga el `.pcap` si requieres análisis profundo.",
            "Valida la regla efectiva usando **Monitor & analyze > Diagnostics > Policy tester**.",
        ],
        "Captura limpia mostrando entrada/salida del flujo o identificación exacta de la regla que bloquea.",
    ),

    # --- BGP ---
    "bgp_start": _g(
        "Configure > Routing > BGP  |  Configure > Routing > Information  |  Monitor & analyze > Log viewer (Routing)",
        [
            "Ve a **Configure > Routing > BGP** y verifica que **Global configuration** tenga el **Router ID** y **Local AS** correctos.",
            "En la tabla **Neighbors**, confirma la IP del vecino (`<peer-ip>`), su **Remote AS** y si la interfaz de peering está habilitada.",
            "Ve a **Configure > Routing > Information** para confirmar si existen prefijos aprendidos por BGP en la tabla de rutas.",
            "Abre **Monitor & analyze > Log viewer** y filtra por módulo **Routing** para ver notificaciones BGP (`BGP_UP` / `BGP_DOWN` / `Notification`).",
        ],
        "Proceso BGP habilitado con Local AS / Router ID correctos y vecinos listados sin errores de notificación en Log viewer.",
    ),
    "bgp_neighbor": _g(
        "Configure > Routing > BGP (Neighbors)  |  Monitor & analyze > Diagnostics > Packet capture",
        [
            "Ve a **Configure > Routing > BGP** y revisa en **Neighbors** el registro de `<peer-ip>` (Remote AS, contraseña MD5, eBGP multihop, timers Keepalive/Hold).",
            "Ve a **System > Administration > Device access** y confirma que **Dynamic routing** esté habilitado en la **Zona** donde reside el vecino BGP (requisito crítico en SFOS).",
            "Valida conectividad L3 hacia `<peer-ip>` en **Monitor & analyze > Diagnostics > Tools > Ping**.",
            "Abre **Monitor & analyze > Diagnostics > Packet capture** con filtro `host <peer-ip> and port 179` para confirmar el handshake TCP 179 y mensajes BGP OPEN.",
        ],
        "Dynamic routing habilitado en Device access, TCP 179 bidireccional en Packet capture y sesión en estado Established.",
        "Error muy común en Sophos SFOS: olvidar marcar la casilla 'Dynamic routing' en System > Administration > Device access para la zona WAN/VPN/LAN del vecino.",
    ),
    "bgp_routes": _g(
        "Configure > Routing > BGP (Networks / Neighbors)  |  Configure > Routing > Information",
        [
            "Ve a **Configure > Routing > BGP** y revisa la sección **Networks** para confirmar que los prefijos locales estén declarados exactamente como existen en la RIB.",
            "Verifica si hay **Prefix lists** o **Route maps** aplicados en entrada/salida del vecino.",
            "Consulta **Configure > Routing > Information** y **Monitor & analyze > Diagnostics > Tools > Route lookup** para comprobar si el prefijo recibido tiene un Next-Hop alcanzable.",
        ],
        "Prefijos anunciados en Networks y rutas BGP instaladas en Routing > Information.",
    ),
    "bgp_policies": _g(
        "Configure > Routing > BGP  |  Monitor & analyze > Log viewer (Routing)",
        [
            "En **Configure > Routing > BGP**, revisa la configuración de **Networks** y filtros/políticas aplicadas al vecino.",
            "Para políticas avanzadas (Route-Maps, AS-Path prepending, Communities, Local-Preference), aplica en **CLI Console > Option 3 (Route Configuration) > bgp** y valida el efecto en **Configure > Routing > Information**.",
        ],
        "Atributos BGP aplicados y mejor ruta seleccionada reflejada en Routing > Information.",
    ),

    # --- OSPF ---
    "ospf_start": _g(
        "Configure > Routing > OSPF  |  System > Administration > Device access",
        [
            "Ve a **Configure > Routing > OSPF** y confirma el **Router ID** global y que las **Areas** y **Networks** coincidan con las subredes activas.",
            "Ve a **System > Administration > Device access** y verifica que **Dynamic routing** esté marcado en la zona de la interfaz OSPF.",
            "Consulta **Configure > Routing > Information** para confirmar si las rutas OSPF (`O` / `O IA` / `O E2`) aparecen en la tabla.",
        ],
        "OSPF activo, Dynamic routing habilitado en la zona y rutas OSPF visibles en Routing > Information.",
    ),
    "ospf_neighbor": _g(
        "Configure > Routing > OSPF  |  Monitor & analyze > Diagnostics > Packet capture",
        [
            "En **Configure > Routing > OSPF**, revisa las **Areas**, **Networks** y la configuración de **Interfaces** (timers Hello/Dead, prioridad, autenticación).",
            "Verifica el **MTU** de la interfaz en **Configure > Network > Interfaces** (desajuste de MTU detiene OSPF en ExStart/Exchange).",
            "Ejecuta **Monitor & analyze > Diagnostics > Packet capture** con filtro `proto 89` para confirmar intercambio bidireccional de paquetes OSPF Hello/DBD.",
        ],
        "Paquetes proto 89 bidireccionales, MTU/Area/Timers idénticos y adyacencia en estado FULL.",
    ),
    "ospf_auth": _g(
        "Configure > Routing > OSPF (Interfaces)  |  Configure > Network > Interfaces",
        [
            "Ve a **Configure > Routing > OSPF** y edita la interfaz OSPF para validar tipo de autenticación (None / Simple / MD5), clave, **Hello interval** y **Dead interval**.",
            "Ve a **Configure > Network > Interfaces**, selecciona la interfaz y verifica que el **MTU** coincida exactamente con el router vecino.",
        ],
        "Autenticación, timers Hello/Dead y MTU homologados; desaparecen los errores en Log viewer > Routing.",
    ),
    "ospf_database": _g(
        "Configure > Routing > OSPF  |  Configure > Routing > Information",
        [
            "Ve a **Configure > Routing > OSPF** y verifica que todas las redes a anunciar estén listadas en **Networks** y en el **Area ID** correcto.",
            "Comprueba en **Configure > Routing > Information** si los prefijos OSPF están instalados en la RIB o desplazados por una ruta estática/SD-WAN de mayor precedencia.",
        ],
        "Rutas OSPF presentes en Routing > Information y seleccionadas en Route lookup.",
    ),

    # --- NAT & NAT Config ---
    "nat_tshoot_start": _g(
        "Protect > Rules and policies > NAT rules  |  Monitor & analyze > Current activities > Live connections",
        [
            "Ve a **Protect > Rules and policies > NAT rules** y revisa el orden de evaluación (de arriba hacia abajo) y los contadores de tráfico (**Usage / Hits**) de cada regla.",
            "Verifica que la regla NAT tenga la **Original source**, **Original destination**, **Translated source (SNAT/MASQ)** o **Translated destination (DNAT)** correctos.",
            "Ve a **Monitor & analyze > Current activities > Live connections**, filtra por `<ip-privada>` y confirma el **NAT Rule ID** aplicado a la sesión.",
            "Revisa **Monitor & analyze > Log viewer** (módulo **Firewall / NAT**) para ver la IP traducida real.",
        ],
        "Hits incrementando en la regla NAT correcta y traducción confirmada en Live connections.",
        "Recuerda que en SFOS v18–v22 las reglas NAT están desacopladas de las Firewall rules: se requiere tanto la regla Firewall (permitir tráfico) como la regla NAT.",
    ),
    "nat_tshoot_exhaustion": _g(
        "Protect > Rules and policies > NAT rules  |  Monitor & analyze > Diagnostics > System graphs",
        [
            "En **Monitor & analyze > Current activities > Live connections**, ordena o filtra por IP origen para detectar hosts consumiendo exceso de conexiones simultáneas.",
            "Ve a **Protect > Rules and policies > NAT rules** y verifica si el pool SNAT usa una sola IP (`MASQ`) o un rango de IPs públicas (**Translated source**).",
            "Revisa **Monitor & analyze > Diagnostics > System graphs > Connections** para evaluar picos de sesiones y consumo de memoria/CPU.",
        ],
        "Identificación de top-talkers y verificación de capacidad de pool SNAT/sesiones.",
    ),
    "nat_tshoot_debug": _g(
        "Monitor & analyze > Diagnostics > Packet capture  |  Monitor & analyze > Diagnostics > Policy tester",
        [
            "Abre **Monitor & analyze > Diagnostics > Packet capture**, configura el filtro `host <ip-privada>` y activa **Capture**.",
            "Verifica si el paquete entra por la interfaz LAN y sale traducido por la interfaz WAN (o si aparece **Violation / Dropped**).",
            "Usa **Monitor & analyze > Diagnostics > Policy tester** para validar qué Firewall Rule y NAT Rule coinciden con el flujo.",
        ],
        "Traza de paquete confirmando traducción SNAT/DNAT en interfaz de salida sin drops.",
    ),
    "nat_config_start": _g(
        "Protect > Rules and policies > NAT rules > Add NAT rule",
        [
            "Ve a **Protect > Rules and policies > NAT rules** y haz clic en **Add NAT rule > New NAT rule**.",
            "Asigna un nombre claro (ej. `SNAT_LAN_TO_WAN`) y posición superior.",
            "Configura **Original source** (red LAN), **Original destination** (`Any`), **Original service** (`Any`).",
            "En **Translated source (SNAT)** selecciona **`MASQ`** (o un objeto IP/rango público) y en **Outbound interface** selecciona tu interfaz WAN; guarda con **Save**.",
            "Confirma que exista una regla en **Protect > Rules and policies > Firewall rules** permitiendo el tráfico LAN → WAN.",
        ],
        "Regla SNAT habilitada (verde), tráfico saliendo con la IP pública deseada y contador de hits incrementando.",
    ),
    "nat_config_destination": _g(
        "Protect > Rules and policies > NAT rules > Add NAT rule (Server access assistant / DNAT)",
        [
            "Ve a **Protect > Rules and policies > NAT rules** y haz clic en **Add NAT rule > Server access assistant (DNAT)** (o **New NAT rule**).",
            "Define **Original source** (`Any` o IPs permitidas), **Original destination** (IP pública WAN) y **Original service** (puerto externo).",
            "Define **Translated destination (DNAT)** (IP privada del servidor interno) y **Translated service** (puerto interno); guarda con **Save**.",
            "Si creaste la regla manualmente, agrega la regla correspondiente en **Protect > Rules and policies > Firewall rules** (WAN → LAN/DMZ hacia la IP pública original).",
        ],
        "Regla DNAT y regla Firewall creadas; acceso externo exitoso y hits visibles en ambas reglas.",
    ),
    "nat_config_static": _g(
        "Protect > Rules and policies > NAT rules > Add NAT rule (1:1 NAT)",
        [
            "Asegúrate de tener la IP pública adicional configurada como **Alias** en **Configure > Network > Interfaces** (en el puerto WAN).",
            "Ve a **Protect > Rules and policies > NAT rules > Add NAT rule** y crea una regla con **Original destination** = Alias público y **Translated destination** = IP privada del servidor.",
            "Marca la opción **Create reflexive rule** para que el tráfico saliente del servidor también salga traducido 1:1 con esa misma IP pública.",
            "Crea la regla de permiso correspondiente en **Protect > Rules and policies > Firewall rules**.",
        ],
        "Tráfico entrante y saliente del servidor traducido simétricamente 1:1 con la IP pública dedicada.",
    ),

    # --- SD-WAN ---
    "sdwan_ts_start": _g(
        "Configure > Routing > Gateways  |  Configure > Routing > SD-WAN routes",
        [
            "Ve a **Configure > Routing > Gateways** y verifica el estado de cada enlace WAN (Active / Backup / Down) y sus resultados de **Health check** (Ping/TCP).",
            "Ve a **Configure > Routing > SD-WAN routes** y revisa el orden de las reglas, los **SD-WAN profiles** asignados y si el tráfico coincide con la regla esperada.",
            "Verifica **Monitor & analyze > Diagnostics > Tools > Route lookup** para confirmar qué gateway está seleccionando el firewall.",
        ],
        "Gateways WAN en estado Active (verde), SLA dentro de umbrales y SD-WAN route seleccionando el enlace esperado.",
    ),
    "sdwan_config_start": _g(
        "Configure > Routing > Gateways  |  Configure > Routing > SD-WAN profiles  |  SD-WAN routes",
        [
            "Ve a **Configure > Routing > Gateways**, selecciona tus enlaces WAN y configura **Failover rules** (Ping/TCP a IPs confiables) con intervalo y reintentos.",
            "Ve a **Configure > Routing > SD-WAN profiles > Add**, agrupa los gateways primarios/backup y elige la estrategia (**First available**, **Best quality** o **Load balancing**).",
            "Ve a **Configure > Routing > SD-WAN routes > Add**, selecciona interfaz/red origen, destino, aplicación o servicio y asigna el **SD-WAN profile** creado.",
        ],
        "SD-WAN profile activo y tráfico enrutado según el enlace primario o mejor calidad SLA.",
    ),
    "sdwan_config_sla": _g(
        "Configure > Routing > SD-WAN profiles (SLA Settings)",
        [
            "Ve a **Configure > Routing > SD-WAN profiles** y edita el perfil.",
            "Selecciona **Link selection: Best quality** y define umbrales de **Latency (ms)**, **Jitter (ms)** y **Packet loss (%)**.",
            "Guarda con **Save** y monitorea las métricas en **Monitor & analyze > Control center** y **Configure > Routing > Gateways**.",
        ],
        "Conmutación automática de enlace cuando se superan los umbrales de latencia, jitter o pérdida de paquetes.",
    ),
    "sdwan_config_policy": _g(
        "Configure > Routing > SD-WAN routes  |  Protect > Rules and policies > Firewall rules",
        [
            "En **Configure > Routing > SD-WAN routes**, ordena las rutas específicas (por aplicación, usuario o destino crítico) por encima de la ruta general.",
            "En **Protect > Rules and policies > Firewall rules**, verifica que la política permita la zona WAN destino y tenga **NAT** configurado para todos los enlaces del perfil SD-WAN.",
        ],
        "Tráfico de aplicaciones críticas dirigido por el enlace designado y sin pérdidas durante failover.",
    ),

    # --- DHCP ---
    "dhcp_start": _g(
        "Configure > Network > DHCP  |  Monitor & analyze > Log viewer (DHCP)",
        [
            "Ve a **Configure > Network > DHCP** y confirma que el servidor DHCP para la interfaz/VLAN esté **Enabled**.",
            "Haz clic en **Leases** (arriba a la derecha) para ver las direcciones IP asignadas, MACs y tiempo de expiración.",
            "Abre **Monitor & analyze > Log viewer** y filtra por módulo **DHCP** para observar mensajes `DISCOVER / OFFER / REQUEST / ACK`.",
        ],
        "Servidor DHCP activo, leases emitidos y secuencia DORA completa en Log viewer.",
    ),
    "dhcp_noffer": _g(
        "Configure > Network > DHCP  |  System > Administration > Device access  |  Diagnostics > Packet capture",
        [
            "En **Configure > Network > DHCP**, confirma que la interfaz correcta esté asociada al servidor DHCP y el rango de IPs sea válido.",
            "En **System > Administration > Device access**, confirma que el servicio **DHCP** no esté bloqueado en la zona LAN/VLAN.",
            "Ejecuta **Monitor & analyze > Diagnostics > Packet capture** con filtro `port 67 or port 68` para verificar si el DHCP DISCOVER llega al firewall.",
        ],
        "Paquetes UDP 67/68 recibidos y respuesta DHCP OFFER enviada hacia el cliente.",
    ),
    "dhcp_relay": _g(
        "Configure > Network > DHCP > Relay",
        [
            "Ve a **Configure > Network > DHCP** y desplázate hasta la sección **Relay**.",
            "Haz clic en **Add**, selecciona la interfaz/VLAN donde están los clientes e ingresa la IP del **DHCP Server** central.",
            "Asegúrate de que exista ruta y regla Firewall permitiendo UDP 67/68 hacia el servidor DHCP.",
        ],
        "Relay DHCP configurado en la interfaz cliente y solicitudes reenviadas correctamente al servidor central.",
    ),
    "dhcp_pool": _g(
        "Configure > Network > DHCP > Leases",
        [
            "Ve a **Configure > Network > DHCP** y haz clic en **Leases** para revisar cuántas IPs del rango están ocupadas.",
            "Edita el servidor DHCP para ampliar el **Dynamic IP lease range**, reducir el **Default lease time** o eliminar leases obsoletos.",
        ],
        "Rango DHCP con direcciones libres disponibles y nuevos clientes obteniendo IP inmediatamente.",
    ),

    # --- AAA ---
    "aaa_ts_start": _g(
        "Configure > Authentication > Servers  |  Configure > Authentication > Services",
        [
            "Ve a **Configure > Authentication > Servers** y selecciona tu servidor **RADIUS**, **TACACS+** o **Active Directory**.",
            "Haz clic en **Test connection** con un usuario de prueba para validar conectividad, puerto (1812/49/389/636) y Shared Secret.",
            "Ve a **Configure > Authentication > Services** para confirmar que el servidor esté seleccionado en el orden de autenticación del servicio (Firewall, VPN, WebAdmin).",
        ],
        "Test connection exitoso (`Connection to server succeeded`) y servidor listado en Authentication > Services.",
    ),
    "aaa_ts_auth": _g(
        "Monitor & analyze > Log viewer (Authentication)  |  Configure > Authentication > Servers",
        [
            "Abre **Monitor & analyze > Log viewer**, selecciona el módulo **Authentication** y revisa el motivo exacto del rechazo (`Invalid credentials`, `Timeout`, `Shared secret mismatch`).",
            "En **Configure > Authentication > Services**, verifica que exista **Local** como método de respaldo (fallback) para evitar pérdida de acceso administrativo.",
        ],
        "Causa de rechazo identificada en Log viewer y fallback local operativo.",
    ),
    "aaa_ts_acct": _g(
        "Configure > Authentication > Servers  |  Monitor & analyze > Current activities > Live users",
        [
            "En **Configure > Authentication > Servers**, valida el puerto de **Accounting** (RADIUS UDP 1813) y el mapeo de grupos.",
            "Verifica sesiones autenticadas activas en **Monitor & analyze > Current activities > Live users**.",
        ],
        "Usuarios visibles en Live users con el grupo correcto y registros de accounting enviados.",
    ),

    # --- Seguridad Config ---
    "seguridad_config_start": _g(
        "Configure > VPN > IPsec connections > Add",
        [
            "Ve a **Configure > VPN > IPsec connections** y haz clic en **Add**.",
            "Define nombre, **Connection type** (`Site-to-site`), **Gateway type** (`Initiate` o `Respond`) y la **Policy** (IKEv2 / AES-256 / SHA2-256 / DH14+).",
            "Configura **Authentication type** (Preshared key o Certificado), **Local/Remote gateway** y **Local/Remote subnets**; guarda con **Save**.",
            "Activa el túnel (icono de conexión) y crea las reglas VPN ↔ LAN en **Protect > Rules and policies > Firewall rules**.",
        ],
        "Túnel IPsec en estado activo (icono verde) en Configure > VPN > IPsec connections y Monitor & analyze > Current activities.",
    ),
    "seguridad_config_acls": _g(
        "Protect > Rules and policies > Firewall rules > Add firewall rule",
        [
            "Ve a **Protect > Rules and policies > Firewall rules** y haz clic en **Add firewall rule > New firewall rule**.",
            "Define **Action** (`Accept` o `Drop`), marca **Log firewall traffic**, selecciona **Source zones/networks**, **Destination zones/networks** y **Services**.",
            "Asocia perfiles de seguridad (IPS, Web, Application control) si aplica y guarda con **Save**.",
            "Verifica la posición en la lista (evaluación Top-Down) y prueba con **Monitor & analyze > Diagnostics > Policy tester**.",
        ],
        "Regla activa, posicionada correctamente y tráfico validado en Log viewer.",
    ),
    "seguridad_config_commit": _g(
        "System > Backup & firmware > Backup & restore  |  Monitor & analyze > Log viewer (Admin)",
        [
            "En SFOS v22 cada clic en **Save** aplica el cambio inmediatamente (no requiere `write memory`).",
            "Ve a **System > Backup & firmware > Backup & restore** y genera un respaldo inmediato (**Backup now**) tras cambios críticos.",
            "Audita el registro completo de cambios (antes y después) en **Monitor & analyze > Log viewer > Admin**.",
        ],
        "Respaldo generado correctamente y cambios auditados en Admin Log.",
    ),

    # --- Static Routing ---
    "static_start": _g(
        "Configure > Routing > Static routing  |  Configure > Routing > Information",
        [
            "Ve a **Configure > Routing > Static routing** y revisa las rutas IPv4/IPv6 configuradas (Destination IP/Netmask, Gateway, Interface, Distance).",
            "Consulta **Configure > Routing > Information** y **Monitor & analyze > Diagnostics > Tools > Route lookup** para confirmar si la ruta está activa en la FIB.",
        ],
        "Ruta estática presente y seleccionada por Route lookup.",
    ),
    "static_floating": _g(
        "Configure > Routing > Static routing (Distance / Metric)",
        [
            "En **Configure > Routing > Static routing**, edita la ruta primaria (Distance menor, ej. `10`) y la ruta flotante de respaldo (Distance mayor, ej. `200`).",
            "Verifica la precedencia global en CLI (`system route_precedence show`) si compite contra SD-WAN o VPN.",
        ],
        "Ruta primaria instalada por defecto y ruta flotante asumiendo automáticamente al caer la interfaz primaria.",
    ),
    "static_config_start": _g(
        "Configure > Routing > Static routing > Add",
        [
            "Ve a **Configure > Routing > Static routing** y haz clic en **Add** (en IPv4 unicast route o IPv6 unicast route).",
            "Ingresa **Destination IP / Netmask**, **Gateway** (next-hop), **Interface** de salida y **Distance** (ej. `10`).",
            "Haz clic en **Save** y valida con **Monitor & analyze > Diagnostics > Tools > Route lookup**.",
        ],
        "Ruta estática creada y activa en Configure > Routing > Information.",
    ),

    # --- NOC Operaciones ---
    "noc_start": _g(
        "Monitor & analyze > Control center  |  System > Health check",
        [
            "Abre **Monitor & analyze > Control center** para obtener una vista 360° de CPU, memoria, interfaces, túneles VPN, amenazas y usuarios activos.",
            "Revisa **System > Health check** (SFOS v22) para detectar alertas de configuración, interfaces caídas o servicios degradados.",
            "Verifica estado de puertos en **Configure > Network > Interfaces** y gateways en **Configure > Routing > Gateways**.",
        ],
        "Control center y Health check sin alertas críticas, interfaces y gateways WAN en verde.",
    ),
    "noc_transceiver_optics": _g(
        "Configure > Network > Interfaces  |  Monitor & analyze > Diagnostics > System graphs",
        [
            "Ve a **Configure > Network > Interfaces** para confirmar velocidad negociada y estado Connected del puerto SFP/SFP+.",
            "En **Monitor & analyze > Diagnostics > System graphs > Interface**, revisa errores de transmisión/recepción.",
            "Para niveles exactos de potencia óptica Rx/Tx (dBm), ejecuta `ethtool -m PortX` desde Advanced Shell (CLI).",
        ],
        "Enlace SFP estable sin flaps ni errores de interfaz y potencia óptica dentro de rango.",
    ),
    "noc_ce_provisioning": _g(
        "Configure > Network > Interfaces  |  Protect > Rules and policies  |  Monitor & analyze > Diagnostics > Tools",
        [
            "Valida la interfaz WAN/LAN del cliente en **Configure > Network > Interfaces** y su gateway en **Configure > Routing > Gateways**.",
            "Verifica reglas de acceso y NAT en **Protect > Rules and policies > Firewall rules / NAT rules**.",
            "Ejecuta **Ping**, **Traceroute** y **Route lookup** desde **Monitor & analyze > Diagnostics > Tools** para certificar la demarcación L3.",
        ],
        "Conectividad extremo a extremo certificada desde Tools y tráfico contabilizado en Live connections.",
    ),

    # --- VRRP / HA ---
    "vrrp_hsrp_config_start": _g(
        "System > System services > High availability",
        [
            "En Sophos Firewall v22 la redundancia de gateway se configura mediante **High Availability (HA)** (Active-Passive o Active-Active).",
            "Ve a **System > System services > High availability**, haz clic en **Configure HA** y selecciona el modo (**Active-Passive** recomendado).",
            "Asigna el **Dedicated HA link port**, IP de enlace HA, frase secreta y puertos monitoreados (**Monitored ports**).",
            "Aplica en ambos nodos y verifica el estado **Primary / Auxiliary (In sync)** en el panel superior.",
        ],
        "Clúster HA sincronizado (Primary + Auxiliary en verde) con failover transparente de sesiones.",
    ),
}


# ==============================================================================
# 2. GUÍAS POR TECNOLOGÍA (FALLBACK ESPECÍFICO DE SFOS v22 PARA TODOS LOS PASOS)
# ==============================================================================
TECH_DEFAULT_SOPHOS_V22: Dict[str, Dict[str, Any]] = {
    "bgp": _g(
        "Configure > Routing > BGP  |  Configure > Routing > Information  |  Monitor & analyze > Log viewer (Routing)",
        [
            "Ve a **Configure > Routing > BGP** y valida Router ID, Local AS, Neighbors y Networks.",
            "Confirma en **System > Administration > Device access** que **Dynamic routing** esté habilitado en la zona del peering.",
            "Verifica prefijos instalados en **Configure > Routing > Information** y eventos en **Monitor & analyze > Log viewer > Routing**.",
        ],
        "Sesión BGP estable y prefijos presentes en Routing > Information.",
    ),
    "bgp_config": _g(
        "Configure > Routing > BGP  |  System > Administration > Device access",
        [
            "Ve a **System > Administration > Device access** y habilita **Dynamic routing** en la zona de la interfaz de peering.",
            "Ve a **Configure > Routing > BGP**, configura **Router ID** y **Local AS** en Global configuration y haz clic en **Apply**.",
            "En **Neighbors > Add**, registra la IP del vecino y su **Remote AS**; en **Networks > Add**, agrega los prefijos a anunciar.",
            "Valida las rutas aprendidas en **Configure > Routing > Information**.",
        ],
        "Peering BGP configurado, guardado y prefijos intercambiados correctamente.",
    ),
    "ospf": _g(
        "Configure > Routing > OSPF  |  Configure > Routing > Information  |  Monitor & analyze > Diagnostics > Packet capture",
        [
            "Ve a **Configure > Routing > OSPF** y revisa Router ID, Areas, Networks y parámetros de interfaz (timers/autenticación).",
            "Confirma **Dynamic routing** habilitado en **System > Administration > Device access** y MTU coincidente en **Configure > Network > Interfaces**.",
            "Verifica rutas en **Configure > Routing > Information** y tráfico `proto 89` en **Diagnostics > Packet capture**.",
        ],
        "Adyacencia OSPF FULL y rutas OSPF visibles en Routing > Information.",
    ),
    "ospf_config": _g(
        "Configure > Routing > OSPF  |  System > Administration > Device access",
        [
            "Habilita **Dynamic routing** en **System > Administration > Device access** para la zona correspondiente.",
            "Ve a **Configure > Routing > OSPF**, define el **Router ID**, crea el **Area** (ej. `0.0.0.0`) y agrega tus **Networks**.",
            "Ajusta autenticación o timers en la sección **Interfaces** si aplica y valida rutas en **Configure > Routing > Information**.",
        ],
        "Proceso OSPF activo y rutas aprendidas en Routing > Information.",
    ),
    "nat": _g(
        "Protect > Rules and policies > NAT rules  |  Monitor & analyze > Current activities > Live connections",
        [
            "Revisa reglas y contadores de hits en **Protect > Rules and policies > NAT rules**.",
            "Inspecciona sesiones traducidas en **Monitor & analyze > Current activities > Live connections** y eventos en **Log viewer (Firewall/NAT)**.",
            "Usa **Monitor & analyze > Diagnostics > Packet capture** o **Policy tester** para confirmar traducción de entrada/salida.",
        ],
        "Traducción NAT aplicada según la regla esperada sin descartes.",
    ),
    "nat_config": _g(
        "Protect > Rules and policies > NAT rules > Add NAT rule",
        [
            "Ve a **Protect > Rules and policies > NAT rules** y haz clic en **Add NAT rule**.",
            "Configura origen/destino/servicio original y su traducción SNAT/DNAT, verificando la interfaz saliente/entrante.",
            "Crea o valida la regla de permiso asociada en **Protect > Rules and policies > Firewall rules**.",
        ],
        "Regla NAT y Firewall activas con hits incrementando.",
    ),
    "sdwan": _g(
        "Configure > Routing > SD-WAN routes  |  Configure > Routing > Gateways  |  Monitor & analyze > Control center",
        [
            "Revisa estado y SLA de enlaces en **Configure > Routing > Gateways**.",
            "Valida el orden y perfiles asignados en **Configure > Routing > SD-WAN routes** y **SD-WAN profiles**.",
            "Confirma el gateway seleccionado con **Monitor & analyze > Diagnostics > Tools > Route lookup**.",
        ],
        "Enlaces WAN saludables y tráfico cursando por el enlace definido en la política SD-WAN.",
    ),
    "sdwan_config": _g(
        "Configure > Routing > Gateways  |  SD-WAN profiles  |  SD-WAN routes",
        [
            "Configura health-checks de failover en **Configure > Routing > Gateways**.",
            "Crea un perfil en **Configure > Routing > SD-WAN profiles** (First available / Best quality / Load balancing).",
            "Asocia el perfil a tus redes o aplicaciones en **Configure > Routing > SD-WAN routes > Add**.",
        ],
        "Política SD-WAN activa y validada con conmutación por SLA o caída de enlace.",
    ),
    "dhcp": _g(
        "Configure > Network > DHCP  |  Monitor & analyze > Log viewer (DHCP)",
        [
            "Revisa el estado del servidor o relay en **Configure > Network > DHCP** y consulta **Leases** activos.",
            "Valida eventos DORA en **Monitor & analyze > Log viewer > DHCP** o captura `port 67 or port 68` en **Diagnostics > Packet capture**.",
        ],
        "Clientes recibiendo dirección IP, máscara, gateway y DNS correctamente.",
    ),
    "dhcp_config": _g(
        "Configure > Network > DHCP > Add",
        [
            "Ve a **Configure > Network > DHCP** y haz clic en **Add**.",
            "Selecciona la interfaz/VLAN, define **Dynamic IP lease range**, **Subnet mask**, **Gateway** y **DNS servers**.",
            "Haz clic en **Save** y confirma concesiones en **Leases**.",
        ],
        "Servidor DHCP habilitado y entregando leases en la subred configurada.",
    ),
    "aaa": _g(
        "Configure > Authentication > Servers / Services  |  Monitor & analyze > Log viewer (Authentication)",
        [
            "Valida conectividad con **Test connection** en **Configure > Authentication > Servers**.",
            "Confirma el orden de servidores en **Configure > Authentication > Services** y revisa rechazos en **Log viewer > Authentication**.",
        ],
        "Autenticación externa exitosa y usuarios visibles en Live users.",
    ),
    "aaa_config": _g(
        "Configure > Authentication > Servers > Add  |  Configure > Authentication > Services",
        [
            "Ve a **Configure > Authentication > Servers > Add** y registra tu servidor RADIUS, TACACS+ o AD/LDAP.",
            "Ejecuta **Test connection** para validar credenciales y puerto.",
            "Activa el servidor en **Configure > Authentication > Services** para los módulos deseados (Firewall, VPN, Admin).",
        ],
        "Servidor AAA integrado y verificado con Test connection.",
    ),
    "static": _g(
        "Configure > Routing > Static routing  |  Configure > Routing > Information",
        [
            "Revisa las rutas estáticas y sus distancias en **Configure > Routing > Static routing**.",
            "Confirma la ruta efectiva en **Configure > Routing > Information** y **Monitor & analyze > Diagnostics > Tools > Route lookup**.",
        ],
        "Ruta estática activa y next-hop alcanzable.",
    ),
    "static_config": _g(
        "Configure > Routing > Static routing > Add",
        [
            "Ve a **Configure > Routing > Static routing** y haz clic en **Add**.",
            "Ingresa red destino, máscara, gateway, interfaz y distancia administrativa; haz clic en **Save**.",
            "Comprueba en **Monitor & analyze > Diagnostics > Tools > Route lookup**.",
        ],
        "Ruta instalada correctamente en Routing > Information.",
    ),
    "pbr": _g(
        "Configure > Routing > SD-WAN routes  |  Monitor & analyze > Diagnostics > Tools > Route lookup",
        [
            "En Sophos Firewall v22, el Policy-Based Routing (PBR) se gestiona desde **Configure > Routing > SD-WAN routes**.",
            "Verifica el orden de reglas (origen, destino, servicio, aplicación) y el gateway/perfil asignado.",
            "Comprueba la decisión de enrutamiento en **Monitor & analyze > Diagnostics > Tools > Route lookup**.",
        ],
        "Tráfico redirigido al gateway definido por la regla SD-WAN/PBR.",
    ),
    "pbr_config": _g(
        "Configure > Routing > SD-WAN routes > Add",
        [
            "Ve a **Configure > Routing > SD-WAN routes** y haz clic en **Add** (en SFOS v22 reemplaza PBR clásico).",
            "Define criterios de coincidencia (Incoming interface, Source/Destination network, Service o Application) y asigna el Gateway o SD-WAN profile.",
            "Guarda con **Save** y valida con **Route lookup**.",
        ],
        "Regla SD-WAN/PBR activa y enrutando el flujo por el salto configurado.",
    ),
    "ipv6": _g(
        "Configure > Network > Interfaces (IPv6)  |  Configure > Network > Neighbors (ARP-NDP)  |  Configure > Routing > Static routing (IPv6)",
        [
            "Verifica la configuración IPv6 en **Configure > Network > Interfaces** (dirección global/prefix y Router Advertisement si aplica).",
            "Revisa la caché NDP en **Configure > Network > Neighbors (ARP-NDP)** y rutas IPv6 en **Configure > Routing > Information**.",
            "Ejecuta **Ping** / **Traceroute** IPv6 desde **Monitor & analyze > Diagnostics > Tools**.",
        ],
        "Interfaz con direccionamiento IPv6 válido, vecinos NDP alcanzables y ruta IPv6 instalada.",
    ),
    "ipv6_config": _g(
        "Configure > Network > Interfaces  |  Configure > Routing > Static routing (IPv6)",
        [
            "Edita la interfaz en **Configure > Network > Interfaces**, habilita **IPv6 configuration** y asigna dirección/prefijo o DHCPv6/SLAAC.",
            "Agrega rutas IPv6 en **Configure > Routing > Static routing (IPv6 unicast route)** o en **BGP/OSPFv3**.",
            "Crea las reglas IPv6 en **Protect > Rules and policies > Firewall rules** (cambiando el filtro a IPv6).",
        ],
        "Direccionamiento, enrutamiento y reglas Firewall IPv6 activos.",
    ),
    "dmvpn": _g(
        "Configure > VPN > IPsec connections  |  Monitor & analyze > Current activities > IPsec connections",
        [
            "En SFOS v22, el diagnóstico de túneles VPN Hub-Spoke / Route-Based (XFRM) se realiza en **Configure > VPN > IPsec connections**.",
            "Revisa estado de Fase 1 (IKE) y Fase 2 (IPsec) en **Monitor & analyze > Current activities > IPsec connections**.",
            "Consulta eventos IKE/ESP en **Monitor & analyze > Log viewer > VPN** y valida la interfaz virtual `xfrm` en **Configure > Network > Interfaces**.",
        ],
        "Túnel IPsec/XFRM en estado activo (verde) y tráfico cifrado fluyendo sin drops.",
    ),
    "dmvpn_config": _g(
        "Configure > VPN > IPsec connections > Add (Route-based VPN / XFRM)",
        [
            "Ve a **Configure > VPN > IPsec connections > Add** y selecciona **Connection type: Tunnel interface** (crea interfaz `xfrm` para enrutamiento dinámico).",
            "Configura la interfaz `xfrm` con su IP de tránsito en **Configure > Network > Interfaces**.",
            "Enruta los prefijos por el túnel usando **Configure > Routing > Static routing / BGP / OSPF** y permite el tráfico en **Firewall rules**.",
        ],
        "Interfaz túnel XFRM activa y enrutamiento operativo sobre IPsec.",
    ),
    "ripv2": _g(
        "Configure > Routing > RIP  |  Configure > Routing > Information",
        [
            "Ve a **Configure > Routing > RIP** y verifica las redes anunciadas, versión (RIPv2) y autenticación.",
            "Confirma **Dynamic routing** en **System > Administration > Device access** y revisa rutas en **Configure > Routing > Information**.",
        ],
        "Rutas RIPv2 presentes en Routing > Information.",
    ),
    "ripv2_config": _g(
        "Configure > Routing > RIP  |  System > Administration > Device access",
        [
            "Habilita **Dynamic routing** en **System > Administration > Device access** para la zona correspondiente.",
            "Ve a **Configure > Routing > RIP**, selecciona RIPv2, agrega las redes en **Networks** y haz clic en **Apply**.",
        ],
        "RIPv2 habilitado e intercambiando prefijos con los vecinos.",
    ),
    "seguridad_config": _g(
        "Protect > Rules and policies > Firewall rules  |  Configure > VPN  |  System > Administration",
        [
            "Configura políticas en **Protect > Rules and policies > Firewall rules** activando **Log firewall traffic**.",
            "Para VPNs utiliza **Configure > VPN > IPsec connections / SSL VPN** y para endurecimiento administrativo revisa **System > Administration > Device access**.",
            "Valida reglas con **Monitor & analyze > Diagnostics > Policy tester** y audita cambios en **Log viewer > Admin**.",
        ],
        "Políticas de seguridad activas, probadas con Policy tester y respaldadas.",
    ),
    "noc_operaciones": _g(
        "Monitor & analyze > Control center  |  System > Health check  |  Monitor & analyze > Diagnostics > Tools",
        [
            "Revisa salud general del firewall en **Monitor & analyze > Control center** y **System > Health check**.",
            "Comprueba estado de puertos en **Configure > Network > Interfaces** y gateways en **Configure > Routing > Gateways**.",
            "Ejecuta pruebas de alcance en **Monitor & analyze > Diagnostics > Tools** (Ping, Traceroute, Route lookup, Packet capture).",
        ],
        "Operación estable sin alertas críticas y trazabilidad completa en Control center.",
    ),
    "noc_operaciones_config": _g(
        "Configure > Network > Interfaces  |  System > Administration  |  System > Backup & firmware",
        [
            "Configura interfaces, VLANs y zonas en **Configure > Network > Interfaces**.",
            "Ajusta NTP, SNMP, Syslog y acceso administrativo en **System > Administration** y **Configure > System services > Log settings**.",
            "Configura políticas base en **Protect > Rules and policies** y genera respaldo inicial en **System > Backup & firmware**.",
        ],
        "Equipo aprovisionado con monitoreo, NTP/SNMP/Syslog y respaldo activo.",
    ),
    "vrrp_hsrp_config": _g(
        "System > System services > High availability",
        [
            "En SFOS v22 configura alta disponibilidad de gateway desde **System > System services > High availability**.",
            "Selecciona **Active-Passive**, define el puerto HA dedicado, puertos monitoreados y verifica sincronización en el encabezado del WebAdmin.",
        ],
        "Clúster HA en estado In Sync con failover probado.",
    ),
    "bfd": _g(
        "Configure > Routing > BGP / OSPF / Gateways  |  Monitor & analyze > Log viewer (Routing)",
        [
            "En SFOS v22 valida detección rápida de fallas en **Configure > Routing > Gateways** (intervalos de health-check) y en **BGP/OSPF** (timers Keepalive/Hold y Hello/Dead).",
            "Revisa eventos de caída/recuperación en **Monitor & analyze > Log viewer > Routing / System**.",
        ],
        "Detección rápida de fallas de enlace y failover validados en Log viewer.",
    ),
    "bfd_config": _g(
        "Configure > Routing > Gateways  |  Configure > Routing > BGP / OSPF",
        [
            "Ajusta intervalos agresivos de monitoreo en **Configure > Routing > Gateways > Failover rules** (ej. cada 5 s, 3 reintentos).",
            "En protocolos dinámicos, ajusta timers en **Configure > Routing > BGP / OSPF** o habilita BFD desde CLI (`vtysh`) si tu topología lo requiere.",
        ],
        "Failover rápido configurado y probado.",
    ),
    "mpls": _g(
        "Configure > Routing > Information  |  Configure > Network > Interfaces  |  Monitor & analyze > Diagnostics > Tools",
        [
            "Sophos Firewall actúa como CE/Edge frente a la red MPLS del operador: valida el enlace hacia el PE en **Configure > Network > Interfaces** y **Configure > Routing > Gateways**.",
            "Comprueba los prefijos aprendidos del MPLS en **Configure > Routing > Information** (BGP/OSPF/Static) y valida el MTU con **Diagnostics > Tools > Ping**.",
        ],
        "Conectividad CE↔PE activa, prefijos MPLS en la RIB y tráfico pasando sin fragmentación.",
    ),
    "mpls_config": _g(
        "Configure > Network > Interfaces  |  Configure > Routing > BGP / OSPF / Static routing",
        [
            "Configura la interfaz WAN/MPLS y su MTU en **Configure > Network > Interfaces**.",
            "Configura el peering hacia el PE del operador en **Configure > Routing > BGP** (u OSPF/Static) y permite el tráfico en **Protect > Rules and policies > Firewall rules**.",
        ],
        "Enlace CE↔PE aprovisionado y rutas intercambiadas con el core MPLS.",
    ),
    "l3vpn": _g(
        "Configure > Routing > BGP / Information  |  Monitor & analyze > Diagnostics > Tools",
        [
            "Como equipo CE/Edge de una L3VPN, verifica el peering BGP/OSPF hacia el PE en **Configure > Routing > BGP / OSPF**.",
            "Valida las rutas de sedes remotas en **Configure > Routing > Information** y prueba conectividad con **Diagnostics > Tools > Ping / Traceroute**.",
        ],
        "Rutas de todas las sedes L3VPN visibles en Routing > Information y tráfico bidireccional operativo.",
    ),
    "l3vpn_config": _g(
        "Configure > Routing > BGP  |  Protect > Rules and policies > Firewall rules",
        [
            "Configura la interfaz hacia el PE en **Configure > Network > Interfaces**.",
            "Configura el peering eBGP o ruta estática hacia la VRF del PE en **Configure > Routing > BGP / Static routing** y crea reglas Firewall LAN ↔ VPN/MPLS.",
        ],
        "Sede integrada a la L3VPN con intercambio de rutas verificado.",
    ),
    "isis": _g(
        "Configure > Routing > Information  |  Monitor & analyze > Diagnostics > Tools",
        [
            "SFOS v22 utiliza BGP/OSPF/RIP/Static en el WebAdmin (IS-IS no es nativo en GUI); valida conectividad hacia el dominio IS-IS en **Configure > Routing > Information** y **Diagnostics > Tools**.",
        ],
        "Alcanzabilidad confirmada hacia el borde del dominio IS-IS.",
    ),
    "isis_config": _g(
        "Configure > Routing > BGP / OSPF / Static routing",
        [
            "SFOS v22 no implementa IS-IS nativo en WebAdmin; en frontera con routers IS-IS utiliza **Configure > Routing > BGP** o **OSPF** para el intercambio de rutas.",
        ],
        "Enrutamiento en frontera configurado mediante BGP u OSPF.",
    ),
    "eigrp": _g(
        "Configure > Routing > OSPF / BGP / Information  |  Monitor & analyze > Diagnostics > Tools",
        [
            "EIGRP es protocolo Cisco (no nativo en SFOS v22); valida el intercambio de rutas en frontera desde **Configure > Routing > OSPF / BGP / Information**.",
        ],
        "Rutas redistribuidas visibles en Routing > Information.",
    ),
    "eigrp_config": _g(
        "Configure > Routing > OSPF / BGP",
        [
            "En SFOS v22 usa **Configure > Routing > OSPF** o **BGP** para interoperar con routers Cisco que ejecutan EIGRP.",
        ],
        "Interoperabilidad de enrutamiento configurada vía OSPF o BGP.",
    ),
}


def apply_sophos_v22_gui_guides(kb: Dict[str, Any]) -> None:
    """Inyecta guías paso a paso de Sophos Firewall OS v22 WebAdmin en todos los pasos con vendor 'sophos'."""
    for tech_key, tech in kb.items():
        if not isinstance(tech, dict) or "sophos" not in tech.get("vendors", []):
            continue
        default_guide = TECH_DEFAULT_SOPHOS_V22.get(tech_key) or TECH_DEFAULT_SOPHOS_V22.get(tech_key.replace("_config", ""))
        for step_key, step in tech.get("steps", {}).items():
            if not isinstance(step, dict):
                continue
            guide = STEP_SPECIFIC_SOPHOS_V22.get(step_key) or default_guide
            if guide:
                step.setdefault("gui_steps", {})["sophos"] = guide
