#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Índice de Documentación - Sistema de Monitoreo de Calderas
Guía visual y navegable para toda la documentación
"""

INDEX = {
    "📚 DOCUMENTACIÓN COMPLETA": {
        "🚀 INICIO RÁPIDO (5-10 minutos)": {
            "archivo": "INICIO_RAPIDO.md",
            "descripción": "Guía paso a paso para instalar y usar el sistema",
            "incluye": [
                "Instalación de dependencias",
                "Instalación de Odoo 17",
                "Creación de primer ejemplo",
                "Solución rápida de problemas"
            ]
        },
        
        "💾 INSTALACIÓN DE ODOO": {
            "archivo": "INSTALACION_ODOO.md",
            "descripción": "Guía completa de instalación de Odoo 17",
            "incluye": [
                "Instalación de PostgreSQL",
                "Instalación de Odoo 17",
                "Configuración de conexión BD",
                "Primeros pasos en Odoo"
            ]
        },
        
        "📖 README DEL MÓDULO": {
            "archivo": "README_MODULO.md",
            "descripción": "Documentación completa del módulo",
            "incluye": [
                "Descripción general",
                "Estructura del módulo",
                "Configuración de calderas y sensores",
                "Sistema de alertas",
                "Reportes disponibles",
                "Seguridad y permisos",
                "Tareas programadas",
                "Personalización"
            ]
        },
        
        "🏗 ARQUITECTURA DEL SISTEMA": {
            "archivo": "ARQUITECTURA.md",
            "descripción": "Descripción técnica de la arquitectura",
            "incluye": [
                "Estructura de carpetas",
                "Mapeo de capas",
                "Modelos de datos detallados",
                "Flujos de datos",
                "Sistema de seguridad",
                "API disponible"
            ]
        },
        
        "🔗 GUÍA DE INTEGRACIÓN IoT": {
            "archivo": "GUIA_IOT_INTEGRACION.md",
            "descripción": "Guía para integrar sensores y dispositivos",
            "incluye": [
                "Configuración de MQTT",
                "Integración con Arduino",
                "MQTT sobre Modbus RTU",
                "Configuración con Node-RED",
                "Ejemplos de código",
                "Credenciales seguras",
                "WebSocket en tiempo real"
            ]
        }
    },
    
    "🛠 SCRIPTS Y HERRAMIENTAS": {
        "install_module.py": {
            "descripción": "Script de instalación automática",
            "uso": "python install_module.py",
            "instala": [
                "Dependencias Python",
                "Estructura de directorios",
                "Configuración de ejemplo",
                "Requirements.txt"
            ]
        },
        
        "demo_data_and_examples.py": {
            "descripción": "Script de demostración con datos de ejemplo",
            "uso": "python demo_data_and_examples.py",
            "genera": [
                "Datos de 3 calderas de ejemplo",
                "Datos de 7 sensores",
                "Configuración de alertas",
                "Script test_mqtt.py"
            ]
        },
        
        "test_mqtt.py": {
            "descripción": "Simulador MQTT de sensores",
            "uso": "python test_mqtt.py",
            "simula": [
                "Datos de temperatura",
                "Datos de presión",
                "Condición crítica",
                "Flujo continuo de datos"
            ]
        },
        
        "requirements.txt": {
            "descripción": "Dependencias Python necesarias",
            "paquetes": [
                "requests",
                "paho-mqtt",
                "pymodbus",
                "python-dateutil",
                "pytz"
            ]
        }
    },
    
    "📦 ESTRUCTURA DEL MÓDULO": {
        "models/": {
            "boiler.py": "Modelo de calderas industriales",
            "sensor.py": "Modelo de sensores IoT",
            "sensor_reading.py": "Lecturas y mediciones de sensores",
            "alert.py": "Sistema de alertas",
            "maintenance.py": "Gestión de mantenimiento",
            "alert_config.py": "Configuración de alertas"
        },
        
        "views/": {
            "boiler_views.xml": "Interfaz para calderas (Tree, Form, Search)",
            "sensor_views.xml": "Interfaz de sensores",
            "sensor_reading_views.xml": "Interfaz de lecturas",
            "alert_views.xml": "Interfaz de alertas",
            "maintenance_views.xml": "Interfaz de mantenimiento",
            "menu_views.xml": "Menú principal del módulo"
        },
        
        "security/": {
            "ir.model.access.csv": "Control de acceso a modelos",
            "security.xml": "Grupos de usuarios y reglas"
        },
        
        "reports/": {
            "boiler_report_templates.xml": "Reporte PDF de calderas",
            "sensor_reading_report_templates.xml": "Reporte de lecturas"
        }
    },
    
    "🎯 GUÍAS DE TAREA": {
        "Crear primera caldera": {
            "archivo": "INICIO_RAPIDO.md",
            "sección": "5️⃣ Primer Uso",
            "pasos": 4
        },
        
        "Integrar sensores MQTT": {
            "archivo": "GUIA_IOT_INTEGRACION.md",
            "sección": "Configuración de Dispositivos IoT",
            "pasos": 5
        },
        
        "Configurar alertas automáticas": {
            "archivo": "README_MODULO.md",
            "sección": "🔧 Configuración",
            "pasos": 3
        },
        
        "Crear reportes": {
            "archivo": "README_MODULO.md",
            "sección": "📊 Reportes",
            "pasos": 2
        },
        
        "Personalizar el módulo": {
            "archivo": "ARQUITECTURA.md",
            "sección": "🛠️ Personalización",
            "pasos": "variable"
        }
    }
}

def print_menu():
    """Mostrar menú interactivo"""
    print("""
