# -*- coding: utf-8 -*-
"""module mail activity"""
from odoo import  fields, models
class MailActivity(models.Model):
    """Class to represent mail activity"""
    _inherit = 'mail.activity'
    is_clean=fields.Boolean(string='Is Clean',default=False)
    room_id=fields.Integer(string='Room ID')