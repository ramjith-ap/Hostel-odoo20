# -*- coding: utf-8 -*-
"""""sale order  model"""
from odoo import fields, models
class SaleOrder(models.Model):
    """sale order model class"""
    _inherit = 'sale.order'