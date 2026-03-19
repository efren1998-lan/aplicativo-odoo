from odoo import models, fields, api
from datetime import datetime, timedelta


class Maintenance(models.Model):
    _name = 'boiler.maintenance'
    _description = 'Mantenimiento de Caldera'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'scheduled_date desc'

    # Relaciones
    boiler_id = fields.Many2one('boiler.boiler', 'Caldera', required=True, ondelete='cascade')
    
    # Información básica
    name = fields.Char('Nombre del Mantenimiento', required=True)
    maintenance_type = fields.Selection([
        ('preventive', 'Preventivo'),
        ('corrective', 'Correctivo'),
        ('predictive', 'Predictivo'),
        ('emergency', 'Emergencia'),
    ], default='preventive', required=True)
    
    work_order = fields.Char('Orden de Trabajo')
    description = fields.Text('Descripción del Trabajo')
    
    # Programación
    scheduled_date = fields.Date('Fecha Programada', required=True)
    duration_hours = fields.Float('Duración Estimada (horas)')
    
    # Ejecución
    state = fields.Selection([
        ('pending', 'Pendiente'),
        ('scheduled', 'Programado'),
        ('in_progress', 'En Progreso'),
        ('completed', 'Completado'),
        ('cancelled', 'Cancelado'),
    ], default='pending', tracking=True)
    
    actual_start_date = fields.Datetime('Fecha/Hora de Inicio')
    actual_end_date = fields.Datetime('Fecha/Hora de Finalización')
    
    # Personal
    assigned_technician_id = fields.Many2one('res.partner', 'Técnico Asignado')
    performed_by_id = fields.Many2one('res.users', 'Realizado por')
    
    # Costos
    estimated_cost = fields.Float('Costo Estimado')
    actual_cost = fields.Float('Costo Real')
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    
    # Materiales
    material_ids = fields.One2many('boiler.maintenance.material', 'maintenance_id', 'Materiales Utilizados')
    
    # Resultados
    work_completed = fields.Boolean('Trabajo Completado', default=False)
    completion_notes = fields.Text('Notas de Finalización')
    issues_found = fields.Text('Problemas Encontrados')
    
    # Especificaciones técnicas mantenidas
    next_maintenance_date = fields.Date('Próximo Mantenimiento')
    meter_reading = fields.Float('Lectura de Medidor (hrs)')
    
    # Documentos
    attachment_ids = fields.Many2many('ir.attachment', string='Documentos')
    
    # Relaciones
    alert_id = fields.Many2one('boiler.alert', 'Alerta Relacionada')
    
    # Campos de control
    is_overdue = fields.Boolean('Vencido', compute='_compute_is_overdue', store=True)
    days_until_due = fields.Integer('Días hasta Vencimiento', compute='_compute_days_until_due')

    @api.depends('scheduled_date', 'state')
    def _compute_is_overdue(self):
        """Determina si el mantenimiento está vencido"""
        for maintenance in self:
            if maintenance.state not in ['completed', 'cancelled']:
                maintenance.is_overdue = maintenance.scheduled_date < fields.Date.today()
            else:
                maintenance.is_overdue = False

    @api.depends('scheduled_date', 'state')
    def _compute_days_until_due(self):
        """Calcula los días hasta el vencimiento"""
        for maintenance in self:
            if maintenance.state not in ['completed', 'cancelled']:
                delta = fields.Date.from_string(maintenance.scheduled_date) - datetime.now().date()
                maintenance.days_until_due = delta.days
            else:
                maintenance.days_until_due = 0

    @api.model_create_multi
    def create(self, vals_list):
        """Crear nuevo registro de mantenimiento"""
        maintenances = super().create(vals_list)
        
        for maintenance in maintenances:
            maintenance.boiler_id.message_post(
                body=f'Mantenimiento {maintenance.maintenance_type}: {maintenance.name} ha sido programado para {maintenance.scheduled_date}'
            )
            
            if maintenance.is_overdue:
                maintenance.boiler_id.message_post(
                    body='⚠️ ADVERTENCIA: Este mantenimiento está vencido',
                    message_type='comment',
                    subtype='mt_comment'
                )
        
        return maintenances

    def action_start_maintenance(self):
        """Inicia el trabajo de mantenimiento"""
        for maintenance in self:
            maintenance.write({
                'state': 'in_progress',
                'actual_start_date': datetime.now(),
                'boiler_id': maintenance.boiler_id.id,  # Actualizar estado de la caldera
            })
            # Cambiar estado de caldera a mantenimiento
            maintenance.boiler_id.state = 'maintenance'
            maintenance.message_post(body='Mantenimiento iniciado')

    def action_complete_maintenance(self):
        """Marca el mantenimiento como completado"""
        for maintenance in self:
            maintenance.write({
                'state': 'completed',
                'actual_end_date': datetime.now(),
                'work_completed': True,
            })
            
            # Cambiar estado de caldera a reposo
            maintenance.boiler_id.state = 'idle'
            
            # Crear próxima fecha de mantenimiento si es preventivo
            if maintenance.maintenance_type == 'preventive':
                next_date = fields.Date.from_string(maintenance.scheduled_date) + timedelta(days=30)
                maintenance.next_maintenance_date = next_date
            
            maintenance.message_post(body='Mantenimiento completado exitosamente')

    def action_cancel_maintenance(self):
        """Cancela el trabajo de mantenimiento"""
        for maintenance in self:
            maintenance.write({'state': 'cancelled'})
            maintenance.message_post(body='Mantenimiento cancelado')

    def calculate_actual_duration(self):
        """Calcula la duración real del mantenimiento"""
        for maintenance in self:
            if maintenance.actual_start_date and maintenance.actual_end_date:
                delta = maintenance.actual_end_date - maintenance.actual_start_date
                return delta.total_seconds() / 3600  # Retornar en horas
            return 0

    @api.model
    def create_from_alert(self, alert_id):
        """Crea un mantenimiento desde una alerta crítica"""
        alert = self.env['boiler.alert'].browse(alert_id)
        maintenance = self.create({
            'boiler_id': alert.boiler_id.id,
            'name': f'Mantenimiento por: {alert.description}',
            'maintenance_type': 'corrective',
            'description': alert.description,
            'scheduled_date': fields.Date.today(),
            'alert_id': alert.id,
        })
        alert.related_maintenance_id = maintenance.id
        return maintenance

    @api.model
    def schedule_preventive_maintenance(self):
        """Tarea programada: crear mantenimientos preventivos según programación"""
        boilers = self.env['boiler.boiler'].search([('active', '=', True)])
        
        for boiler in boilers:
            # Crear mantenimiento preventivo cada 30 días
            last_maintenance = self.search(
                [('boiler_id', '=', boiler.id), ('maintenance_type', '=', 'preventive')],
                order='scheduled_date desc',
                limit=1
            )
            
            if not last_maintenance:
                self.create({
                    'boiler_id': boiler.id,
                    'name': f'Mantenimiento Preventivo - {boiler.name}',
                    'maintenance_type': 'preventive',
                    'scheduled_date': fields.Date.today() + timedelta(days=30),
                })
            else:
                next_date = last_maintenance.scheduled_date + timedelta(days=30)
                if next_date <= fields.Date.today():
                    self.create({
                        'boiler_id': boiler.id,
                        'name': f'Mantenimiento Preventivo - {boiler.name}',
                        'maintenance_type': 'preventive',
                        'scheduled_date': fields.Date.today(),
                    })


class MaintenanceMaterial(models.Model):
    _name = 'boiler.maintenance.material'
    _description = 'Material Utilizado en Mantenimiento'

    maintenance_id = fields.Many2one('boiler.maintenance', 'Mantenimiento', required=True, ondelete='cascade')
    name = fields.Char('Descripción del Material', required=True)
    quantity = fields.Float('Cantidad')
    unit = fields.Char('Unidad')
    unit_cost = fields.Float('Costo Unitario')
    total_cost = fields.Float('Costo Total', compute='_compute_total_cost', store=True)

    @api.depends('quantity', 'unit_cost')
    def _compute_total_cost(self):
        for material in self:
            material.total_cost = material.quantity * material.unit_cost
