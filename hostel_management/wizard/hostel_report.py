from odoo import api, fields, models
class HostelReport(models.TransientModel):
    _name = 'hostel.report'

    room_id = fields.Many2one(comodel_name='hostel.room',string='Room')
    student_id = fields.Many2one(comodel_name='hostel.students',string='Student')


    def action_save(self):
        query = """select code partner_id from hostel_students
                join hostel_room on hostel_students.room_id = hostel_room.id   """
        query+="""Where hostel_room.id='%s'""" %self.room_id.id
        self.env.cr.execute(query)
        report = self.env.cr.dictfetchall()
        data = {'name': self.read()[0],'report': report}
        return self.env.ref('hostel_management.hostel_room_report').report_action(None,data=data)
