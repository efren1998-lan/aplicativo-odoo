from odoo import models, fields, api
from datetime import datetime, timedelta
import logging

_logger = logging.getLogger(__name__)


class Boiler(models.Model):
    _name = 'boiler.boiler'
    _description = 'Caldera Industrial'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'

    # Campos básicos
    name = fields.Char('Nombre de la Caldera', required=True, tracking=True)
    code = fields.Char('Código', required=True, unique=True, tracking=True)
    description = fields.Text('Descripción')
    state = fields.Selection([
        ('idle', 'En Reposo'),
        ('running', 'En Operación'),
        ('maintenance', 'En Mantenimiento'),
        ('alarm', 'Alarma Activa'),
        ('stopped', 'Detenida'),
    ], default='idle', tracking=True)
    
    # Especificaciones técnicas
    manufacturer = fields.Char('Fabricante')
    model = fields.Char('Modelo')
    serial_number = fields.Char('Número de Serie')
    installation_date = fields.Date('Fecha de Instalación')
    
    # Capacidades y límites
    max_temperature = fields.Float('Temperatura Máxima (°C)', default=150.0)
    max_pressure = fields.Float('Presión Máxima (bar)', default=10.0)
    min_temperature = fields.Float('Temperatura Mínima (°C)', default=30.0)
    capacity_liters = fields.Float('Capacidad (Litros)')
    fuel_type = fields.Selection([
        ('gas', 'Gas Natural'),
        ('diesel', 'Diesel'),
        ('biomass', 'Biomasa'),
        ('electric', 'Eléctrico'),
        ('other', 'Otro'),
    ], default='gas')
    
    # Relaciones
    location = fields.Char('Ubicación')
    company_id = fields.Many2one('res.company', 'Empresa', default=lambda self: self.env.company)
    sensor_ids = fields.One2many('boiler.sensor', 'boiler_id', 'Sensores')
    alert_ids = fields.One2many('boiler.alert', 'boiler_id', 'Alertas')
    maintenance_ids = fields.One2many('boiler.maintenance', 'boiler_id', 'Mantenimientos')
    
    # Estados computados
    temperature = fields.Float('Temperatura Actual (°C)', compute='_compute_current_temperature')
    pressure = fields.Float('Presión Actual (bar)', compute='_compute_current_pressure')
    last_reading_time = fields.Datetime('Última Lectura', compute='_compute_last_reading_time')
    active_alerts = fields.Integer('Alertas Activas', compute='_compute_active_alerts', store=True)
    next_maintenance = fields.Date('Próximo Mantenimiento', compute='_compute_next_maintenance', store=True)
    
    # Información adicional
    notes = fields.Text('Notas')
    active = fields.Boolean('Activo', default=True)
    
    # Consumo y eficiencia
    fuel_consumption_daily = fields.Float('Consumo Combustible Diario (L)')
    efficiency_percentage = fields.Float('Eficiencia (%)')
    last_efficiency_check = fields.Datetime('Última Verificación de Eficiencia')
    
    # Campos de auditoría
    create_date = fields.Datetime('Creado el', readonly=True)
    write_date = fields.Datetime('Actualizado el', readonly=True)

    @api.depends('sensor_ids')
    def _compute_current_temperature(self):
        """Calcula la temperatura actual desde el sensor de temperatura"""
        for boiler in self:
            temp_sensor = boiler.sensor_ids.filtered(lambda s: s.sensor_type == 'temperature')
            if temp_sensor:
                latest_reading = self.env['boiler.sensor.reading'].search(
                    [('sensor_id', 'in', temp_sensor.ids)],
                    order='reading_datetime desc',
                    limit=1
                )
                if latest_reading:
                    boiler.temperature = latest_reading.value
                else:
                    boiler.temperature = 0
            else:
                boiler.temperature = 0

    @api.depends('sensor_ids')
    def _compute_current_pressure(self):
        """Calcula la presión actual desde el sensor de presión"""
        for boiler in self:
            pressure_sensor = boiler.sensor_ids.filtered(lambda s: s.sensor_type == 'pressure')
            if pressure_sensor:
                latest_reading = self.env['boiler.sensor.reading'].search(
                    [('sensor_id', 'in', pressure_sensor.ids)],
                    order='reading_datetime desc',
                    limit=1
                )
                if latest_reading:
                    boiler.pressure = latest_reading.value
                else:
                    boiler.pressure = 0
            else:
                boiler.pressure = 0

    @api.depends('sensor_ids')
    def _compute_last_reading_time(self):
        """Obtiene la hora de la última lectura registrada"""
        for boiler in self:
            latest_reading = self.env['boiler.sensor.reading'].search(
                [('boiler_id', '=', boiler.id)],
                order='reading_datetime desc',
                limit=1
            )
            boiler.last_reading_time = latest_reading.reading_datetime if latest_reading else False

    @api.depends('alert_ids')
    def _compute_active_alerts(self):
        """Cuenta alertas activas (no resueltas)"""
        for boiler in self:
            boiler.active_alerts = len(boiler.alert_ids.filtered(lambda a: a.state == 'new'))

    @api.depends('maintenance_ids')
    def _compute_next_maintenance(self):
        """Calcula la próxima fecha de mantenimiento programado"""
        for boiler in self:
            next_maintenance = self.env['boiler.maintenance'].search(
                [('boiler_id', '=', boiler.id), ('state', '=', 'pending')],
                order='scheduled_date',
                limit=1
            )
            boiler.next_maintenance = next_maintenance.scheduled_date if next_maintenance else False

    @api.model_create_multi
    def create(self, vals_list):
        """Crear nueva caldera"""
        boilers = super().create(vals_list)
        for boiler in boilers:
            boiler.message_post(body=f'Caldera {boiler.name} ha sido creada')
        return boilers

    def write(self, vals):
        """Al escribir cambios en la caldera"""
        for boiler in self:
            if 'state' in vals:
                boiler.message_post(body=f'Estado actualizado a: {vals["state"]}')
        return super().write(vals)

    def action_start_operation(self):
        """Iniciar operación de la caldera"""
        self.write({'state': 'running'})
        self.message_post(body='Caldera iniciada')

    def action_stop_operation(self):
        """Detener operación"""
        self.write({'state': 'stopped'})
        self.message_post(body='Caldera detenida')

    def action_schedule_maintenance(self):
        """Abrir wizard para programar mantenimiento"""
        return {
            'name': 'Programar Mantenimiento',
            'type': 'ir.actions.act_window',
            'res_model': 'boiler.maintenance.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'boiler_id': self.id}
        }

    def check_and_create_alerts(self):
        """Verificar condiciones y crear alertas si es necesario"""
        for boiler in self:
            temp_readings = self.env['boiler.sensor.reading'].search(
                [('boiler_id', '=', boiler.id), 
                 ('sensor_id.sensor_type', '=', 'temperature')],
                order='reading_datetime desc',
                limit=1
            )
            
            if temp_readings:
                temp = temp_readings[0].value
                alert_config = self.env['boiler.alert.config'].search(
                    [('boiler_id', '=', boiler.id)], limit=1
                )
                
                if alert_config:
                    if temp > alert_config.max_temp_alert:
                        self.env['boiler.alert'].create({
                            'boiler_id': boiler.id,
                            'alert_type': 'temperature_high',
                            'description': f'Temperatura crítica: {temp}°C',
                            'severity': 'high',
                        })

    @api.model
    def scheduled_check_all_boilers(self):
        """Tarea programada: verificar todas las calderas"""
        boilers = self.search([('active', '=', True)])
        boilers.check_and_create_alerts()
