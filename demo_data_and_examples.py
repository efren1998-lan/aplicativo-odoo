#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de demostración: Crear y simular datos de calderas
También sirve como ejemplo de integración con API de Odoo
"""

import sys
import json
from datetime import datetime, timedelta

def print_banner():
    """Mostrar banner"""
    print("""
╔════════════════════════════════════════════════════════════╗
║     DEMO: Sistema de Monitoreo de Calderas Industriales    ║
║                    Para Odoo 17                            ║
╚════════════════════════════════════════════════════════════╝
    """)

def create_sample_data():
    """Crear datos de ejemplo para demostración"""
    
    print("\\n📊 DATOS DE EJEMPLO PARA CREAR EN ODOO:")
    print("="*60)
    
    # Datos de calderas
    boilers = [
        {
            'name': 'Caldera Principal Planta 1',
            'code': 'CAL_001',
            'manufacturer': 'BOSCH',
            'model': 'UL-S 1000',
            'serial': 'BS-2022-001',
            'max_temp': 160,
            'max_pressure': 10,
            'capacity': 5000,
            'fuel_type': 'gas',
        },
        {
            'name': 'Caldera Secundaria Planta 2',
            'code': 'CAL_002',
            'manufacturer': 'VIESSMANN',
            'model': 'Vitorondens 200-T',
            'serial': 'VS-2023-001',
            'max_temp': 150,
            'max_pressure': 8,
            'capacity': 3000,
            'fuel_type': 'diesel',
        },
        {
            'name': 'Caldera Respaldo',
            'code': 'CAL_003',
            'manufacturer': 'BAXI',
            'model': 'LUNA3 Aqua',
            'serial': 'BX-2023-001',
            'max_temp': 140,
            'max_pressure': 9,
            'capacity': 2500,
            'fuel_type': 'gas',
        }
    ]
    
    print("\\n1️⃣  CALDERAS A CREAR:")
    print("-" * 60)
    for boiler in boilers:
        print(f"\\n   {boiler['code']}: {boiler['name']}")
        print(f"   ├─ Fabricante: {boiler['manufacturer']} {boiler['model']}")
        print(f"   ├─ Capacidad: {boiler['capacity']} L")
        print(f"   ├─ Temp Máx: {boiler['max_temp']}°C")
        print(f"   └─ Presión Máx: {boiler['max_pressure']} bar")
    
    # Sensores
    sensors = [
        {'name': 'Sensor Temp Caldera 1', 'code': 'TEMP_001', 'type': 'temperature', 'boiler': 'CAL_001'},
        {'name': 'Sensor Presión Caldera 1', 'code': 'PRES_001', 'type': 'pressure', 'boiler': 'CAL_001'},
        {'name': 'Sensor Flujo Caldera 1', 'code': 'FLOW_001', 'type': 'flow_rate', 'boiler': 'CAL_001'},
        
        {'name': 'Sensor Temp Caldera 2', 'code': 'TEMP_002', 'type': 'temperature', 'boiler': 'CAL_002'},
        {'name': 'Sensor Presión Caldera 2', 'code': 'PRES_002', 'type': 'pressure', 'boiler': 'CAL_002'},
        
        {'name': 'Sensor Temp Caldera 3', 'code': 'TEMP_003', 'type': 'temperature', 'boiler': 'CAL_003'},
        {'name': 'Sensor Presión Caldera 3', 'code': 'PRES_003', 'type': 'pressure', 'boiler': 'CAL_003'},
    ]
    
    print("\\n2️⃣  SENSORES A CREAR:")
    print("-" * 60)
    for sensor in sensors:
        print(f"   {sensor['code']}: {sensor['name']} ({sensor['type']}) → {sensor['boiler']}")
    
    # Configuración de alertas
    print("\\n3️⃣  CONFIGURACIÓN DE ALERTAS (Por Defecto):")
    print("-" * 60)
    print("""
   Temperatura:
   ├─ Máxima Alerta: 140°C
   └─ Mínima Alerta: 45°C
   
   Presión:
   ├─ Máxima Alerta: 9 bar
   └─ Mínima Alerta: 2 bar
   
   Anomalías:
   └─ Umbral: 20% variación
   """)
    
    # Datos de lectura simulados
    readings = [
        {'sensor': 'TEMP_001', 'value': 95.5, 'timestamp': '-30min', 'status': '✅ Normal'},
        {'sensor': 'PRES_001', 'value': 7.2, 'timestamp': '-30min', 'status': '✅ Normal'},
        {'sensor': 'TEMP_001', 'value': 98.3, 'timestamp': '-15min', 'status': '✅ Normal'},
        {'sensor': 'PRES_001', 'value': 7.5, 'timestamp': '-15min', 'status': '✅ Normal'},
        {'sensor': 'TEMP_002', 'value': 142.0, 'timestamp': 'Ahora', 'status': '⚠️  CRÍTICO - Arriba de 140°C'},
        {'sensor': 'PRES_002', 'value': 9.2, 'timestamp': 'Ahora', 'status': '⚠️  CRÍTICO - Arriba de 9 bar'},
    ]
    
    print("\\n4️⃣  LECTURAS SIMULADAS (Para Testing):")
    print("-" * 60)
    for reading in readings:
        print(f"   {reading['sensor']} = {reading['value']} @ {reading['timestamp']}")
        print(f"   └─ {reading['status']}")
    
    # Mantenimiento
    print("\\n5️⃣  MANTENIMIENTO PROGRAMADO:")
    print("-" * 60)
    print("""
   Caldera 001:
   ├─ Tipo: Preventivo
   ├─ Fecha: 2024-04-15
   └─ Duración: 8h
   
   Caldera 002:
   ├─ Tipo: Preventivo  
   ├─ Fecha: 2024-04-20
   └─ Duración: 6h
   
   Caldera 003:
   ├─ Tipo: Correctivo (Desde Alerta)
   ├─ Fecha: Inmediata
   └─ Duración: Pendiente
   """)

def print_instructions():
    """Mostrar instrucciones de uso"""
    print("\\n" + "="*60)
    print("📝 INSTRUCCIONES PARA CREAR DATOS EN ODOO:")
    print("="*60)
    
    print("""
