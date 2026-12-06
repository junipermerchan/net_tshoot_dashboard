"""
Módulo de enriquecimiento completo de comandos por vendor y conceptos técnicos
para NET-TSHOOT Dashboard.

1. Completa TODOS los comandos faltantes en cualquier (tecnología, paso, vendor).
2. Asigna comandos específicos por protocolo para Datacom DmOS, Sophos SFOS y Teltonika RutOS.
3. Completa TECH_CONCEPTS con explicaciones claras y detalladas en las 6 pestañas
   (Definición, Conceptos Clave, Arquitectura, Control vs Datos, Estrategia de TS, Fundamentos)
   para todas las tecnologías del dashboard.
"""

from typing import Dict, Any

# ==============================================================================
# 1. COMANDOS FALTANTES POR (TECNOLOGÍA, PASO, VENDOR)
# ==============================================================================
MISSING_VENDOR_STEP_CMDS: Dict[str, Dict[str, Dict[str, Any]]] = {
    "bfd_config": {
        "bfd_config_start": {
            "huawei": {
                "tier1": [
                    "system-view",
                    "bfd",
                    "quit",
                    "interface GigabitEthernet0/0/1",
                    " bfd min-tx-interval 50 min-rx-interval 50 detect-multiplier 3",
                    " commit",
                ],
                "tier2": [
                    "display bfd session all",
                    "display bfd interface",
                ],
                "tier3": [
                    "display bfd statistics all",
                ],
                "arch": [
                    "display current-configuration | include bfd",
                ],
            }
        }
    },
    "bgp_config": {
        "bgp_config_hybrid": {
            "adtran": {
                "tier1": [
                    "configure terminal",
                    "router bgp 65001",
                    " neighbor 10.0.0.2 remote-as 65002",
                    " address-family ipv6 unicast",
                    "  neighbor 10.0.0.2 activate",
                    " exit",
                ],
                "tier2": ["show bgp ipv6 unicast summary"],
            },
            "ta5k": {
                "tier1": [
                    "configure terminal",
                    "router bgp 65001",
                    " neighbor 10.0.0.2 remote-as 65002",
                    " address-family ipv6 unicast",
                    "  neighbor 10.0.0.2 activate",
                ],
                "tier2": ["show bgp ipv6 unicast summary"],
            },
            "zone": {
                "tier1": [
                    "system-view",
                    "bgp 65001",
                    " peer 10.0.0.2 as-number 65002",
                    " ipv6-family unicast",
                    "  peer 10.0.0.2 enable",
                    " commit",
                ],
                "tier2": ["display bgp ipv6 peer"],
            },
        },
        "bgp_config_linklocal": {
            "adtran": {
                "tier1": [
                    "configure terminal",
                    "router bgp 65001",
                    " neighbor fe80::2%gigabit-ethernet 0/1 remote-as 65002",
                    " address-family ipv6 unicast",
                    "  neighbor fe80::2%gigabit-ethernet 0/1 activate",
                ],
                "tier2": ["show bgp ipv6 unicast neighbors"],
            },
            "ta5k": {
                "tier1": [
                    "configure terminal",
                    "router bgp 65001",
                    " neighbor fe80::2 remote-as 65002",
                    " address-family ipv6 unicast",
                    "  neighbor fe80::2 activate",
                ],
                "tier2": ["show bgp ipv6 unicast summary"],
            },
            "zone": {
                "tier1": [
                    "system-view",
                    "bgp 65001",
                    " peer fe80::2 as-number 65002",
                    " peer fe80::2 connect-interface GigabitEthernet0/0/1",
                    " ipv6-family unicast",
                    "  peer fe80::2 enable",
                ],
                "tier2": ["display bgp ipv6 peer verbose"],
            },
        },
    },
    "dmvpn_config": {
        "dmvpn_config_start": {
            "cisco_iosxr": {
                "tier1": [
                    "# IOS-XR no soporta DMVPN (NHRP) nativo; usar FlexVPN / GRE + IPsec estático o P2P",
                    "configure",
                    "interface tunnel-ip10",
                    " ipv4 address 172.16.0.1/24",
                    " tunnel mode gre ipv4",
                    " tunnel source GigabitEthernet0/0/0/0",
                    " tunnel destination 203.0.113.2",
                    "commit",
                ],
                "tier2": ["show interface tunnel-ip10"],
            },
            "juniper": {
                "tier1": [
                    "# En Juniper SRX el equivalente multipunto es ADVPN (Auto Discovery VPN) o st0 IPsec Hub-Spoke",
                    "configure",
                    "set interfaces st0 unit 0 family inet address 172.16.0.1/24",
                    "set security ike gateway GW-HUB dynamic user-at-hostname hub.corp.local",
                    "commit check",
                ],
                "tier2": ["show security ike security-associations", "show interfaces st0 terse"],
            },
        },
        "dmvpn_config_spoke": {
            "cisco_iosxr": {
                "tier1": [
                    "configure",
                    "interface tunnel-ip10",
                    " ipv4 address 172.16.0.2/24",
                    " tunnel mode gre ipv4",
                    " tunnel source GigabitEthernet0/0/0/0",
                    " tunnel destination 203.0.113.1",
                    "commit",
                ],
                "tier2": ["show ipsec tunnel summary"],
            },
            "juniper": {
                "tier1": [
                    "configure",
                    "set interfaces st0 unit 0 family inet address 172.16.0.2/24",
                    "set security ipsec vpn VPN-TO-HUB bind-interface st0.0",
                    "set security ipsec vpn VPN-TO-HUB ike gateway GW-HUB",
                    "commit check",
                ],
                "tier2": ["show security ipsec security-associations"],
            },
        },
        "dmvpn_config_ipsec": {
            "cisco_iosxr": {
                "tier1": [
                    "configure",
                    "crypto ipsec profile PROF-GRE",
                    " set transform-set TS-AES256",
                    "interface tunnel-ip10",
                    " tunnel protection ipsec profile PROF-GRE",
                    "commit",
                ],
                "tier2": ["show crypto ipsec sa"],
            },
            "juniper": {
                "tier1": [
                    "configure",
                    "set security ipsec proposal PROP-AES256 protocol esp encryption-algorithm aes-256-cbc authentication-algorithm hmac-sha-256-128",
                    "set security ipsec policy POL-IPSEC proposals PROP-AES256",
                    "commit check",
                ],
                "tier2": ["show security ipsec statistics"],
            },
        },
        "dmvpn_config_getvpn": {
            "cisco_iosxr": {
                "tier1": [
                    "# GETVPN es específico de Cisco IOS / IOS-XE; en IOS-XR usar IPsec/MACsec",
                    "show crypto ipsec sa detail",
                    "show macsec mka session",
                ],
            },
            "juniper": {
                "tier1": [
                    "# GETVPN es propietario de Cisco; en Juniper usar Group VPN (SRX) o IPsec ADVPN",
                    "show security group-vpn member sa",
                    "show security ipsec security-associations",
                ],
            },
        },
        "dmvpn_config_commit": {
            "cisco_iosxr": {
                "tier1": ["commit", "show configuration commit list", "show interface tunnel-ip10"],
            },
            "juniper": {
                "tier1": ["commit check", "commit and-quit", "show security ipsec security-associations"],
            },
        },
    },
    "eigrp": {
        "eigrp_ts_start": {
            "huawei": {
                "tier1": [
                    "# EIGRP es protocolo Cisco; en Huawei VRP validar conectividad IGP (OSPF/IS-IS) o redistribución",
                    "display ip interface brief",
                    "display ip routing-table",
                ],
                "tier2": ["display ospf peer brief", "display isis peer"],
            }
        },
        "eigrp_ts_topo": {
            "huawei": {
                "tier1": ["display ip routing-table verbose", "display ospf routing"],
            },
            "juniper": {
                "tier1": [
                    "# JunOS no ejecuta EIGRP nativo; verificar rutas redistribuidas vía OSPF/BGP",
                    "show route summary",
                    "show route protocol bgp",
                ],
            },
        },
        "eigrp_ts_sia": {
            "huawei": {
                "tier1": ["display logbuffer | include OSPF", "display cpu-usage"],
            },
            "juniper": {
                "tier1": ["show log messages | match rpd", "show system processes extensive | match rpd"],
            },
        },
        "eigrp_ts_doc": {
            "juniper": {
                "tier1": ["show configuration protocols | display set", "show route summary"],
            }
        },
    },
    "eigrp_config": {
        "eigrp_config_start": {
            "fortinet": {
                "tier1": [
                    "# FortiOS no soporta EIGRP nativo; usar OSPF o BGP en frontera con routers Cisco",
                    "config router ospf",
                    " set router-id 1.1.1.1",
                    "end",
                ],
                "tier2": ["get router info routing-table all"],
            }
        },
        "eigrp_config_stub": {
            "fortinet": {
                "tier1": ["get router info ospf neighbor", "get router info routing-table summary"],
            },
            "huawei": {
                "tier1": [
                    "# Huawei VRP no soporta EIGRP; equivalente Stub en OSPF:",
                    "system-view",
                    "ospf 1",
                    " area 0.0.0.1",
                    "  stub",
                    "commit",
                ],
            },
        },
        "eigrp_config_redist": {
            "cisco_iosxr": {
                "tier1": [
                    "configure",
                    "router eigrp 100",
                    " address-family ipv4",
                    "  redistribute ospf 1 metric 10000 100 255 1 1500",
                    "commit",
                ],
                "tier2": ["show eigrp topology"],
            },
            "fortinet": {
                "tier1": [
                    "config router ospf",
                    " config redistribute \"static\"",
                    "  set status enable",
                    " end",
                    "end",
                ],
            },
            "huawei": {
                "tier1": [
                    "system-view",
                    "ospf 1",
                    " import-route static",
                    "commit",
                ],
            },
        },
        "eigrp_config_commit": {
            "cisco_iosxr": {
                "tier1": ["commit", "show eigrp neighbors", "show eigrp topology"],
            }
        },
    },
    "evpn_config": {
        "evpn_config_start": {
            "fortinet": {
                "tier1": [
                    "config router bgp",
                    " set as 65000",
                    " config neighbor",
                    "  edit \"10.0.0.2\"",
                    "   set remote-as 65000",
                    "   set activate-evpn enable",
                    "  next",
                    " end",
                    "end",
                ],
                "tier2": ["get router info bgp evpn summary"],
            }
        },
        "evpn_config_vxlan": {
            "fortinet": {
                "tier1": [
                    "config system vxlan",
                    " edit \"vxlan100\"",
                    "  set interface \"port1\"",
                    "  set vni 10010",
                    "  set remote-ip \"10.0.0.2\"",
                    " next",
                    "end",
                ],
                "tier2": ["diagnose sys vxlan fdb list vxlan100"],
            }
        },
    },
    "fiber_ont": {
        "fiber_ont_ts_zhone_onu_status": {
            "adtran": {
                "tier1": ["show interface gpon-ont 1/1/1@1", "show interface gpon-ont 1/1/1@1 optical-stats"],
                "tier2": ["show alarms active"],
            }
        },
        "fiber_ont_ts_zhone_bridge": {
            "adtran": {
                "tier1": ["show evc-map", "show mac-address-table interface gpon-ont 1/1/1@1"],
            }
        },
        "fiber_ont_ts_zhone_delete": {
            "adtran": {
                "tier1": ["configure terminal", "no interface gpon-ont 1/1/1@1", "end"],
            }
        },
    },
    "fiber_ont_config": {
        step_k: {
            "adtran": {"tier1": ["show interface gpon-ont summary", "show evc-map", "show running-config interface gpon-ont 1/1/1@1"]},
            "huawei": {"tier1": ["display ont info 0 1 1 0", "display service-port port 0/1/1 ont 0", "display ont optical-info 0 1 1 0"]},
            "zte": {"tier1": ["show gpon onu state gpon-olt_1/1/1", "show running-config interface gpon-onu_1/1/1:1", "show pon power attenuation gpon-onu_1/1/1:1"]},
        }
        for step_k in (
            "fiber_ont_config_zhone_bridge_pppoe",
            "fiber_ont_config_zhone_bridge_tls",
            "fiber_ont_config_zhone_port_desc",
            "fiber_ont_config_zhone_provision",
            "fiber_ont_config_zhone_vlan_verify",
            "fiber_ont_config_zhone_voip",
        )
    },
    "ipv6_config": {
        "ipv6_config_ospf3": {
            "zte": {
                "tier1": ["configure terminal", "ipv6 router ospf 1", " router-id 1.1.1.1", "interface gei_1/1/1", " ipv6 ospf 1 area 0"],
                "tier2": ["show ipv6 ospf neighbor"],
            }
        },
        "ipv6_config_bgp": {
            "zte": {
                "tier1": ["configure terminal", "router bgp 65001", " neighbor 2001:db8::2 remote-as 65002", " address-family ipv6 unicast", "  neighbor 2001:db8::2 activate"],
                "tier2": ["show bgp ipv6 unicast summary"],
            }
        },
        "ipv6_config_tunnels": {
            "zte": {
                "tier1": ["configure terminal", "interface tunnel1", " tunnel mode ipv6ip", " ipv6 address 2001:db8:10::1/64"],
                "tier2": ["show ipv6 interface brief"],
            }
        },
        "ipv6_config_commit": {
            "zte": {
                "tier1": ["write", "show ipv6 route", "show ipv6 interface brief"],
            }
        },
    },
    "l3vpn_config": {
        "l3vpn_config_start": {
            "huawei": {
                "tier1": [
                    "system-view",
                    "ip vpn-instance VRF_CLIENTE",
                    " ipv4-family",
                    "  route-distinguisher 65001:100",
                    "  vpn-target 65001:100 export-extcommunity",
                    "  vpn-target 65001:100 import-extcommunity",
                    "commit",
                ],
                "tier2": ["display ip vpn-instance verbose VRF_CLIENTE"],
            }
        }
    },
    "multicast": {
        "mcast_start": {
            "huawei": {
                "tier1": ["display pim interface", "display multicast routing-table"],
                "tier2": ["display pim neighbor", "display igmp group"],
                "tier3": ["display multicast forwarding-table"],
                "arch": ["display current-configuration | include multicast"],
            }
        },
        "mcast_igmp": {
            "huawei": {
                "tier1": ["display igmp interface", "display igmp group"],
                "tier2": ["display igmp snooping group"],
                "tier3": ["debugging igmp all"],
            }
        },
        "mcast_pim": {
            "huawei": {
                "tier1": ["display pim neighbor", "display pim interface"],
                "tier2": ["display pim routing-table", "display ip routing-table <source-ip>"],
                "tier3": ["display pim control-message counters"],
            }
        },
        "mcast_rp": {
            "huawei": {
                "tier1": ["display pim rp-info"],
                "tier2": ["display pim bsr-info", "display pim claimed-route"],
                "tier3": ["display pim routing-table verbose"],
            }
        },
        "mcast_msdp": {
            "huawei": {
                "tier1": ["display msdp brief"],
                "tier2": ["display msdp peer-status", "display msdp sa-cache"],
                "tier3": ["display msdp statistics"],
            }
        },
        "mcast_fwd": {
            "huawei": {
                "tier1": ["display multicast forwarding-table"],
                "tier2": ["display multicast routing-table <group-ip>"],
                "tier3": ["display multicast forwarding-table statistics"],
            }
        },
    },
    "nat": {
        "nat_tshoot_start": {
            "huawei": {
                "tier1": ["display nat session all", "display nat outbound"],
                "tier2": ["display nat server", "display nat statistics"],
                "tier3": ["display firewall session table verbose"],
                "arch": ["display current-configuration | include nat"],
            }
        },
        "nat_tshoot_exhaustion": {
            "huawei": {
                "tier1": ["display nat address-group", "display nat statistics"],
                "tier2": ["display nat session number", "display cpu-usage"],
                "tier3": ["display nat log"],
            }
        },
        "nat_tshoot_debug": {
            "huawei": {
                "tier1": ["display nat session source <ip-privada>"],
                "tier2": ["display firewall session table source inside <ip-privada>"],
                "tier3": ["debugging nat packet", "terminal monitor", "terminal debugging"],
            }
        },
    },
    "noc_operaciones": {
        "noc_ont_gpon_mgmt": {
            "raisecom": {
                "tier1": ["show interface gpon-olt 1/1", "show gpon-onu status"],
                "tier2": ["show gpon-onu optical-transceiver-diagnosis", "show mac-address-table l2-address"],
                "tier3": ["show port statistics"],
            }
        }
    },
    "noc_operaciones_config": {
        "noc_config_ont_provisioning": {
            "raisecom": {
                "tier1": ["config", "interface gpon-olt 1/1", " create gpon-onu 1 sn <ont-sn>", " write"],
                "tier2": ["show gpon-onu status"],
            }
        }
    },
    "ospf": {
        "ospf_auth": {
            "huawei": {
                "tier1": ["display ospf interface <interface>", "display ospf error"],
                "tier2": ["display interface <interface> | include MTU", "display ospf peer"],
                "tier3": ["debugging ospf packet hello"],
                "arch": ["display current-configuration configuration ospf"],
            }
        },
        "ospf_spf": {
            "huawei": {
                "tier1": ["display ospf spf-statistics", "display cpu-usage"],
                "tier2": ["display ospf lsdb brief", "display ospf lsdb router self-originate"],
                "tier3": ["display ospf cumulative"],
            }
        },
        "ospf_bfd_gr": {
            "huawei": {
                "tier1": ["display ospf bfd session all", "display bfd session all"],
                "tier2": ["display ospf graceful-restart status", "display logbuffer | include OSPF"],
                "tier3": ["display ospf peer last-nbr-down"],
            }
        },
    },
    "pbr_config": {
        "pbr_config_start": {
            "cisco_iosxr": {
                "tier1": [
                    "# En IOS-XR PBR se implementa con ABF (ACL-Based Forwarding) o PBF",
                    "configure",
                    "ipv4 access-list ABF_PBR_CLIENT",
                    " 10 permit ipv4 192.168.10.0/24 any nexthop1 ipv4 10.0.0.2",
                    " 20 permit ipv4 any any",
                    "interface GigabitEthernet0/0/0/1",
                    " ipv4 access-group ABF_PBR_CLIENT ingress",
                    "commit",
                ],
                "tier2": ["show access-lists ipv4 ABF_PBR_CLIENT hardware ingress location 0/0/CPU0"],
            }
        },
        "pbr_config_commit": {
            "cisco_iosxr": {
                "tier1": ["commit", "show running-config ipv4 access-list ABF_PBR_CLIENT", "show cef ipv4"],
            }
        },
    },
    "seguridad_config": {
        "seguridad_config_start": {
            "cisco_iosxr": {
                "tier1": [
                    "configure",
                    "crypto ipsec transform-set TS-AES256",
                    " transform esp-aes-256 esp-sha256-hmac",
                    "commit",
                ],
                "tier2": ["show crypto ipsec sa"],
            }
        },
        "seguridad_config_macsec": {
            "cisco_iosxr": {
                "tier1": [
                    "configure",
                    "key chain KC-MACSEC macsec",
                    " key 10",
                    "  key-string clear 0123456789ABCDEF0123456789ABCDEF",
                    "  cryptographic-algorithm aes-128-cmac",
                    "interface HundredGigE0/0/0/0",
                    " macsec psk-keychain KC-MACSEC policy POL-MACSEC",
                    "commit",
                ],
                "tier2": ["show macsec mka session", "show macsec ea"],
            }
        },
        "seguridad_config_acls": {
            "cisco_iosxr": {
                "tier1": [
                    "configure",
                    "ipv4 access-list ACL_EDGE_IN",
                    " 10 permit tcp 10.0.0.0/8 any eq bgp",
                    " 20 deny ipv4 any any log",
                    "interface GigabitEthernet0/0/0/0",
                    " ipv4 access-group ACL_EDGE_IN ingress",
                    "commit",
                ],
                "tier2": ["show access-lists ipv4 ACL_EDGE_IN"],
            }
        },
        "seguridad_config_8021x": {
            "cisco_iosxr": {
                "tier1": [
                    "# En IOS-XR (Core/PE) usar CoPP (LPTS) y autenticación AAA/TACACS+",
                    "show lpts pifib hardware police location 0/0/CPU0",
                    "show aaa userdb",
                ],
            }
        },
        "seguridad_config_commit": {
            "cisco_iosxr": {
                "tier1": ["commit", "show configuration commit list", "show access-lists summary"],
            }
        },
    },
    "static_config": {
        "static_config_start": {
            "huawei": {
                "tier1": [
                    "system-view",
                    "ip route-static 192.168.100.0 255.255.255.0 10.0.0.2",
                    "save",
                ],
                "tier2": ["display ip routing-table protocol static"],
            }
        },
        "static_config_ecmp": {
            "huawei": {
                "tier1": [
                    "system-view",
                    "ip route-static 192.168.100.0 255.255.255.0 10.0.0.2",
                    "ip route-static 192.168.100.0 255.255.255.0 10.0.1.2",
                    "save",
                ],
                "tier2": ["display ip routing-table 192.168.100.0 verbose"],
            }
        },
    },
    "vxlan_config": {
        "vxlan_config_start": {
            "cisco_iosxr": {
                "tier1": [
                    "configure",
                    "interface nve1",
                    " member vni 10010",
                    "  host-reachability protocol bgp",
                    " source-interface Loopback0",
                    "commit",
                ],
                "tier2": ["show nve vni", "show nve peers"],
            }
        }
    },
}


