# -*- coding: utf-8 -*-
"""module report """
from odoo import fields, models, api
class report_hostel_management_hostel_report_temp(models.AbstractModel):
    """class representing abstract model for report"""
    _name = 'report.hostel_management.hostel_report_temp'

    @api.model
    def _get_report_values(self, docids, data=None):
        """function that gets values from report model"""
        wizard=(self.env['hostel.report'].browse(docids))
        query = """select p.name AS name,
                                  coalesce(r.pending_amount,0) AS pending_amount,
                                  r.number AS room,
                                  s.invoice_status AS invoice_status
                          from hostel_students s
                          join res_partner p ON p.id = s.partner_id
                          left join hostel_room r ON r.id = s.room_id
                          where 1=1
                       """
        params = []
        if wizard.room_ids:
            query += " AND s.room_id = ANY (%s)"
            params.append(wizard.room_ids.ids)
        if wizard.student_ids:
            query += " AND s.id = ANY (%s)"
            params.append(wizard.student_ids.ids)
        self.env.cr.execute(query, params)
        report = self.env.cr.dictfetchall()
        students=','.join(wizard.student_ids.mapped('name'))
        rooms=','.join(wizard.room_ids.mapped('number'))
        return {
            'report':report,
            'doc_ids': docids,
            'doc_model': 'hostel.room',
            'currency':wizard.currency_id,
            'students': students or 'All',
            'rooms': rooms or 'All',
            }
