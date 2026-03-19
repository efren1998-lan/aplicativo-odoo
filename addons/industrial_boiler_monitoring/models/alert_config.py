from odoo import models, fields, api


class AlertConfig(models.Model):
    _name = 'boiler.alert.config'
    _description = 'Configuración de Alertas'
    _rec_name = 'boiler_id'

    boiler_id = fields.Many2one('boiler.boiler', 'Caldera', required=True, unique=True, ondelete='cascade')
    
    # Umbrales de temperatura
    max_temp_alert = fields.Float('Temperatura Máxima Alerta (°C)', default=140.0)
    min_temp_alert = fields.Float('Temperatura Mínima Alerta (°C)', default=40.0)
    
    # Umbrales de presión
    max_pressure_alert = fields.Float('Presión Máxima Alerta (bar)', default=9.0)
    min_pressure_alert = fields.Float('Presión Mínima Alerta (bar)', default=1.0)
    
    # Configuración de notificaciones
    enable_alerts = fields.Boolean('Habilitar Alertas', default=True)
    enable_email_alerts = fields.Boolean('Alertas por Email', default=True)
    enable_sms_alerts = fields.Boolean('Alertas por SMS', default=False)
    enable_push_notifications = fields.Boolean('Notificaciones Push', default=True)
    
    # Destinatarios
    alert_email_to = fields.Char('Email Para Alertas')
    alert_phone = fields.Char('Teléfono Para Alertas')
    
    # Comportamiento de alertas
    consecutive_readings_before_alert = fields.Integer(
        'Lecturas Consecutivas Antes de Alerta',
        default=3,
        help='Número de lecturas anormales consecutivas antes de disparar alerta'
    )
    alert_cooldown_minutes = fields.Integer(
        'Enfriamiento de Alerta (minutos)',
        default=30,
        help='Tiempo mínimo entre alertas del mismo tipo'
    )
    
    # Detección de anomalías
    enable_anomaly_detection = fields.Boolean('Detector de Anomalías', default=True)
    anomaly_detection_threshold = fields.Float(
        'Umbral de Anomalía (%)',
        default=20.0,
        help='Porcentaje de variación para considerar como anomalía'
    )
    
    # Mantenimiento
    maintenance_interval_days = fields.Integer('Intervalo de Mantenimiento (días)', default=30)
    alert_maintenance_days_before = fields.Integer(
        'Alertar Mantenimiento (días antes)',
        default=7,
        help='Días antes de la fecha de mantenimiento para alertar'
    )
    
    # Registros
    create_date = fields.Datetime('Creado el', readonly=True)
    write_date = fields.Datetime('Actualizado el', readonly=True)

    @api.constrains('max_temp_alert', 'min_temp_alert')
    def _check_temperature_values(self):
        """Validar que los valores de temperatura sean coherentes"""
        for config in self:
            if config.max_temp_alert <= config.min_temp_alert:
                raise models.ValidationError('La temperatura máxima debe ser mayor que la mínima')

    @api.constrains('max_pressure_alert', 'min_pressure_alert')
    def _check_pressure_values(self):
        """Validar que los valores de presión sean coherentes"""
        for config in self:
            if config.max_pressure_alert <= config.min_pressure_alert:
                raise models.ValidationError('La presión máxima debe ser mayor que la mínima')
