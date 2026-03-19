from odoo import models, fields, api
from datetime import datetime, timedelta


class SensorReading(models.Model):
    _name = 'boiler.sensor.reading'
    _description = 'Lectura de Sensor'
    _order = 'reading_datetime desc'
    _rec_name = 'sensor_id'

    # Relaciones
    sensor_id = fields.Many2one('boiler.sensor', 'Sensor', required=True, ondelete='cascade', tracking=True)
    boiler_id = fields.Many2one(related='sensor_id.boiler_id', store=True, readonly=True)
    
    # Datos de lectura
    value = fields.Float('Valor', required=True)
    unit = fields.Char(related='sensor_id.unit_of_measure', readonly=True)
    reading_datetime = fields.Datetime('Fecha y Hora de Lectura', required=True, default=fields.Datetime.now)
    
    # Metadatos
    is_valid = fields.Boolean('Lectura Válida', default=True)
    source = fields.Selection([
        ('manual', 'Manual'),
        ('automatic', 'Automática'),
        ('imported', 'Importada'),
        ('api', 'API'),
    ], default='automatic')
    
    # Validación
    is_outlier = fields.Boolean('Es Valor Atípico', compute='_compute_is_outlier', store=True)
    variance_percentage = fields.Float('Variación (%)', compute='_compute_variance')
    
    # Información contextual
    ambient_temperature = fields.Float('Temperatura Ambiente')
    operator_notes = fields.Text('Notas del Operador')
    device_id = fields.Char('ID del Dispositivo')
    
    # Alertas asociadas
    alert_id = fields.Many2one('boiler.alert', 'Alerta Asociada')
    triggered_alert = fields.Boolean('¿Disparó Alerta?', default=False)
    
    @api.depends('value', 'sensor_id')
    def _compute_is_outlier(self):
        """Detecta si el valor es un valor atípico"""
        for reading in self:
            if reading.sensor_id:
                # Obtener las últimas 10 lecturas
                recent_readings = self.env['boiler.sensor.reading'].search(
                    [('sensor_id', '=', reading.sensor_id.id)],
                    order='reading_datetime desc',
                    limit=11  # Incluir la lectura actual
                )
                
                if len(recent_readings) > 2:
                    values = [r.value for r in recent_readings if r.id != reading.id][:10]
                    if values:
                        avg = sum(values) / len(values)
                        variance = abs(reading.value - avg) / avg * 100 if avg != 0 else 0
                        # Considerar outlier si la variación es mayor a 20%
                        reading.is_outlier = variance > 20
                    else:
                        reading.is_outlier = False
                else:
                    reading.is_outlier = False
    
    @api.depends('value', 'sensor_id')
    def _compute_variance(self):
        """Calcula el porcentaje de variación respecto al valor anterior"""
        for reading in self:
            previous_reading = self.env['boiler.sensor.reading'].search(
                [('sensor_id', '=', reading.sensor_id.id), 
                 ('reading_datetime', '<', reading.reading_datetime)],
                order='reading_datetime desc',
                limit=1
            )
            
            if previous_reading:
                if previous_reading.value != 0:
                    reading.variance_percentage = abs(reading.value - previous_reading.value) / previous_reading.value * 100
                else:
                    reading.variance_percentage = 0
            else:
                reading.variance_percentage = 0

    @api.model_create_multi
    def create(self, vals_list):
        """Crear nueva lectura"""
        readings = super().create(vals_list)
        
        for reading in readings:
            reading.sensor_id.last_reading = reading.reading_datetime
            reading.sensor_id.last_reading_value = reading.value
            
            # Verificar si debe crear alerta
            reading._check_and_create_alert()
        
        return readings

    def _check_and_create_alert(self):
        """Verifica los límites configurados y crea alertas si es necesario"""
        for reading in self:
            sensor = reading.sensor_id
            boiler = sensor.boiler_id
            alert_config = self.env['boiler.alert.config'].search(
                [('boiler_id', '=', boiler.id)], limit=1
            )
            
            if not alert_config:
                return
            
            should_alert = False
            alert_type = None
            severity = 'low'
            description = ""
            
            # Validar según el tipo de sensor
            if sensor.sensor_type == 'temperature':
                if reading.value > boiler.max_temperature:
                    should_alert = True
                    alert_type = 'temperature_high'
                    severity = 'critical'
                    description = f'Temperatura crítica: {reading.value}°C (Máximo: {boiler.max_temperature}°C)'
                elif reading.value < boiler.min_temperature and reading.value > 0:
                    should_alert = True
                    alert_type = 'temperature_low'
                    severity = 'medium'
                    description = f'Temperatura baja: {reading.value}°C (Mínimo: {boiler.min_temperature}°C)'
            
            elif sensor.sensor_type == 'pressure':
                if reading.value > boiler.max_pressure:
                    should_alert = True
                    alert_type = 'pressure_high'
                    severity = 'critical'
                    description = f'Presión crítica: {reading.value} bar (Máximo: {boiler.max_pressure} bar)'
            
            if should_alert and alert_type:
                alert = self.env['boiler.alert'].create({
                    'boiler_id': boiler.id,
                    'sensor_reading_id': reading.id,
                    'alert_type': alert_type,
                    'severity': severity,
                    'description': description,
                    'state': 'new',
                })
                reading.alert_id = alert.id
                reading.triggered_alert = True
                
                # Notificar por correo
                self._send_alert_notification(alert)

    def _send_alert_notification(self, alert):
        """Envía notificación de alerta"""
        # Esta es una función stub que puede ampliarse con integraciones reales
        pass

    def get_sensor_data_range(self, days=7):
        """Obtiene datos del sensor en un rango de fechas"""
        self.ensure_one()
        start_date = datetime.now() - timedelta(days=days)
        return self.search([
            ('sensor_id', '=', self.sensor_id.id),
            ('reading_datetime', '>=', start_date)
        ], order='reading_datetime asc')

    def get_average_value(self, hours=24):
        """Calcula el valor promedio en las últimas X horas"""
        self.ensure_one()
        start_time = datetime.now() - timedelta(hours=hours)
        readings = self.search([
            ('sensor_id', '=', self.sensor_id.id),
            ('reading_datetime', '>=', start_time),
            ('is_valid', '=', True),
        ])
        if readings:
            return sum(r.value for r in readings) / len(readings)
        return 0.0
