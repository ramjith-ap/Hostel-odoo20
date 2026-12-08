
from odoo import api, fields, models
class HostelReport(models.TransientModel):
    _name = 'hostel.report'

    room_ids = fields.Many2many(comodel_name='hostel.room',string='Room')
    student_ids = fields.Many2many(comodel_name='hostel.students',string='Student')


    def action_save(self):
        query = """select p.name AS name,
                          r.pending_amount AS pending_amount,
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
                'rooms':rooms ,
                'report': report }
        return self.env.ref('hostel_management.hostel_room_report').report_action(None,data=data)
