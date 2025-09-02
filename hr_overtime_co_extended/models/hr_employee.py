# -*- coding: utf-8 -*-
from odoo import models, fields

class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    # CORRECCIÓN: Nombres de campos únicos para evitar conflictos
    overtime_supervisor_id = fields.Many2one(
        'res.users',
        string='Supervisor de Horas Extras',
        help='Este usuario será responsable de la primera aprobación de las asistencias.'
    )
    overtime_manager_id = fields.Many2one(
        'res.users',
        string='Gerente de Horas Extras',
        help='Este usuario será responsable de la segunda y final aprobación de las asistencias.'
    )