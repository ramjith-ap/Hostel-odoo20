# -*- coding: utf-8 -*-
"""module product template"""
from odoo import fields, models
class ProductTemplate(models.Model):
    """class for product template"""
    _inherit = 'product.template'

    allow_partial_delivery = fields.Boolean(string="Allow Partial Delivery",
                                            default=False)