# ==============================================================================
# 2. CONCEPTOS COMPLETOS Y CLAROS (TECH_CONCEPTS) PARA TODAS LAS TECNOLOGÍAS
# ==============================================================================
ENRICHED_TECH_CONCEPTS: Dict[str, Dict[str, str]] = {
    "noc_operaciones": {
        "definition": (
            "La **Zona NOC (Network Operations Center)** agrupa el flujo estándar de triage L1/L2, verificación "
            "de potencia óptica (DOM/DDM), validación de entrega a cliente (CE/PE) y diagnóstico rápido de caídas "
            "masivas o degradaciones de servicio en redes Enterprise y Carrier."
        ),
        "key_concepts": (
            "• **Modelo de Triage por Capas (Bottom-Up):** Validar primero Capa 1 (energía, link, potencia Rx/Tx óptica, errores CRC), luego Capa 2 (VLAN, MAC, ARP/NDP) y finalmente Capa 3 (routing, ICMP, MTU).\n"
            "• **Presupuesto Óptico (Optical Power Budget):** Verificar niveles de recepción (Rx) dentro del rango del transceiver SFP/SFP+ (típico -3 dBm a -20 dBm en 10G-LR; -8 dBm a -27 dBm en GPON).\n"
            "• **Aislamiento de Falla (Demarcación):** Separar si la falla está en la red del cliente (LAN/CPE), en la última milla (fibra/ONT) o en el Core/Uplink del operador.\n"
            "• **Regla del Cambio Reciente:** Validar si hubo ventanas de mantenimiento, RFCs o cambios de configuración en las últimas 24 horas."
        ),
        "architecture": (
            "Cadena de entrega típica: `Cliente (LAN/CPE)` ↔ `Demarcación (ONT / Switch Acceso / NID)` ↔ "
            "`Agregación (OLT / Switch Metro)` ↔ `PE / BNG (Enrutamiento L3 / VRF)` ↔ `Core / Internet`."
        ),
        "control_vs_data": (
            "• **Plano de Control / Gestión:** SNMP, Syslog, SSH/NETCONF, telemetría DOM/DDM y sesiones de protocolo (LACP, OSPF, BGP).\n"
            "• **Plano de Datos:** Tráfico del cliente en interfaces físicas/subinterfaces, colas de QoS, contadores de descartes (input/output drops, CRC, FCS)."
        ),
        "troubleshooting_strategy": (
            "1. **Confirmar alcance:** ¿Afecta a un cliente, una tarjeta PON/puerto o un nodo completo?\n"
            "2. **Capa Física y Óptica:** Revisar estado del puerto, potencia Tx/Rx, errores CRC/input errors y flap de interfaz.\n"
            "3. **Capa 2 y ARP:** Confirmar aprendizaje de MAC del cliente en la VLAN correcta y resolución ARP/NDP.\n"
            "4. **Capa 3 y Rendimiento:** Probar ping con tamaño de paquete (DF bit para MTU), traceroute y revisar saturación de ancho de banda."
        ),
        "configuration_basics": (
            "• Estandarizar descripciones de puertos (`CID | Cliente | Servicio`), habilitar logging con timestamps precisos (NTP), SNMP/telemetría y respaldo automático de configuraciones."
        ),
    },
    "cgnat_exhaustion_tshoot": {
        "definition": (
            "**CGNAT (Carrier-Grade NAT / NAT444, RFC 6598 & RFC 6888)** permite a los ISPs compartir una dirección "
            "IPv4 pública entre múltiples abonados mediante traducción a gran escala usando el rango privado compartido "
            "`100.64.0.0/10` y técnicas como **BPA (Bulk Port Allocation)** para asignar bloques fijos de puertos."
        ),
        "key_concepts": (
            "• **Port Exhaustion (Agotamiento de Puertos):** Ocurre cuando un abonado o un pool completo agota sus puertos TCP/UDP disponibles, provocando timeouts en navegación, fallas de DNS y sesiones rechazadas.\n"
            "• **BPA / PBA (Port Block Allocation):** Asigna bloques contiguos de puertos (ej. 512 o 1024 puertos por usuario) reduciendo en >95% el volumen de logs legales (Syslog/IPFIX) frente a logging por sesión.\n"
            "• **Ratio de Oversubscription:** Relación de abonados por IP pública (ej. 1:32 o 1:64). Ratios excesivos generan agotamiento en horas pico.\n"
            "• **Hairpinning y ALG:** Necesidad de enrutar tráfico entre dos abonados detrás del mismo CGNAT y manejar protocolos sensibles (SIP, FTP, IPSec)."
        ),
        "architecture": (
            "El tráfico del abonado (`100.64.x.y`) llega al router CGNAT / BNG, que aplica traducción stateful "
            "en tarjetas de servicio dedicadas (MS-MPC, ISM, VSM o ASICs NPU) hacia un pool de IPs públicas y envía "
            "registros de asignación de bloques (PBA) al servidor colector de logs."
        ),
        "control_vs_data": (
            "• **Plano de Control:** Gestión de pools públicos, asignación de bloques PBA por suscriptor, exportación de logs Syslog/IPFIX y publicación de rutas del pool vía BGP.\n"
            "• **Plano de Datos:** Creación/búsqueda de sesiones en tablas de hardware a millones de paquetes por segundo, expiración de timers TCP/UDP/ICMP y contadores de `port-allocation-failures`."
        ),
        "troubleshooting_strategy": (
            "1. **Verificar utilización del pool:** Revisar porcentaje de IPs/puertos usados y contadores de `port exhaustion` o `block allocation failures`.\n"
            "2. **Identificar top-talkers:** Detectar abonados con abuso de sesiones (P2P, botnets, malware) consumiendo múltiples bloques.\n"
            "3. **Revisar timers de sesión:** Validar que timers de UDP (30–60s) y TCP TIME_WAIT/FIN no sean excesivamente largos.\n"
            "4. **Validar logging:** Confirmar que el fallo no sea por bloqueo ante pérdida de conectividad con el colector de logs."
        ),
        "configuration_basics": (
            "• Definir pools públicos dedicados, tamaño de bloque PBA (ej. `block-size 512`), límite máximo de bloques por suscriptor (ej. `max-blocks-per-user 4`) y exportación de logs IPFIX/Syslog redundante."
        ),
    },
    "cgnat_bpa": {
        "definition": (
            "**CGNAT con BPA (Bulk Port Allocation / Port Block Allocation)** es la arquitectura estándar de operadores "
            "para desplegar NAT444 escalable asignando rangos determinísticos o dinámicos de puertos a cada suscriptor "
            "con mínimo impacto en CPU y almacenamiento de logs."
        ),
        "key_concepts": (
            "• **Bloque de Puertos (Block Size):** Cantidad de puertos asignados por reserva (típico 256, 512 o 1024).\n"
            "• **Máximo de Bloques por Usuario:** Evita que un solo cliente monopolice una IP pública completa.\n"
            "• **Rango RFC 6598 (`100.64.0.0/10`):** Espacio dedicado de Carrier-Grade NAT para evitar colisiones con redes LAN privadas (`192.168.0.0/16`, `10.0.0.0/8`).\n"
            "• **Endpoint-Independent Mapping (EIM) / Filtering (EIF):** Comportamiento recomendado por RFC 6888 para compatibilidad con juegos online, VoIP y WebRTC."
        ),
        "architecture": (
            "Arquitectura `CPE (LAN 192.168.x.x)` → `NAT1 (CPE)` → `Red Acceso (100.64.x.x)` → `CGNAT/BNG (NAT2 con BPA)` → `Internet (IP Pública)`."
        ),
        "control_vs_data": (
            "• **Plano de Control:** Definición de Service-Sets, pools NAT, políticas de asignación PBA y envío de eventos de creación/liberación de bloque.\n"
            "• **Plano de Datos:** Traducción a velocidad de línea de cabeceras IP/TCP/UDP y recálculo de checksums en hardware."
        ),
        "troubleshooting_strategy": (
            "1. Verificar que el pool público esté anunciado hacia el core/Internet.\n"
            "2. Confirmar que el suscriptor recibe un bloque PBA activo.\n"
            "3. Validar contadores de descartes por `max-blocks-exceeded` o `pool-exhausted`."
        ),
        "configuration_basics": (
            "• Configurar el pool público, habilitar `port-block-allocation`, definir `block-size` y `max-blocks`, y asociar un perfil de logging Syslog/IPFIX."
        ),
    },
    "evpn_vxlan_tshoot": {
        "definition": (
            "**EVPN-VXLAN (RFC 7432 / RFC 8365)** combina un plano de control **MP-BGP EVPN** con un plano de datos "
            "**VXLAN (UDP 4789)** para construir fabrics Spine-Leaf multi-tenant con movilidad de VMs, balanceo activo-activo "
            "(ESI Multi-homing) y eliminación de inundación excesiva (flood & learn)."
        ),
        "key_concepts": (
            "• **VTEP y VNI:** El VTEP encapsula tramas Ethernet dentro de UDP/IP usando un VNI de 24 bits (L2VNI por VLAN/Bridge-Domain y L3VNI por VRF).\n"
            "• **Rutas EVPN Clave:** Type-2 (MAC/IP), Type-3 (IMET para tráfico BUM), Type-5 (IP Prefix para routing L3 entre VRFs) y Type-1/Type-4 (ESI Multi-homing).\n"
            "• **Underlay vs Overlay:** El Underlay (OSPF/IS-IS/eBGP) da alcanzabilidad entre Loopbacks VTEP con MTU ≥ 1600 (ideal 9216); el Overlay transporta tráfico tenant.\n"
            "• **Anycast Gateway:** Todos los Leaf comparten la misma IP y MAC virtual de gateway para movilidad transparente."
        ),
        "architecture": (
            "Topología Spine-Leaf IP Clos: los **Leaf** actúan como VTEPs terminando VXLAN y ejecutando EVPN; los **Spine** "
            "actúan como Route Reflectors BGP EVPN y routers IP de alta velocidad sin estado VXLAN."
        ),
        "control_vs_data": (
            "• **Plano de Control:** Sesiones MP-BGP EVPN (`l2vpn evpn`) intercambiando rutas Type 1–5 con Route Targets (RT) y Route Distinguishers (RD).\n"
            "• **Plano de Datos:** Encapsulación VXLAN (50 bytes de overhead), tablas MAC/ARP locales sincronizadas con hardware FIB y túneles NVE/VTEP activos."
        ),
        "troubleshooting_strategy": (
            "1. **Validar Underlay y MTU:** Ping con DF-bit (≥1550 bytes) entre Loopbacks de los VTEPs.\n"
            "2. **Validar MP-BGP EVPN:** Confirmar adyacencias `Established` y que existan rutas Type-2 (MAC/IP) y Type-3 (IMET) con los Route Targets correctos.\n"
            "3. **Validar Plano de Datos VTEP:** Verificar que el VNI esté UP, que el peer VTEP aparezca en la lista de flood/NVE y que la MAC/IP remota esté instalada en la tabla L2/L3."
        ),
        "configuration_basics": (
            "• Configurar Underlay con Jumbo Frames (MTU 9216), Loopback VTEP, sesiones MP-BGP `l2vpn evpn`, mapeo VLAN↔L2VNI, VRF↔L3VNI y Route Targets consistentes."
        ),
    },
    "master_interface_discovery_l1_l7": {
        "definition": (
            "Guía **Máster Multi-Vendor de Descubrimiento de Interfaces y Diagnóstico Integral (Capas 1 a 7)** diseñada "
            "para inspeccionar rápidamente cualquier equipo de red desconocido o en incidente activo, recorriendo desde el "
            "estado físico/óptico hasta políticas L7 y trazas de paquetes."
        ),
        "key_concepts": (
            "• **Inventario Rápido de Interfaces:** Identificar qué interfaces están UP/UP, sus IPs, VRFs, VLANs y descripciones en menos de 1 minuto.\n"
            "• **Correlación Capa por Capa (L1→L7):** L1 (Link/Óptica/CRC) → L2 (MAC/VLAN/STP/LACP) → L3 (ARP/NDP/Routing) → L4 (Sesiones TCP/UDP/NAT) → L7 (Políticas/IPS/DNS/HTTP).\n"
            "• **Contadores de Error y Descartes:** Diferenciar errores físicos (CRC, RX symbol, ópticos) de descartes lógicos (ACL, QoS tail-drop, uRPF, MTU)."
        ),
        "architecture": (
            "Metodología transversal aplicable a Routers Core/Edge, Switches L2/L3, Firewalls NGFW y equipos de acceso CPE/OLT."
        ),
        "control_vs_data": (
            "• **Plano de Control:** Estado administrativo, negociación de velocidad/dúplex, LLDP/CDP y tablas de enrutamiento.\n"
            "• **Plano de Datos:** Tráfico real en el puerto, contadores de paquetes/bytes, sesiones activas y capturas en vivo (`tcpdump` / `sniffer`)."
        ),
        "troubleshooting_strategy": (
            "1. Listar interfaces activas y vecinos LLDP/CDP para mapear la topología real.\n"
            "2. Verificar potencia óptica y contadores de errores L1/L2.\n"
            "3. Comprobar tabla ARP/MAC y ruta hacia el destino.\n"
            "4. Inspeccionar sesiones firewall/NAT y realizar captura de paquetes si el tráfico se descarta."
        ),
        "configuration_basics": (
            "• Mantener LLDP habilitado en enlaces troncales, descripciones claras en cada interfaz y monitoreo continuo de contadores de error."
        ),
    },
    "fortinet_interface_discovery_l1_l7": {
        "definition": (
            "Guía especializada para **Fortinet FortiOS (FortiGate)** que cubre el descubrimiento de interfaces físicas, "
            "VLANs, agregados, zonas SD-WAN y el diagnóstico completo desde Capa 1 hasta inspección UTM/NGFW Capa 7."
        ),
        "key_concepts": (
            "• **Diagnose Debug Flow:** Herramienta clave en FortiOS para rastrear exactamente qué política, NAT o ruta procesa o descarta un paquete.\n"
            "• **Sniffer Integrado (`diagnose sniffer packet`):** Permite capturar tráfico con verbosidad 4 o 6 viendo interfaz de entrada/salida.\n"
            "• **Hardware Offload (NP6/NP7):** En ciertos diagnósticos con sniffer o debug flow, las sesiones aceleradas por ASIC NP requieren atención o deshabilitar `auto-asic-offload` temporalmente.\n"
            "• **SD-WAN & Policy Routes:** El orden de evaluación en FortiOS es Policy Routes → SD-WAN Rules → FIB (Routing Table)."
        ),
        "architecture": (
            "FortiGate procesa paquetes mediante el motor **SPU (NP + CP)**: primero validación de interfaz/VLAN y sesión, "
            "luego lookup de ruta y política firewall, NAT y perfiles de inspección de seguridad (AV, IPS, WebFilter, SSL)."
        ),
        "control_vs_data": (
            "• **Plano de Control:** `get system interface`, `get router info routing-table all`, `diagnose sys sdwan health-check`.\n"
            "• **Plano de Datos:** `diagnose sys session list`, `diagnose debug flow`, `diagnose sniffer packet`."
        ),
        "troubleshooting_strategy": (
            "1. Verificar estado físico/óptico con `get hardware nic <port>` y `diagnose hardware deviceinfo nic`.\n"
            "2. Confirmar ARP (`get system arp`) y ruta (`get router info routing-table details <ip>`).\n"
            "3. Ejecutar `diagnose debug flow` filtrando por IP para ver el ID exacto de la política o el motivo del drop (`iprope_in_check`, `reverse path check fail`)."
        ),
        "configuration_basics": (
            "• Organizar interfaces en Zonas, configurar Health-Checks de SD-WAN precisos y habilitar logging en las políticas de denegación implícita."
        ),
    },
    "sophos_interface_discovery_l1_l7": {
        "definition": (
            "Guía integral para **Sophos Firewall OS (SFOS — XG / XGS)** orientada al descubrimiento de interfaces, "
            "rutas, reglas firewall/NAT y trazado de paquetes en vivo desde consola y Advanced Shell."
        ),
        "key_concepts": (
            "• **Consola SFOS vs Advanced Shell:** La consola (`Option 4`) ejecuta comandos `system`/`show`/`tcpdump`/`drop-packet-capture`; el Advanced Shell (`Option 5 > 3`) da acceso a `ip`, `conntrack` y `drppkt`.\n"
            "• **Drop Packet Capture (`drppkt`):** Herramienta indispensable en Sophos SFOS para identificar en segundos por qué un paquete fue descartado (firewall rule 0, spoof, NAT, IPS).\n"
            "• **Precedencia de Rutas (`system route_precedence show`):** Define el orden de evaluación entre rutas estáticas, SD-WAN y VPN.\n"
            "• **Xstream Flow Processor:** Aceleración FastPath para flujos confiables; verificar con `system firewall-acceleration show`."
        ),
        "architecture": (
            "Arquitectura Xstream de Sophos SFOS combinando zonas de seguridad (LAN, WAN, DMZ, VPN), motor de reglas "
            "stateful, reglas NAT desacopladas (desde SFOS v18+) e inspección profunda TLS/IPS."
        ),
        "control_vs_data": (
            "• **Plano de Control:** `console> show network interfaces`, `console> show routing-table`, `console> system route_precedence show`.\n"
            "• **Plano de Datos:** `console> drop-packet-capture`, `console> tcpdump`, `conntrack -L`."
        ),
        "troubleshooting_strategy": (
            "1. Verificar estado de puertos y velocidad/dúplex en consola SFOS.\n"
            "2. Comprobar precedencia de rutas y tabla de enrutamiento.\n"
            "3. Ejecutar `drop-packet-capture 'host <ip>'` para ver al instante el código de descarte y el ID de regla."
        ),
        "configuration_basics": (
            "• Separar zonas correctamente, definir reglas NAT explícitas asociadas a políticas firewall y mantener actualizado el firmware SFOS."
        ),
    },
    "mpls_interas_opt_b_tshoot": {
        "definition": (
            "**MPLS Inter-AS Option B (RFC 4364 Sec. 10b)** interconecta servicios L3VPN entre dos Sistemas Autónomos "
            "mediante una sesión **MP-eBGP VPNv4/VPNv6 directa entre los ASBRs**, sin necesidad de configurar VRFs en los ASBRs."
        ),
        "key_concepts": (
            "• **Swap de Etiquetas VPN en el ASBR:** El ASBR asigna una nueva etiqueta local para cada prefijo VPNv4 y realiza un swap de etiqueta entre el enlace Inter-AS y el túnel LSP interno.\n"
            "• **Retención de Rutas (`retain route-target all`):** Obligatorio en el ASBR cuando no tiene VRFs locales configuradas; de lo contrario descartará todas las rutas VPNv4 recibidas.\n"
            "• **Next-Hop-Self:** El ASBR debe cambiar el Next-Hop hacia sus PE internos (o redistribuir el enlace Inter-AS en el IGP/LDP) para que los PEs resuelvan el LSP.\n"
            "• **MPLS en enlace Inter-AS:** El enlace entre ASBRs no necesita LDP; BGP intercambia las etiquetas directamente (`mpls bgp forwarding`)."
        ),
        "architecture": (
            "`PE-1 (AS 100)` ↔ `ASBR-1 (MP-eBGP VPNv4)` ↔ `ASBR-2 (MP-eBGP VPNv4)` ↔ `PE-2 (AS 200)`. "
            "Se mantienen 3 segmentos LSP encadenados mediante label swap en los ASBRs."
        ),
        "control_vs_data": (
            "• **Plano de Control:** Sesión MP-eBGP VPNv4 entre ASBRs + sesiones MP-iBGP hacia los PEs/RRs locales.\n"
            "• **Plano de Datos:** Pila de 2 etiquetas dentro de cada AS (transporte LDP/SR + servicio VPN) y 1 etiqueta VPN sobre el enlace directo entre ASBRs."
        ),
        "troubleshooting_strategy": (
            "1. Verificar sesión MP-eBGP VPNv4 `Established` entre ASBRs.\n"
            "2. Confirmar que el ASBR retiene rutas VPNv4 (`no bgp default route-target filter` / `retain route-target all`).\n"
            "3. Inspeccionar tabla LFIB/MPLS forwarding en el ASBR para confirmar que existe el swap de etiqueta entrante→saliente."
        ),
        "configuration_basics": (
            "• Habilitar `address-family vpnv4` entre ASBRs, configurar `retain route-target all`, `next-hop-self` hacia el interior y activar forwarding MPLS en la interfaz Inter-AS."
        ),
    },
    "mpls_interas_opt_b": {
        "definition": (
            "Aprovisionamiento de **MPLS Inter-AS Option B**: despliegue de ASBRs con MP-eBGP VPNv4 y retención de "
            "Route Targets para escalar L3VPN entre distintos operadores o dominios autónomos."
        ),
        "key_concepts": (
            "• **Sin VRFs en el ASBR:** Simplifica operación frente a Option A al evitar cientos de subinterfaces por cliente.\n"
            "• **Label Allocation & Swap:** Cada prefijo VPNv4 recibe etiqueta BGP en el ASBR.\n"
            "• **Control de Route Targets:** Se recomienda filtrar RTs permitidos entre operadores mediante `extcommunity-list`."
        ),
        "architecture": "Interconexión de dos dominios MPLS mediante sesión MP-eBGP VPNv4 entre ASBRs con swap de etiquetas en la frontera.",
        "control_vs_data": "• **Control:** MP-eBGP VPNv4 entre ASBRs.\n• **Datos:** Swap de etiqueta VPN en la LFIB del ASBR.",
        "troubleshooting_strategy": "1. Validar `retain route-target`.\n2. Confirmar `next-hop-self` hacia el dominio interno.\n3. Verificar LFIB en ambos ASBRs.",
        "configuration_basics": "• Activar `vpnv4 unicast` en el peering eBGP del ASBR y deshabilitar el filtrado automático de Route Targets.",
    },
    "mpls_interas_opt_c_tshoot": {
        "definition": (
            "**MPLS Inter-AS Option C (RFC 4364 Sec. 10c)** ofrece máxima escalabilidad: los ASBRs **no almacenan rutas "
            "VPNv4**, únicamente intercambian las Loopbacks de los PEs usando **BGP Labeled Unicast (BGP-LU, RFC 8277)**, "
            "mientras los PEs/RRs establecen sesiones **MP-eBGP Multi-hop VPNv4** extremo a extremo."
        ),
        "key_concepts": (
            "• **BGP-LU (AFI 1 / SAFI 4):** Transporta los prefijos `/32` de las Loopbacks de los PEs junto con su etiqueta MPLS entre ASBRs, creando un LSP extremo a extremo.\n"
            "• **MP-eBGP Multi-hop entre RRs/PEs:** Las rutas de clientes (VPNv4) viajan directamente entre Route Reflectors de ambos AS sin sobrecargar la memoria de los ASBRs.\n"
            "• **Next-Hop Unchanged:** Los Route Reflectors deben mantener el Next-Hop original del PE remoto (`next-hop-unchanged`) para que el túnel LSP apunte al PE destino.\n"
            "• **Pila de 3 Etiquetas:** En el plano de datos puede observarse: `[Transporte LDP/SR] + [Etiqueta BGP-LU] + [Etiqueta Servicio VPN]`."
        ),
        "architecture": (
            "`PE-1` ↔ `RR-1` ===(MP-eBGP Multi-hop VPNv4)===> `RR-2` ↔ `PE-2`, soportado debajo por un túnel LSP "
            "continuo construido con `IGP/LDP` + `BGP-LU` en `ASBR-1 ↔ ASBR-2`."
        ),
        "control_vs_data": (
            "• **Plano de Control:** BGP-LU en los ASBRs para Loopbacks `/32` de PEs + MP-eBGP Multi-hop VPNv4 entre RRs/PEs.\n"
            "• **Plano de Datos:** Reenvío MPLS extremo a extremo con 3 etiquetas sin que los ASBRs conozcan ningún prefijo de cliente."
        ),
        "troubleshooting_strategy": (
            "1. Verificar que la Loopback `/32` del PE remoto exista en la RIB/LFIB vía BGP-LU.\n"
            "2. Confirmar que el LSP extremo a extremo responda a `ping mpls ipv4 <pe-remoto>/32`.\n"
            "3. Validar la sesión MP-eBGP Multi-hop (`ebgp-multihop`) y que `next-hop-unchanged` esté aplicado en los RRs."
        ),
        "configuration_basics": (
            "• Configurar `send-label` / `ipv4 labeled-unicast` entre ASBRs, redistribuir Loopbacks de PEs al BGP-LU y levantar MP-eBGP Multi-hop con `next-hop-unchanged` entre RRs."
        ),
    },
    "mpls_interas_opt_c": {
        "definition": (
            "Despliegue de **MPLS Inter-AS Option C** mediante BGP-LU en los ASBRs y sesiones MP-eBGP Multi-hop VPNv4 "
            "entre Route Reflectors o PEs para redes Carrier de gran escala."
        ),
        "key_concepts": (
            "• **Separación Total:** ASBRs solo conocen Loopbacks `/32` (BGP-LU); RRs/PEs manejan rutas VPNv4.\n"
            "• **Next-Hop-Unchanged:** Indispensable en RRs para conservar la dirección del PE remoto.\n"
            "• **Seguridad de Frontera:** Filtrar estrictamente qué Loopbacks `/32` se anuncian por BGP-LU."
        ),
        "architecture": "LSP extremo a extremo construido con BGP-LU en ASBRs + plano de control VPNv4 directo entre RRs.",
        "control_vs_data": "• **Control:** BGP-LU (SAFI 4) + MP-eBGP Multi-hop.\n• **Datos:** Pila de hasta 3 etiquetas MPLS.",
        "troubleshooting_strategy": "1. Validar BGP-LU y etiqueta de Loopback remota.\n2. Confirmar `next-hop-unchanged` en RRs.\n3. Probar `traceroute mpls`.",
        "configuration_basics": "• Activar `ipv4 labeled-unicast` en ASBRs y `ebgp-multihop` + `next-hop-unchanged` en RRs.",
    },
    "sr_mpls_tilfa_tshoot": {
        "definition": (
            "**Segment Routing MPLS (SR-MPLS, RFC 8660)** reemplaza LDP/RSVP-TE integrando la distribución de etiquetas "
            "directamente en el IGP (IS-IS / OSPF). **TI-LFA (Topology-Independent Loop-Free Alternate)** calcula rutas de "
            "respaldo pre-programadas en hardware que garantizan convergencia **<50 ms** ante cualquier falla de enlace o nodo."
        ),
        "key_concepts": (
            "• **SRGB (Segment Routing Global Block):** Rango global de etiquetas (por defecto `16000–23999`) que debe ser consistente en todos los nodos para que los Prefix-SIDs coincidan.\n"
            "• **Prefix-SID vs Adjacency-SID:** El Prefix-SID identifica globalmente un nodo/Loopback (índice + base SRGB); el Adjacency-SID identifica localmente un enlace específico.\n"
            "• **TI-LFA (P-Space & Q-Space):** Usa el algoritmo post-convergencia para insertar una pila mínima de etiquetas (Repair List) y desviar el tráfico sin bucles en <50 ms.\n"
            "• **PHP (Penultimate Hop Popping):** El penúltimo salto retira la etiqueta del Prefix-SID salvo que se configure Explicit-Null."
        ),
        "architecture": (
            "El IGP (IS-IS TLV 135/235 o OSPF Opaque LSAs) inunda SRGB y Prefix-SIDs; cada router programa tanto el camino "
            "primario como el camino de respaldo TI-LFA directamente en la FIB/LFIB de hardware."
        ),
        "control_vs_data": (
            "• **Plano de Control:** Extensiones SR en IS-IS/OSPF anunciando SRGB, Node-SID, Adj-SID y cálculo de Repair Lists TI-LFA.\n"
            "• **Plano de Datos:** Reenvío MPLS estándar usando la pila de etiquetas SR (Push/Swap/Pop) sin estado de señalización por túnel en el core."
        ),
        "troubleshooting_strategy": (
            "1. **Validar SRGB consistente:** Confirmar que todos los routers usen el mismo bloque `16000–23999`.\n"
            "2. **Verificar Prefix-SIDs y colisiones:** Revisar la base de datos SR del IGP para detectar SIDs duplicados o fuera de rango.\n"
            "3. **Confirmar cobertura TI-LFA:** Inspeccionar la RIB/CEF para verificar que existan rutas `repair` / `backup` activas antes de una falla."
        ),
        "configuration_basics": (
            "• Configurar `segment-routing mpls`, definir SRGB uniforme, asignar un `prefix-sid index` único en Loopback0 y habilitar `fast-reroute per-prefix ti-lfa` en IS-IS/OSPF."
        ),
    },
    "sr_mpls_tilfa": {
        "definition": (
            "Despliegue de **Segment Routing MPLS (SR-MPLS)** sobre IS-IS/OSPF con protección rápida **TI-LFA (<50 ms)** "
            "para eliminar LDP y simplificar el plano de transporte Service Provider."
        ),
        "key_concepts": (
            "• **SRGB Uniforme:** `16000–23999` en toda la red.\n"
            "• **Node-SID Único:** Índice único por router en Loopback0.\n"
            "• **TI-LFA Link & Node Protection:** Protección automática del 100% de topologías simétricas o asimétricas."
        ),
        "architecture": "Transporte MPLS sin LDP controlado íntegramente por IS-IS/OSPF con rutas de respaldo precalculadas en hardware.",
        "control_vs_data": "• **Control:** IS-IS/OSPF SR TLVs + cálculo TI-LFA.\n• **Datos:** LFIB MPLS con etiquetas SR y Repair List en FIB.",
        "troubleshooting_strategy": "1. Comprobar SRGB y Prefix-SID en IGP.\n2. Verificar `show isis fast-reroute` / `show route backup`.\n3. Probar `ping mpls ipv4`.",
        "configuration_basics": "• Habilitar SR-MPLS en el proceso IGP, asignar `prefix-sid` en Loopback0 y activar `ti-lfa` en interfaces core.",
    },
}