1. Acceder a Odoo en http://localhost:8069
   Usuario: admin
   Contraseña: admin

2. Ir a Calderas Industriales > Calderas

3. Crear las 3 calderas usando datos superiores
   - Hacer clic en "Crear"
   - Rellenar campos
   - Guardar

4. Para cada caldera, añadir sensores:
   - En la caldera, pestaña "Sensores"
   - Añadir línea con datos del sensor
   - Guardar

5. Configurar alertas en:
   Calderas Industriales > Configuración > Configuración de Alertas
   - Si no existe, crear una nueva
   - Rellenar umbrales (ver arriba)

6. Crear lecturas de sensores:
   Calderas Industriales > Lecturas de Sensores
   - Crear lectura
   - Seleccionar sensor de CAL_002 temperatura
   - Valor: 142.0 (esto disparará alerta)
   - Guardar
   
   → Se creará automáticamente una ALERTA CRÍTICA

7. Ver resultados en:
   - Alertas: Calderas Industriales > Alertas
   - Dashboard: Calderas Industriales > (menú principal)
   """)

def print_api_examples():
    """Mostrar ejemplos de API"""
    print("\\n" + "="*60)
    print("🔌 EJEMPLOS DE API REST (Para Integración):")
    print("="*60)
    
    print("""
1. Crear lectura de sensor vía HTTP:

   curl -X POST http://localhost:8069/api/sensor/readings \\
     -H "Authorization: Bearer YOUR_API_KEY" \\
     -H "Content-Type: application/json" \\
     -d '{
       "sensor_id": "TEMP_001",
       "boiler_code": "CAL_001",
       "value": 95.5,
       "timestamp": "2024-03-05T10:30:00"
     }'

2. Publicar en MQTT:

   mosquitto_pub -h localhost -p 1883 \\
     -t "calderas/cal_001/temperatura" \\
     -m '{"value": 95.5, "timestamp": "2024-03-05T10:30:00"}'

3. Script Python (ver test_mqtt.py):

   python test_mqtt.py
    """)

def print_next_steps():
    """Mostrar próximos pasos"""
    print("\\n" + "="*60)
    print("🚀 PRÓXIMOS PASOS:")
    print("="*60)
    
    print("""
1. ✅ AHORA:
   └─ Seguir instrucciones de "CREAR DATOS EN ODOO" arriba

2. 📊 DESPUÉS (5-10 minutos):
   ├─ Ver calderas en dashboard
   ├─ Ver alertas generadas
   └─ Crear mantenimiento

3. 🔗 INTEGRACIÓN (30-60 minutos):
   ├─ Instalar Mosquitto (para MQTT)
   ├─ Ejecutar test_mqtt.py
   └─ Ver datos llegando automáticamente

4. 📈 ANÁLISIS AVANZADO:
   ├─ Generar reportes
   ├─ Analizar tendencias
   └─ Configurar alertas automáticas

5. 🛠️ PRODUCCIÓN:
   ├─ Conectar sensores reales
   ├─ Configurar notificaciones por email
   └─ Integrar con otros sistemas
    """)

def create_mqtt_test_script():
    """Crear script de test MQTT"""
    script = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para simular envío de datos de sensores vía MQTT
Requisito: pip install paho-mqtt
"""

import paho.mqtt.client as mqtt
import json
import time
import random
from datetime import datetime
import sys

# Configuración MQTT
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPICS = [
    "calderas/cal_001/temperatura",
    "calderas/cal_001/presion",
    "calderas/cal_002/temperatura",
    "calderas/cal_002/presion",
]

# Variables de simulación
TEMP_RANGE = [(80, 100), (85, 105), (75, 95)]  # Por caldera
PRESSURE_RANGE = [(6, 8), (7, 9.5), (6.5, 8.5)]

def on_connect(client, userdata, flags, rc):
    """Callback cuando se conecta"""
    if rc == 0:
        print("✅ Conectado a MQTT broker")
    else:
        print(f"❌ Error de conexión: {rc}")
        sys.exit(1)

