"""This module represent a model for a hostel facility leave request"""
from odoo import api, fields, models
from odoo.exceptions import UserError

class HostelLeaveRequest(models.Model):
    """this class represent leave request model"""
    _name = 'hostel.leave.request'
    _description = 'Hostel Leave Request'
    _rec_name = 'student_id'
    _inherit = ['mail.thread', 'mail.activity.mixin']



    student_id = fields.Many2one('hostel.students',string='Student',
                                 required=True)
    from_date = fields.Date(string='From Date',required=True)
    to_date = fields.Date(string='To Date',required=True)
    status = fields.Selection([('new','New'),('approved','Approved'),
                               ('rejected','Rejected'),('cancelled','Cancelled')
                               ],string='Status',tracking=True,default='new')
    leave_type = fields.Selection([('home visit','Home Visit'),
                                   ('medical','Medical'),('personal','Personal')
                                      ,('other','Other')],string='Type')


    def approve_button_action(self):
        """ approve the leave request """
        for record in self:
            record.status = 'approved'


    def reject_button_action(self):
        """ reject the leave request """
        for record in self:
            record.status = 'rejected'


    @api.constrains('from_date')
    def _check_from_date(self):
        for record in self:
            if record.from_date < fields.Date.today():
                raise UserError("Please enter a valid date")

    @api.constrains('to_date')
    def _check_to_date(self):
        for record in self:
            if record.to_date < record.from_date:
                raise UserError("Please enter a valid date")



