# -*- coding: utf-8 -*-
"""module report """
from odoo import fields, models, api
class report_hostel_management_room_report(models.AbstractModel):
    """class representing abstract model for report"""
    _name = 'report.hostel_management.room_report'

    @api.model
    def _get_report_values(self, docids, data=None):
        """function that gets values from report model"""
        return {
            'report':data.get('report'),
            'doc_ids': docids,
            'doc_model': 'hostel.room',
            'data': data,
            'currency':self.env['res.currency'].browse(data.get('currency'))
            }
