import datetime

from odoo import api, fields, models
from odoo.exceptions import UserError



class Hostel_Students(models.Model):
    _name = 'hostel.students'
    _description = 'Hostel Students'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _inherits = {'res.partner':'partner_id'}



    # student_id = fields.Many2one()
    name = fields.Char(string='Name')
    student_code= fields.Char(string='Student Code',default='New')
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    address = fields.Char(string='Address')
    photo = fields.Image(readonly=False)
    amount=fields.Float(string='Amount')
    invoice_status = fields.Selection([('paid','Paid'),('pending','Pending')] ,string='Status')
    dob = fields.Date(string='Date of Birth',default=datetime.date.today())
    age = fields.Integer(string='Age',readonly=True,compute='_compute_age')
    room_id = fields.Many2one('hostel.room',string='Room',readonly=True)
    gender = fields.Selection([('male','Male'),('female','Female')] ,string='Gender')
    date_joined = fields.Date(string='Date Joined')
    company_id = fields.Many2one('res.company',string='Company',default=lambda self: self.env.company)
    partner_id = fields.Many2one(comodel_name='res.partner',required="False",ondelete='cascade')


    @api.model_create_multi
    def create(self, vals):
        for val in vals:
            if val.get('student_code') == ('New'):
                val['student_code'] = self.env['ir.sequence'].next_by_code('hostel.student')
        return super(Hostel_Students, self).create(vals)

    @api.depends('dob')
    def _compute_age(self):
        for record in self:
            if  record.dob:
              record.age = fields.Date.today().year-record.dob.year
            else:
                raise UserError("Please enter a valid date of birth")