╔════════════════════════════════════════════════════════════╗
║        ÍNDICE DE DOCUMENTACIÓN - CALDERAS INDUSTRIALES     ║
╚════════════════════════════════════════════════════════════╝

📚 DOCUMENTACIÓN PRINCIPAL:

  1. 🚀 INICIO_RAPIDO.md
     └─ 5-10 minutos para empezar (RECOMENDADO)
     
  2. 💾 INSTALACION_ODOO.md
     └─ Instalación completa de Odoo 17
     
  3. 📖 README_MODULO.md
     └─ Documentación técnica detallada
     
  4. 🏗 ARQUITECTURA.md
     └─ Descripción de la arquitectura del sistema
     
  5. 🔗 GUIA_IOT_INTEGRACION.md
     └─ Integración con dispositivos IoT

🛠 SCRIPTS EJECUTABLES:

  6. 📥 install_module.py
     └─ Instalador automatizado
     
  7. 📊 demo_data_and_examples.py
     └─ Generador de datos de demostración
     
  8. 📤 test_mqtt.py (generado por demo_data_and_examples.py)
     └─ Simulador de sensores MQTT

📝 ARCHIVOS DE CONFIGURACIÓN:

  9. requirements.txt
     └─ Dependencias Python
     
 10. config.example.ini (generado por install_module.py)
     └─ Configuración de ejemplo

════════════════════════════════════════════════════════════

✨ FLUJO RECOMENDADO:

  1️⃣  Lee INICIO_RAPIDO.md (5 min)
  2️⃣  Ejecuta install_module.py (1 min)
  3️⃣  Instala Odoo según INSTALACION_ODOO.md (30-60 min)
  4️⃣  Instala módulo en Odoo (2 min)
  5️⃣  Ejecuta demo_data_and_examples.py (1 min)
  6️⃣  Sigue instrucciones para crear datos (5 min)
  7️⃣  Ejecuta test_mqtt.py para datos en tiempo real (continuo)
  8️⃣  Lee README_MODULO.md para funcionalidades completas
  9️⃣  Lee ARQUITECTURA.md para personalización
  🔟  Lee GUIA_IOT_INTEGRACION.md para IoT avanzado

════════════════════════════════════════════════════════════

