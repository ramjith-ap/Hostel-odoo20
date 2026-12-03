# -*- coding: utf-8 -*-
"""sale order line model"""
from odoo import fields, models
class SaleOrderLine(models.Model):
    """sale order line model class"""
    _inherit = 'sale.order.line'

    milestone = fields.Integer(string='Milestone')

