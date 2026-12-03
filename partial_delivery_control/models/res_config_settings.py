# -*- coding: utf-8 -*-
"""module config.settings"""
from ast import literal_eval
from odoo import models,fields
class ConfigSettings(models.TransientModel):
    """class to define the configuration settings model"""
    _inherit = 'res.config.settings'
    user_id = fields.Many2many(comodel_name='res.users',string='Users',)


    def set_values(self):
        """set value of config settings m2m field"""
        super(ConfigSettings, self).set_values()
        self.env['ir.config_parameter'].sudo().set_str(
            'stock_settings.user_id',
            str(self.user_id.ids)
        )

    def get_values(self):
        """get value of config settings m2m field"""
        res = super(ConfigSettings, self).get_values()
        param = self.env['ir.config_parameter'].sudo().get_str(
            'stock_settings.user_id',default='[]')
        res.update(
            user_id=[(6, 0, literal_eval(param))],
        )
        return res