🎯 ATAJOS POR OBJETIVO:

  ¿Quiero usar el sistema rápido?
  └─ Lee: INICIO_RAPIDO.md

  ¿Tengo sensores nuevos que conectar?
  └─ Lee: GUIA_IOT_INTEGRACION.md

  ¿Necesito entender la arquitectura?
  └─ Lee: ARQUITECTURA.md

  ¿Quiero personalizar el módulo?
  └─ Lee: ARQUITECTURA.md → Sección "🛠️ Personalización"

  ¿Tengo problemas?
  └─ Busca en: README_MODULO.md → Sección "Solución de problemas"

════════════════════════════════════════════════════════════

📞 MÁS INFORMACIÓN:

  - Odoo Docs: https://www.odoo.com/documentation/17.0/
  - MQTT: https://mosquitto.org/
  - PostgreSQL: https://www.postgresql.org/
  - Python: https://www.python.org/

════════════════════════════════════════════════════════════
    """)

def show_quick_reference():
    """Mostrar referencia rápida"""
    print("""
⚡ REFERENCIA RÁPIDA:

VARIABLES CLAVE:
  - Calderas: Unidades de monitoreo principales
  - Sensores: Dispositivos que capturan datos (Temp, Presión, etc.)
  - Lecturas: Mediciones individuales de un sensor en un momento
  - Alertas: Eventos disparados cuando lecturas exceden límites
  - Mantenimiento: Tareas de servicio preventivo/correctivo

PUERTOS Y URLs:
  - Odoo: http://localhost:8069
  - MQTT Broker: localhost:1883
  - PostgreSQL: localhost:5432
  - Admin User: admin / admin

ARCHIVOS IMPORTANTES:
  - Config Odoo: odoo.conf
  - Models: addons/industrial_boiler_monitoring/models/
  - Vistas: addons/industrial_boiler_monitoring/views/
  - Logs: C:\\Odoo17\\logs\\odoo.log

COMANDOS ÚTILES:
  # Iniciar Odoo
  cd C:\\Odoo17
  .\\venv\\Scripts\\Activate.ps1
  python -m odoo -c odoo.conf -d odoo17

  # Instalar Mosquitto y probar MQTT
  choco install mosquitto
  mosquitto -v
  
  # Ver datos en tiempo real
  mosquitto_sub -h localhost -t "calderas/#"

════════════════════════════════════════════════════════════
    """)

def print_error_quick_fix():
    """Solución rápida de errores comunes"""
    print("""
🔧 SOLUCIÓN RÁPIDA DE ERRORES:

Error: "Módulo no aparece"
→ Solución: Ir a Aplicaciones > Actualizar lista > Buscar > Instalar

Error: "Base de datos no existe"  
→ Solución: Crear con:
   $env:PGPASSWORD = "PASSWORD"
   psql -U postgres -c "CREATE DATABASE odoo17"

Error: "Puerto 8069 en uso"
→ Solución: Cambiar en odoo.conf: http_port = 8070

Error: "MQTT no conecta"
→ Solución: Instalar Mosquitto:
   choco install mosquitto
   mosquitto -v (en otra terminal)

Error: "Sensor no envía datos"
→ Solución: 
  1. Ver logs: tail -f C:\\Odoo17\\logs\\odoo.log
  2. Probar conexión en sensor > botón "Probar Conexión"
  3. Crear lectura manual para test

════════════════════════════════════════════════════════════
    """)

def main():
    """Función principal"""
    print_menu()
    print_quick_reference()
    print_error_quick_fix()
    
    print("""
✅ ¡ESTÁ TODO LISTO!

1. Lee INICIO_RAPIDO.md (muy importante)
2. Sigue los pasos paso a paso
3. Si tienes dudas, consulta la documentación correspondiente

¡Gracias por usar el Sistema de Monitoreo de Calderas Industriales! 🎉
    """)

if __name__ == "__main__":
    main()
