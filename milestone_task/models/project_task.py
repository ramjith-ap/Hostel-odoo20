# -*- coding: utf-8 -*-
"""module representing project task"""
from odoo import fields, models
class ProjectTask(models.Model):
    """class representing project task model"""
    _inherit = 'project.task'
    milestone = fields.Integer(string='Milestone')
    product_id = fields.Integer(string='Product ID')