def on_publish(client, userdata, mid):
    """Callback cuando se publica"""
    print(f"📤 Mensaje publicado")

def simulate_and_send():
    """Simular y enviar datos"""
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_publish = on_publish
    
    try:
        print(f"🔌 Conectando a {MQTT_BROKER}:{MQTT_PORT}...")
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        client.loop_start()
        
        print("📊 Iniciando simulación (presiona Ctrl+C para detener)...\\n")
        
        iteration = 0
        while True:
            iteration += 1
            
            # Caldera 1 - Temperatura Normal
            if iteration % 2 == 0:
                temp1 = random.uniform(80, 100)
                msg = {
                    "sensor_id": "TEMP_001",
                    "boiler_code": "CAL_001",
                    "value": round(temp1, 2),
                    "timestamp": datetime.now().isoformat()
                }
                client.publish("calderas/cal_001/temperatura", json.dumps(msg))
                print(f"  CAL_001 Temp: {msg['value']:.2f}°C ✅")
                
                pres1 = random.uniform(6, 8)
                msg = {
                    "sensor_id": "PRES_001",
                    "boiler_code": "CAL_001",
                    "value": round(pres1, 2),
                    "timestamp": datetime.now().isoformat()
                }
                client.publish("calderas/cal_001/presion", json.dumps(msg))
                print(f"  CAL_001 Pres: {msg['value']:.2f} bar ✅")
            
            # Caldera 2 - Simulando problema
            if iteration % 3 == 0:
                # Aumentar gradualmente temperatura (hacia alerta)
                base_temp = 85 + (iteration % 20)  # Aumenta con cada iteración
                temp2 = min(143, base_temp)  # Limitar a crítico
                
                msg = {
                    "sensor_id": "TEMP_002",
                    "boiler_code": "CAL_002",
                    "value": round(temp2, 2),
                    "timestamp": datetime.now().isoformat()
                }
                client.publish("calderas/cal_002/temperatura", json.dumps(msg))
                
                status = "🔴 CRÍTICO" if temp2 > 140 else "✅"
                print(f"  CAL_002 Temp: {msg['value']:.2f}°C {status}")
                
                pres2 = random.uniform(8, 9.5)
                msg = {
                    "sensor_id": "PRES_002",
                    "boiler_code": "CAL_002",
                    "value": round(pres2, 2),
                    "timestamp": datetime.now().isoformat()
                }
                client.publish("calderas/cal_002/presion", json.dumps(msg))
                print(f"  CAL_002 Pres: {msg['value']:.2f} bar ✅")
            
            print(f"  [{iteration}] Enviado a las {datetime.now().strftime('%H:%M:%S')}")
            print()
            
            time.sleep(30)  # Cada 30 segundos
    
    except KeyboardInterrupt:
        print("\\n\\n⏹️  Detenido por usuario")
    
    except ConnectionRefusedError:
        print("\\n❌ Error: No se puede conectar a MQTT broker")
        print("   ¿Está Mosquitto corriendo? Instala con: choco install mosquitto")
        sys.exit(1)
    
    finally:
        client.loop_stop()
        client.disconnect()
        print("✅ Desconectado")

if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════╗
║    Simulador MQTT - Calderas Industriales  ║
╚════════════════════════════════════════════╝
    """)
    
    print("Requisitos:")
    print("  1. Mosquitto instalado: choco install mosquitto")
    print("  2. Servidor MQTT corriendo: mosquitto -v")
    print("  3. Odoo con módulo instalado")
    print("\\nEste script simulará:")
    print("  - CAL_001: Operación normal")
    print("  - CAL_002: Aumento gradual de temperatura hasta CRÍTICO")
    print("\\n" + "-"*44)
    
    simulate_and_send()
'''
    
    with open('test_mqtt.py', 'w') as f:
        f.write(script)
    
    print("\\n✅ Script test_mqtt.py creado")
    print("   Ejecutar con: python test_mqtt.py")

def main():
    """Función principal"""
    print_banner()
    
    # Mostrar datos de ejemplo
    create_sample_data()
    
    # Instrucciones
    print_instructions()
    
    # Ejemplos API
    print_api_examples()
    
    # Próximos pasos
    print_next_steps()
    
    # Crear script test
    print("\\n" + "="*60)
    print("⚙️  CREAR SCRIPT DE PRUEBA")
    print("="*60)
    create_mqtt_test_script()
    
    print("""
    
╔════════════════════════════════════════════════════════════╗
║                ¡LISTO PARA COMENZAR!                      ║
╠════════════════════════════════════════════════════════════╣
║  1. Ir a http://localhost:8069                            ║
║  2. Crear calderas con datos del paso 1 anterior          ║
║  3. Crear sensores con datos del paso 2                   ║
║  4. Crear lectura TEMP_002 = 142°C (dispara alerta)      ║
║  5. Ver alertas en Calderas Industriales > Alertas        ║
║  6. Ejecutar python test_mqtt.py para envío automático    ║
╚════════════════════════════════════════════════════════════╝
    """)

if __name__ == "__main__":
    main()
