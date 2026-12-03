# -*- coding: utf-8 -*-
"""module res partner"""
from odoo import fields,models

class ResPartner(models.Model):
    """class for res partner"""
    _inherit = 'res.partner'
    is_vip=fields.Boolean(string="VIP CUSTOMER",default=False)
