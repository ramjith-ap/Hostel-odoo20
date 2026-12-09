# -*- coding: utf-8 -*-
"""module hostel report transient model"""
from odoo import fields, models
class HostelReport(models.TransientModel):
    """class to manage wizard model for report"""
    _name = 'hostel.report'

    room_ids = fields.Many2many(comodel_name='hostel.room',string='Room')
    student_ids = fields.Many2many(comodel_name='hostel.students',
                                   string='Student')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 help='Company ')
    currency_id = fields.Many2one('res.currency',
                                  string='Currency',
                                  related='company_id.currency_id',
                                  help='Currency ',
                                  store=True)

    def action_save(self):
        """method  to run query and send to return results"""
        query = """select p.name AS name,
                          coalesce(r.pending_amount,0) AS pending_amount,
                          r.number AS room,
                          s.invoice_status AS invoice_status
                  from hostel_students s
                  join res_partner p ON p.id = s.partner_id
                  left join hostel_room r ON r.id = s.room_id
                  where 1=1
               """
        params=[]
        if self.room_ids:
            query +=" AND s.room_id = ANY (%s)"
            params.append(self.room_ids.ids)
        if self.student_ids:
            query +=" AND s.id = ANY (%s)"
            params.append(self.student_ids.ids)
        self.env.cr.execute(query,params)
        report = self.env.cr.dictfetchall()
        students=','.join(self.student_ids.mapped('name'))
        rooms=','.join(self.room_ids.mapped('number'))
        data = {'students':students or 'All',
                'rooms':rooms or 'All',
                'report': report,
                'currency':self.currency_id.id}
        return (self.env.ref('hostel_management.hostel_room_report').
                report_action(None,data=data))
