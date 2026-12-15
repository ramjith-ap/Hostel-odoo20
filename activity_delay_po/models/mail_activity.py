# -*- coding: utf-8 -*-
"""module mail activity"""
from odoo import  fields, models
class MailActivity(models.Model):
    """Class to represent mail activity"""
    _inherit = 'mail.activity'
    po_id=fields.Char(string='po_id')