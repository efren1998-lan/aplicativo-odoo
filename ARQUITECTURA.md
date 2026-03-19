# Arquitectura y Estructura del Proyecto

## 📁 Estructura de Carpetas

```
c:\Users\efren\Desktop\APLICATIVO ODOO\
│
├── 📄 INICIO_RAPIDO.md                    ← EMPEZAR AQUÍ (5 minutos)
├── 📄 INSTALACION_ODOO.md                 ← Instalación de Odoo 17
├── 📄 README_MODULO.md                    ← Documentación completa
├── 📄 GUIA_IOT_INTEGRACION.md            ← Guía IoT y sensores
├── 📄 ARQUITECTURA.md                     ← Este archivo
├── 📄 requirements.txt                    ← Dependencias Python
├── 📄 install_module.py                   ← Script de instalación
│
└── addons/industrial_boiler_monitoring/   ← MÓDULO PRINCIPAL
    │
    ├── 📄 __manifest__.py                 ← Meta-información
    ├── 📄 __init__.py
    │
    ├── models/                            ← Modelos de datos
    │   ├── 📄 __init__.py
    │   ├── 📄 boiler.py                   ← Calderas
    │   ├── 📄 sensor.py                   ← Sensores
    │   ├── 📄 sensor_reading.py           ← Lecturas
    │   ├── 📄 alert.py                    ← Sistema de alertas
    │   ├── 📄 maintenance.py              ← Mantenimiento
    │   └── 📄 alert_config.py             ← Configuración alertas
    │
    ├── views/                             ← Vistas XML
    │   ├── 📄 boiler_views.xml            ← UI Calderas
    │   ├── 📄 sensor_views.xml            ← UI Sensores
    │   ├── 📄 sensor_reading_views.xml    ← UI Lecturas
    │   ├── 📄 alert_views.xml             ← UI Alertas
    │   ├── 📄 maintenance_views.xml       ← UI Mantenimiento
    │   └── 📄 menu_views.xml              ← Menú principal
    │
    ├── security/                          ← Seguridad
    │   ├── 📄 ir.model.access.csv         ← Acceso a modelos
    │   └── 📄 security.xml                ← Reglas de seguridad
    │
    ├── data/                              ← Datos iniciales
    │   ├── 📄 alert_config_data.xml       ← Config. de alertas
    │   └── 📄 sensor_types_data.xml       ← Tipos de sensores
    │
    ├── reports/                           ← Reportes PDF
    │   ├── 📄 boiler_report_templates.xml
    │   └── 📄 sensor_reading_report_templates.xml
    │
    └── static/                            ← Recursos estáticos
        └── description/
            └── 🖼️ icon.png                ← Icono del módulo
```

---

## 🏗️ Arquitectura de Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                    INTERFAZ DE USUARIO                      │
│                     (Vistas XML)                            │
│  ┌──────────┬────────────┬───────────┬────────────────┐    │
│  │ Calderas │ Sensores   │ Lecturas  │ Alertas        │    │
│  └──────────┴────────────┴───────────┴────────────────┘    │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                      CAPA DE MODELOS                        │
│  Boiler Model  │ Sensor Model  │ Reading Model  │ Alert ... │
│  (Datos)       │ (Dispositivos)│ (Mediciones)  │ (Eventos) │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                    BASE DE DATOS                            │
│  ┌───────────────────────────────────────────────┐          │
│  │  PostgreSQL - ODOO DB                         │          │
│  │  - boiler_boiler (Calderas)                   │          │
│  │  - boiler_sensor (Sensores)                   │          │
│  │  - boiler_sensor_reading (Lecturas)           │          │
│  │  - boiler_alert (Alertas)                     │          │
│  │  - boiler_maintenance (Mantenimiento)         │          │
│  └───────────────────────────────────────────────┘          │
└──────────────────────────┬──────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
   ┌────────────┐  ┌────────────┐   ┌──────────────┐
   │ Email      │  │ SMS        │   │ Notif Push   │
   │ (SMTP)     │  │ (Proveedor)│   │ (WebSocket)  │
   └────────────┘  └────────────┘   └──────────────┘
```

### Flujo de Datos IoT

```
SENSORES FÍSICOS
      │
      │ (MQTT/HTTP API)
      │
      ▼
   BROKER
   (MQTT, HTTP)
      │
      │ 
      ▼
ODOO API
   │
   ├─────────────────────────┐
   │                         │
   ▼                         ▼
Guardar Lectura      Verificar Alertas
   │                         │
   ▼                         ▼
BD - sensor_reading    Crear Alert si
   │                    necesario
   │                         │
   ▼                         ▼
Detectar Anomalías    Notificar Usuario
   │                    (Email/SMS)
   │
   ▼
Mostrar en Dashboard
```

---

## 🗄️ Modelos de Datos

### 1. Boiler (Caldera)
```python
Model: boiler.boiler
Campos principales:
  - name: str          # Nombre de la caldera
  - code: str          # Código único
  - state: selection   # idle, running, maintenance, alarm, stopped
  - temperature: float # Temperatura actual (calculado)
  - pressure: float    # Presión actual (calculado)
  - max_temperature: float
  - max_pressure: float
  - sensor_ids: one2many → boiler.sensor
  - alert_ids: one2many → boiler.alert
  - maintenance_ids: one2many → boiler.maintenance
