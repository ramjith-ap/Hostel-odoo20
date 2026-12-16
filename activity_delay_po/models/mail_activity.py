# -*- coding: utf-8 -*-
"""module mail activity"""
from odoo import  fields, models
class MailActivity(models.Model):
    """Class to represent mail activity"""
    _inherit = 'mail.activity'
    po_id=fields.Many2one(comodel_name='purchase.order',string='Purchase Order')
