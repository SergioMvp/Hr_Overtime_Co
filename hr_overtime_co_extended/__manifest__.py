# -*- coding: utf-8 -*-
{
    'name': "HR Overtime - Colombian Extension",
    'summary': """
        Amplía el sistema de Asistencia de RR.HH. para calcular automáticamente las horas extras y los recargos según la legislación laboral colombiana.
    """,
    'description': """
        Este módulo ofrece las siguientes funciones:
        - Cálculo automático de horas extra (diurnas, nocturnas, dominicales y festivos).
        - Cálculo automático de recargos (nocturnos, dominicales y festivos).
        - Tipos de horas extra y recargos configurables.
        - Integración con el sistema de asistencia y contratos de RR. HH.
        - Cálculos con función de zona horaria.
    """,
    'author': "Sergio perez",
    'website': "",
    'category': 'Human Resources/Attendances',
    'version': '18.0.1.0.0', # Version incrementada
    'depends': ['hr_attendance', 'hr_contract', 'account'], # Dependencia añadida
    'data': [
        'security/ir.model.access.csv',
        'data/hr_overtime_type.xml',
        'data/hr_recargo_type.xml',
        'views/hr_overtime_views.xml',
        'views/hr_recargo_views.xml',
        'views/hr_attendance_views.xml',
        'views/hr_contract_views.xml',
        'views/hr_employee_views.xml',
        'views/menus.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
    'external_dependencies': {
        'python': ['holidays'], # Nota sobre la dependencia
    },
}