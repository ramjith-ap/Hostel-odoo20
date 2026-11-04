from odoo import api, fields, models



class Hostel_Students(models.Model):
    _name = 'hostel.students'
    _description = 'Hostel Students'
    _inherit = ['mail.thread', 'mail.activity.mixin']



    # student_id = fields.Many2one()
    name = fields.Char(string='Name')
    student_code= fields.Char(string='Student Code')
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    address = fields.Char(string='Address')
    photo = fields.Image(readonly=False)
    amount=fields.Float(string='Amount')
    invoice_status = fields.Selection([('paid','Paid'),('pending','Pending')] ,string='Status')
    dob = fields.Date(string='Date of Birth')
    age = fields.Integer(string='Age',readonly=True)
    room_id = fields.Many2one('hostel.room',string='Room',readonly=True)
    gender = fields.Selection([('male','Male'),('female','Female')] ,string='Gender')
    date_joined = fields.Date(string='Date Joined')
