"""module to represent wizard model"""
from  odoo import fields,models

class AllotRoom(models.TransientModel):
    """Class to represent wizard model"""
    _name = 'allot.room'
    _description = 'Allot Room'

    room_id = fields.Many2one('hostel.room',string='Room',
                              domain=[('status', '!=', 'full')],required=True,
                              check_company=True)
    student_id=fields.Many2one('hostel.students',string='Student',)
    joining_date = fields.Date(string='Joining Date',required=True,
                               default=fields.Date.today())
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 help='Company ')


    def save_button_action(self):
        """Method create save button action"""
        for record in self:
            record.student_id.room_id = record.room_id
            record.student_id.room_id.message_post(
                body="New student is allotted to this room")
            record.student_id.assigned_date=record.joining_date