EXTRA_CONFIG_BASICS: Dict[str, str] = {
    "loop_troubleshooting": (
        "• Habilitar **RSTP/MSTP** con prioridad explícita en el Root Bridge, activar **BPDU Guard / Loop Guard / Root Guard**, "
        "configurar **Storm Control** en puertos de acceso y evitar redistribución mutua sin Route-Tags en L3."
    ),
    "subnet_31": (
        "• Configurar interfaces punto a punto con máscara `/31` (`255.255.255.254`) según **RFC 3021** en ambos extremos "
        "y declarar explícitamente `network point-to-point` en OSPF/IS-IS para evitar elecciones DR/BDR innecesarias."
    ),
    "vlan_qinq": (
        "• Configurar el puerto cliente en modo `dot1q-tunnel` (S-VLAN externa, EtherType `0x88a8` o `0x8100`), aumentar el "
        "**MTU físico en al menos +4 bytes** (ej. 1504–9216) y habilitar **L2PT** si se requiere tunelizar STP/CDP/LLDP del cliente."
    ),
}


# ==============================================================================
# 3. COMANDOS PROTOCOL-SPECIFIC ADICIONALES PARA DATACOM / SOPHOS / TELTONIKA
# ==============================================================================
EXTRA_PROTOCOL_VENDOR_CMDS: Dict[str, Dict[str, Dict[str, Any]]] = {
    "l2": {
        "datacom": {
            "tier1": ["show vlan brief", "show interface ethernet brief", "show spanning-tree brief"],
            "tier2": ["show mac-address-table", "show erps brief", "show lldp neighbors"],
            "tier3": ["show erps detail", "show spanning-tree detail", "show interface ethernet counters"],
            "arch": ["show running-config vlan", "show running-config spanning-tree"],
        },
        "sophos": {
            "tier1": ["console> show network interfaces", "console> show network vlan"],
            "tier2": ["console> show arp", "console> tcpdump \"vlan\""],
            "tier3": ["console> drop-packet-capture"],
            "arch": ["console> show running-config"],
        },
        "teltonika": {
            "tier1": ["ip link show", "bridge vlan show", "bridge fdb show"],
            "tier2": ["uci show network", "ethtool eth0"],
            "tier3": ["tcpdump -i br-lan -e -n"],
            "arch": ["cat /etc/config/network"],
        },
    },
    "nat_sec": {
        "datacom": {
            "tier1": ["show ip access-lists", "show ip route"],
            "tier2": ["show interface ethernet counters", "show logging"],
            "tier3": ["show running-config access-list"],
        },
        "sophos": {
            "tier1": ["console> show network interfaces", "console> system firewall-acceleration show"],
            "tier2": ["console> drop-packet-capture", "console> system ipsec_route show"],
            "tier3": ["console> tcpdump \"host <ip-privada>\"", "console> system diagnostics show subsystem-info"],
            "arch": ["console> show running-config"],
        },
        "teltonika": {
            "tier1": ["nft list ruleset", "ip route show"],
            "tier2": ["cat /proc/net/nf_conntrack | head -n 40", "uci show firewall"],
            "tier3": ["tcpdump -i any -n \"host <ip-privada>\"", "logread | grep -i firewall"],
            "arch": ["cat /etc/config/firewall"],
        },
    },
    "mpls_vpn": {
        "datacom": {
            "tier1": ["show mpls ldp neighbor", "show l2vpn", "show ip route"],
            "tier2": ["show mpls forwarding-table", "show l2vpn vpls", "show ip bgp vpnv4 all summary"],
            "tier3": ["show mpls ldp bindings", "show oam 802.3ah"],
            "arch": ["show running-config mpls", "show running-config l2vpn"],
        },
        "sophos": {
            "tier1": ["console> show routing-table", "console> system ipsec_route show"],
            "tier2": ["vtysh -c \"show ip bgp summary\"", "console> system diagnostics utilities route lookup <dest-ip>"],
            "tier3": ["console> tcpdump \"esp or udp port 4500 or tcp port 179\""],
            "arch": ["console> show running-config"],
        },
        "teltonika": {
            "tier1": ["ip route show", "ip xfrm state", "vtysh -c \"show ip route\""],
            "tier2": ["ipsec statusall", "vtysh -c \"show ip bgp summary\""],
            "tier3": ["tcpdump -i any -n \"esp or udp port 4500\"", "logread | grep -iE \"ipsec|frr\""],
            "arch": ["uci show ipsec", "cat /etc/frr/frr.conf"],
        },
    },
    "routing_gen": {
        "datacom": {
            "tier1": ["show ip route", "show interface ethernet brief", "show arp"],
            "tier2": ["show ip route summary", "show ip bgp summary", "show ip ospf neighbor"],
            "tier3": ["show logging", "show interface ethernet counters"],
            "arch": ["show running-config interface", "show running-config router"],
        },
        "sophos": {
            "tier1": ["console> show routing-table", "console> system route_precedence show"],
            "tier2": ["console> system diagnostics utilities route lookup <dest-ip>", "console> show arp"],
            "tier3": ["console> drop-packet-capture", "console> tcpdump -n"],
            "arch": ["console> show running-config"],
        },
        "teltonika": {
            "tier1": ["ip route show", "ip addr show", "ip neigh show"],
            "tier2": ["vtysh -c \"show ip route\"", "ip rule show"],
            "tier3": ["tcpdump -i any -n", "logread -f"],
            "arch": ["uci show network", "cat /etc/config/network"],
        },
    },
}


