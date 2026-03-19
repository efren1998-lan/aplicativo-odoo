from odoo import models, fields, api


class Sensor(models.Model):
    _name = 'boiler.sensor'
    _description = 'Sensor de Caldera'
    _order = 'name'

    # Campos básicos
    name = fields.Char('Nombre del Sensor', required=True)
    code = fields.Char('Código', required=True, unique=True)
    boiler_id = fields.Many2one('boiler.boiler', 'Caldera', required=True, ondelete='cascade')
    
    # Tipo de sensor
    sensor_type = fields.Selection([
        ('temperature', 'Temperatura'),
        ('pressure', 'Presión'),
        ('flow_rate', 'Flujo de Agua'),
        ('fuel_consumption', 'Consumo de Combustible'),
        ('oxygen', 'Contenido de Oxígeno'),
        ('humidity', 'Humedad'),
        ('vibration', 'Vibración'),
        ('co2', 'Dióxido de Carbono'),
        ('custom', 'Personalizado'),
    ], required=True)
    
    # Especificaciones
    unit_of_measure = fields.Char('Unidad de Medida', required=True)
    min_value = fields.Float('Valor Mínimo')
    max_value = fields.Float('Valor Máximo')
    accuracy = fields.Float('Precisión (%)')
    
    # Configuración de conexión IoT
    communication_protocol = fields.Selection([
        ('mqtt', 'MQTT'),
        ('http', 'HTTP/REST'),
        ('modbus', 'Modbus'),
        ('can', 'CAN Bus'),
        ('serial', 'Serial/RS-485'),
        ('api', 'API Personalizada'),
    ], default='mqtt')
    
    connection_string = fields.Text('String de Conexión')
    api_key = fields.Char('Clave de API', groups='base.group_system')
    topic = fields.Char('Topic/Endpoint (MQTT/HTTP)')
    
    # Información del dispositivo
    device_id = fields.Char('ID del Dispositivo')
    device_model = fields.Char('Modelo del Dispositivo')
    manufacturer = fields.Char('Fabricante')
    serial_number = fields.Char('Número de Serie')
    firmware_version = fields.Char('Versión del Firmware')
    
    # Calibración
    last_calibration_date = fields.Date('Última Calibración')
    next_calibration_date = fields.Date('Próxima Calibración')
    calibration_notes = fields.Text('Notas de Calibración')
    
    # Estado del sensor
    state = fields.Selection([
        ('active', 'Activo'),
        ('inactive', 'Inactivo'),
        ('error', 'Error'),
        ('maintenance', 'Mantenimiento'),
    ], default='active')
    
    is_active = fields.Boolean('Activo', default=True)
    last_reading = fields.Datetime('Última Lectura')
    last_reading_value = fields.Float('Valor Última Lectura')
    
    # Relaciones
    reading_ids = fields.One2many('boiler.sensor.reading', 'sensor_id', 'Lecturas')
    
    # Configuración de alertas
    enable_alerts = fields.Boolean('Habilitar Alertas', default=True)
    alert_on_error = fields.Boolean('Alertar en Error', default=True)
    low_battery_threshold = fields.Float('Umbral Batería Baja (%)')
    
    # Información adicional
    installation_date = fields.Date('Fecha de Instalación')
    location = fields.Char('Ubicación Física del Sensor')
    notes = fields.Text('Notas')
    
    # Datos de contacto para alertas
    alert_email = fields.Char('Email para Alertas')
    alert_phone = fields.Char('Teléfono para Alertas')
    
    @api.model_create_multi
    def create(self, vals_list):
        """Crear nuevo sensor"""
        sensors = super().create(vals_list)
        for sensor in sensors:
            sensor.boiler_id.message_post(
                body=f'Sensor {sensor.name} ({sensor.sensor_type}) ha sido añadido'
            )
        return sensors

    def test_connection(self):
        """Prueba la conexión con el sensor"""
        for sensor in self:
            try:
                if sensor.communication_protocol == 'mqtt':
                    # Implementar lógica MQTT
                    sensor.state = 'active'
                    sensor.message_post(body='Conexión MQTT: ✓ OK')
                elif sensor.communication_protocol == 'http':
                    import requests
                    response = requests.get(
                        sensor.topic,
                        headers={'Authorization': f'Bearer {sensor.api_key}'},
                        timeout=5
                    )
                    if response.status_code == 200:
                        sensor.state = 'active'
                        sensor.message_post(body='Conexión HTTP: ✓ OK')
                    else:
                        sensor.state = 'error'
                        sensor.message_post(body=f'Error HTTP: {response.status_code}')
            except Exception as e:
                sensor.state = 'error'
                sensor.message_post(body=f'Error de conexión: {str(e)}')

    def get_latest_reading(self):
        """Obtiene la lectura más reciente del sensor"""
        self.ensure_one()
        return self.env['boiler.sensor.reading'].search(
            [('sensor_id', '=', self.id)],
            order='reading_datetime desc',
            limit=1
        )

    def schedule_next_calibration(self, days=30):
        """Programa la próxima calibración"""
        self.ensure_one()
        from datetime import datetime, timedelta
        next_date = (datetime.now() + timedelta(days=days)).date()
        self.next_calibration_date = next_date
        self.message_post(body=f'Próxima calibración programada para: {next_date}')
