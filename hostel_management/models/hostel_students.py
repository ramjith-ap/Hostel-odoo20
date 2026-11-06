import datetime

from odoo import api, fields, models
from odoo.exceptions import UserError


class Hostel_Students(models.Model):
    _name = 'hostel.students'
    _description = 'Hostel Students'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _inherits = {'res.partner': 'partner_id'}

    code = fields.Char(string='Code',
                               default=lambda self: ('New'),
                               tracking=True,
                               readonly=True,)
    photo = fields.Image(readonly=False,)
    amount = fields.Float(string='Amount',
                          tracking=True,
                          help='Amount Pending')
    invoice_status = fields.Selection([('paid', 'Paid'),
                                       ('pending', 'Pending')],
                                      string=' Invoice Status',
                                      tracking=True,
                                      help=' Invoice Status')
    dob = fields.Date(string='Date of Birth',
                      tracking=True,
                      default=datetime.date.today(),
                      help='Date of Birth Of Student')
    age = fields.Integer(string='Age',
                         readonly=True,
                         compute='_compute_age',
                         tracking=True,
                         help='Age (Auto-Calculated from dob)')
    room_id = fields.Many2one('hostel.room',
                              string='Room',
                              readonly=True,
                              tracking=True,
                              help='Room where this student belongs to')
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')],
                              string='Gender',
                              tracking=True,
                              help='Gender of student')
    date_joined = fields.Date(string='Date Joined',
                              tracking=True,
                              help='Date of Joining')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 tracking=True,
                                 help='Company ')
    partner_id = fields.Many2one(comodel_name='res.partner',
                                 required=True,
                                 string='Partner',
                                 ondelete='cascade',
                                 tracking=True,
                                 help='Partner')

    @api.model_create_multi
    def create(self, vals):
        for val in vals:
            if val.get('code',('New')) == ('New'):
                val['code'] = (self.env['ir.sequence']
                                       .next_by_code('hostel.student'))
        return super(Hostel_Students, self).create(vals)

    @api.depends('dob')
    def _compute_age(self):
        for record in self:
            if record.dob:
                record.age = fields.Date.today().year - record.dob.year
                if fields.Date.today().month < record.dob.month:
                    record.age = record.age - 1
            else:
                raise UserError("Please enter a valid date of birth")

    @api.depends('partner_id.name', 'code')
    def _compute_display_name(self):
        for record in self:
            name = record.code
            if record.partner_id.name:
                name = name +f" -{record.partner_id.name}"
            record.display_name = name