def apply_complete_vendor_and_concept_enrichment(kb: Dict[str, Any], tech_concepts: Dict[str, Any]) -> None:
    """Rellena comandos faltantes por vendor, especializa comandos genéricos y completa TECH_CONCEPTS."""
    # 1. Rellenar los 27 pares (tech, vendor) con comandos faltantes específicos
    for tech_key, steps_map in MISSING_VENDOR_STEP_CMDS.items():
        if tech_key not in kb:
            continue
        tech_steps = kb[tech_key].get("steps", {})
        for step_key, vendors_map in steps_map.items():
            if step_key not in tech_steps:
                continue
            step_cmds = tech_steps[step_key].setdefault("commands", {})
            for vendor, cmd_block in vendors_map.items():
                if not step_cmds.get(vendor):
                    step_cmds[vendor] = cmd_block

    # 2. Reemplazar bloques genéricos de VENDOR_CMDS para datacom/sophos/teltonika por bloques específicos del protocolo
    l2_techs = {"spanning_tree", "switch_l2", "vlan_qinq", "evc", "loop_troubleshooting"}
    nat_sec_techs = {"nat", "cgnat_exhaustion_tshoot", "cgnat_bpa", "seguridad", "aaa", "dhcp", "dmvpn", "sdwan"}
    mpls_techs = {"mpls", "l3vpn", "l2vpn", "evpn", "vxlan", "evpn_vxlan_tshoot", "sr_mpls_tilfa_tshoot", "sr_mpls_tilfa", "segment_routing", "mpls_interas_opt_b", "mpls_interas_opt_b_tshoot", "mpls_interas_opt_c", "mpls_interas_opt_c_tshoot", "ccc_interface_switch"}

    for tech_key, tech in kb.items():
        base = tech_key.replace("_config", "")
        if "bgp" in base or "ospf" in base or base in ("noc_operaciones",):
            continue
        bucket = "routing_gen"
        if base in l2_techs:
            bucket = "l2"
        elif base in nat_sec_techs:
            bucket = "nat_sec"
        elif base in mpls_techs:
            bucket = "mpls_vpn"

        for step_key, step in tech.get("steps", {}).items():
            cmds = step.get("commands", {})
            for v in ("datacom", "sophos", "teltonika"):
                raw = cmds.get(v)
                if isinstance(raw, dict):
                    t1 = raw.get("tier1", [])
                    # Detectar si todavía tiene el bloque genérico por defecto
                    is_generic = (
                        (v == "datacom" and "show interface ethernet brief" in t1 and "show vlan brief" in t1 and "show ip route" in t1)
                        or (v == "sophos" and "console> show network interfaces" in t1 and "console> system route_precedence show" in t1)
                        or (v == "teltonika" and "ip addr show" in t1 and "ip route show" in t1 and "ping -c 4 <dest-ip>" in t1)
                    )
                    if is_generic and v in EXTRA_PROTOCOL_VENDOR_CMDS[bucket]:
                        cmds[v] = EXTRA_PROTOCOL_VENDOR_CMDS[bucket][v]

    # 3. Completar TECH_CONCEPTS faltantes o placeholder
    for base, concept in ENRICHED_TECH_CONCEPTS.items():
        tech_concepts[base] = concept

    for base, cfg_basics in EXTRA_CONFIG_BASICS.items():
        if base in tech_concepts and not tech_concepts[base].get("configuration_basics"):
            tech_concepts[base]["configuration_basics"] = cfg_basics
