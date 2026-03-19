{
    'name': 'Monitoreo de Calderas Industriales',
    'version': '17.0.1.0.0',
    'category': 'Manufacturing',
    'summary': 'Sistema integral de monitoreo, registro y control de calderas industriales',
    'author': 'Tu Empresa',
    'website': 'https://tuempresa.com',
    'license': 'AGPL-3',
    'depends': ['base', 'mail', 'web'],
    'data': [
    # Seguridad
    'security/security.xml',       # ← AGREGA ESTA LÍNEA PRIMERO
    'security/ir.model.access.csv',
    
    # Vistas
    'views/boiler_views.xml',
    'views/sensor_views.xml',
    'views/sensor_reading_views.xml',
    'views/alert_views.xml',
    'views/maintenance_views.xml',
    'views/menu_views.xml',
    
    # Datos
    'data/alert_config_data.xml',
    'data/sensor_types_data.xml',
    
    # Reportes
    'reports/boiler_report_templates.xml',
    'reports/sensor_reading_report_templates.xml',
],
    'installable': True,
    'application': True,
    'external_dependencies': {
        'python': ['requests', 'paho-mqtt'],
    },
    'images': ['static/description/icon.png'],
    'post_init_hook': '_initialize_default_data',
}
