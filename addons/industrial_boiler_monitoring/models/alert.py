from odoo import models, fields, api
from datetime import datetime, timedelta


class Alert(models.Model):
    _name = 'boiler.alert'
    _description = 'Alerta de Caldera'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    # Relaciones
    boiler_id = fields.Many2one('boiler.boiler', 'Caldera', required=True, ondelete='cascade')
    sensor_reading_id = fields.Many2one('boiler.sensor.reading', 'Lectura del Sensor')
    sensor_id = fields.Many2one(related='sensor_reading_id.sensor_id', store=True, readonly=True)
    
    # Información de alerta
    alert_type = fields.Selection([
        ('temperature_high', 'Temperatura Alta'),
        ('temperature_low', 'Temperatura Baja'),
        ('pressure_high', 'Presión Alta'),
        ('pressure_low', 'Presión Baja'),
        ('fuel_low', 'Combustible Bajo'),
        ('oxygen_low', 'Oxígeno Bajo'),
        ('flow_error', 'Error de Flujo'),
        ('sensor_error', 'Error de Sensor'),
        ('maintenance_due', 'Mantenimiento Debido'),
        ('efficiency_low', 'Eficiencia Baja'),
        ('system_fault', 'Falla del Sistema'),
        ('custom', 'Alerta Personalizada'),
    ], required=True, tracking=True)
    
    severity = fields.Selection([
        ('low', 'Baja'),
        ('medium', 'Media'),
        ('high', 'Alta'),
        ('critical', 'Crítica'),
    ], default='medium', tracking=True)
    
    description = fields.Text('Descripción', required=True)
    
    # Estado
    state = fields.Selection([
        ('new', 'Nueva'),
        ('acknowledged', 'Reconocida'),
        ('in_progress', 'En Progreso'),
        ('resolved', 'Resuelta'),
        ('dismissed', 'Descartada'),
    ], default='new', tracking=True)
    
    # Timestamps
    alert_datetime = fields.Datetime('Fecha/Hora de Alerta', default=fields.Datetime.now, readonly=True)
    acknowledged_datetime = fields.Datetime('Fecha Reconocimiento')
    resolved_datetime = fields.Datetime('Fecha Resolución')
    
    # Responsable
    assigned_to_id = fields.Many2one('res.users', 'Asignado a', tracking=True)
    acknowledged_by_id = fields.Many2one('res.users', 'Reconocido por')
    resolved_by_id = fields.Many2one('res.users', 'Resuelto por')
    
    # Acciones y notas
    action_taken = fields.Text('Acción Tomada')
    resolution_details = fields.Text('Detalles de Resolución')
    root_cause = fields.Text('Causa Raíz')
    
    # Automatización
    is_critical = fields.Boolean('Es Crítica', compute='_compute_is_critical', store=True)
    repeat_count = fields.Integer('Recurrencias', default=1)
    requires_maintenance = fields.Boolean('Requiere Mantenimiento', default=False)
    
    # Notificaciones
    email_sent = fields.Boolean('Email Enviado')
    sms_sent = fields.Boolean('SMS Enviado')
    push_notification_sent = fields.Boolean('Notificación Push Enviada')
    
    # Campos adicionales
    related_maintenance_id = fields.Many2one('boiler.maintenance', 'Mantenimiento Relacionado')
    
    @api.depends('severity')
    def _compute_is_critical(self):
        """Determina si una alerta es crítica"""
        for alert in self:
            alert.is_critical = alert.severity in ['critical', 'high']

    @api.model_create_multi
    def create(self, vals_list):
        """Crear nueva alerta"""
        alerts = super().create(vals_list)
        
        for alert in alerts:
            # Notificar a los usuarios suscritos
            alert._send_notifications()
            
            # Log de auditoría
            alert.boiler_id.message_post(
                body=f'⚠️ ALERTA: {alert.get_alert_type_display()} - Severidad: {alert.get_severity_display()}',
                message_type='comment',
                subtype='mt_comment'
            )
            
            if alert.is_critical:
                # Crear actividad para usuarios
                alert._create_activity_for_users()
        
        return alerts

    def _send_notifications(self):
        """Envía notificaciones por múltiples canales"""
        for alert in self:
            if alert.sensor_id and alert.sensor_id.alert_email:
                # Enviar email
                self._send_email_notification()
            
            if alert.sensor_id and alert.sensor_id.alert_phone and alert.is_critical:
                # Enviar SMS si es crítico
                self._send_sms_notification()

    def _send_email_notification(self):
        """Envía notificación por email"""
        for alert in self:
            try:
                template = self.env.ref('industrial_boiler_monitoring.alert_email_template')
                template.send_mail(alert.id, force_send=True)
                alert.email_sent = True
            except:
                pass

    def _send_sms_notification(self):
        """Envía notificación por SMS (implementar con proveedor real)"""
        pass

    def _create_activity_for_users(self):
        """Crea actividades para que los usuarios vean la alerta"""
        for alert in self:
            users_to_notify = self.env['res.users'].search([
                ('groups_id', 'in', self.env.ref('industrial_boiler_monitoring.group_boiler_manager').id)
            ])
            
            for user in users_to_notify:
                self.env['mail.activity'].create({
                    'activity_type_id': self.env.ref('mail.mail_activity_data_todo').id,
                    'user_id': user.id,
                    'res_model_id': self.env['ir.model'].search([('model', '=', 'boiler.alert')]).id,
                    'res_id': alert.id,
                    'summary': f'Alerta crítica: {alert.description}',
                    'date_deadline': datetime.now().date(),
                })

    def action_acknowledge(self):
        """Marca la alerta como reconocida"""
        for alert in self:
            alert.write({
                'state': 'acknowledged',
                'acknowledged_datetime': datetime.now(),
                'acknowledged_by_id': self.env.user.id,
            })
            alert.message_post(body='Alerta ha sido reconocida')

    def action_resolve(self):
        """Marca la alerta como resuelta"""
        for alert in self:
            alert.write({
                'state': 'resolved',
                'resolved_datetime': datetime.now(),
                'resolved_by_id': self.env.user.id,
            })
            alert.message_post(body='Alerta ha sido resuelta')

    def action_dismiss(self):
        """Descarta la alerta si fue falsa"""
        for alert in self:
            alert.write({
                'state': 'dismissed',
                'resolved_datetime': datetime.now(),
            })
            alert.message_post(body='Alerta ha sido descartada')

    def get_alert_type_display(self):
        """Obtiene el texto legible del tipo de alerta"""
        return dict(self._fields['alert_type'].selection).get(self.alert_type, self.alert_type)

    def get_severity_display(self):
        """Obtiene el texto legible de la severidad"""
        return dict(self._fields['severity'].selection).get(self.severity, self.severity)

    @api.model
    def cleanup_old_alerts(self, days=90):
        """Limpia alertas antiguas resueltas"""
        old_date = datetime.now() - timedelta(days=days)
        old_alerts = self.search([
            ('state', '=', 'resolved'),
            ('resolved_datetime', '<', old_date)
        ])
        old_alerts.unlink()