```

### 2. Sensor
```python
Model: boiler.sensor
Campos principales:
  - name: str
  - code: str (único)
  - boiler_id: many2one → boiler.boiler
  - sensor_type: selection
    (temperature, pressure, flow_rate, fuel_consumption, etc.)
  - communication_protocol: mqtt, http, modbus, serial, api
  - topic: str         # Para MQTT
  - api_key: str       # Para HTTP/API (encriptado)
  - state: active, inactive, error, maintenance
  - reading_ids: one2many → boiler.sensor.reading
```

### 3. Sensor Reading (Lectura)
```python
Model: boiler.sensor.reading
Campos principales:
  - sensor_id: many2one → boiler.sensor
  - boiler_id: many2one → boiler.boiler (calculado)
  - value: float       # Valor de lectura
  - reading_datetime: datetime
  - is_valid: boolean
  - is_outlier: boolean (detecta anomalías)
  - triggered_alert: boolean
  - source: manual, automatic, api, imported
```

### 4. Alert (Alerta)
```python
Model: boiler.alert
Campos principales:
  - boiler_id: many2one
  - sensor_reading_id: many2one
  - alert_type: selection
    (temperature_high, pressure_high, sensor_error, etc.)
  - severity: low, medium, high, critical
  - state: new, acknowledged, resolved, dismissed
  - description: text
  - assigned_to_id: many2one → res.users
  - action_taken: text
```

### 5. Maintenance (Mantenimiento)
```python
Model: boiler.maintenance
Campos principales:
  - boiler_id: many2one
  - maintenance_type: preventive, corrective, predictive
  - scheduled_date: date
  - state: pending, scheduled, in_progress, completed
  - assigned_technician_id: many2one
  - estimated_cost, actual_cost: float
  - material_ids: one2many → boiler.maintenance.material
```

---

## 🔐 Seguridad

### Grupos de Usuarios

```
┌─ group_boiler_user
│  │ Permisos:
│  ├─ Ver calderas, sensores (Lectura)
│  ├─ Crear/editar lecturas
│  ├─ Reconocer alertas
│  └─ NO eliminar registros
│
└─ group_boiler_manager (incluye permisos de user)
   │ Permisos adicionales:
   ├─ Crear/editar/eliminar calderas
   ├─ Configurar sensores
   ├─ Configurar alertas
   └─ Gestionar mantenimiento
```

### Control a Nivel de Registro

- Solo administrador puede eliminar calderas
- Usuarios solo lectura del archivo histórico
- Las alertas se pueden resolver por el usuario asignado

---

## 📊 API REST Disponible

```
POST   /api/sensor/readings
GET    /api/sensor/<id>/latest
GET    /api/boiler/<id>/analytics
GET    /api/alerts/<id>/timeline
```

Ver `GUIA_IOT_INTEGRACION.md` para detalles.

---

## ⚙️ Tareas Programadas (Cron Jobs)

```
CADA 5 MINUTOS:
  └─ Verificar nuevas lecturas
     └─ Crear alertas si necesario
     └─ Detectar anomalías

CADA DÍA:
  └─ Verificar mantenimientos vencidos
     └─ Crear actividades para técnicos

CADA SEMANA:
  └─ Limpiar alertas antiguas resueltas
     └─ Generar reportes automáticos
```

---

## 🔄 Flujo de Creación de Alerta

```
1. Nueva lectura llega (sensor)
                │
                ▼
2. ¿Está fuera de límites?
   ├─ No → Fin (sin alerta)
   └─ Sí → Siguiente
                │
                ▼
3. Crear registro de Alert
   - state: 'new'
   - severity: según valores
                │
                ▼
4. ¿Es crítica?
   ├─ Sí → Enviar notificaciones inmediatas
   │        (Email, SMS, Push)
   │        Crear actividad para usuarios
   │
   └─ No → Registrar sin notificación inmediata
                │
                ▼
5. Usuario ve alerta en:
   - Dashboard
   - Menú Alertas
   - Email de notificación
                │
                ▼
6. Usuario actions:
   ├─ Reconocer (acknowledge)
   ├─ Resolver
   ├─ Crear mantenimiento
   └─ Descartar (falsa alarma)
```

---

## 🛠️ Personalización

### Añadir nuevo campo a Boiler

`models/boiler.py`:
```python
class Boiler(models.Model):
    _name = 'boiler.boiler'
    
    nuevo_campo = fields.Char('Mi nuevo campo')
```

`views/boiler_views.xml`:
```xml
<field name="nuevo_campo"/>
```

### Crear nuevo tipo de alerta

1. Editar `models/alert.py` - campo `alert_type`
2. Editar `models/sensor_reading.py` - función `_check_and_create_alert()`
3. Editar etiqueta alert en vistas

---

## 📈 Escalabilidad

**Para 100+ calderas considerar:**
- Índices en BD para lecturas
- Archivar datos antiguos
- Base de datos separada para histórico
- Caché Redis para lecturas frecuentes
- Procesamiento asincrónico con Celery

---

**Documento actualizado**: Marzo 2024
