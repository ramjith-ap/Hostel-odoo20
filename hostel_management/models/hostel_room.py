from odoo import fields, models, api


class Hostel_Room(models.Model):
    _name = 'hostel.room'
    _description = 'Hostel Room'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'number'

    name = fields.Char(string='Name', tracking=True, help='Room Name')
    number = fields.Char(string='Number',
                              tracking=True,
                              default=lambda self: ('New'),
                              help='Room Number',readonly=True)
    type = fields.Char(string='Type',
                            tracking=True,
                            help='Room Type')
    number_of_beds = fields.Integer(string='Number of Beds',
                                    tracking=True,
                                    help='Number of Beds')
    base_rent = fields.Monetary(string='Base Rent',
                               tracking=True,
                               help='Base Rent')
    room_facilities_ids = fields.Many2many('hostel.facility',
                                           string='Facilities',
                                           tracking=True,
                                           help='Facility Used in room')
    status = fields.Selection([('empty', 'Empty'),
                               ('partial', 'Partial'),
                               ('full', 'Full')],
                              string='Status',
                              tracking=True,
                              help='Status')
    student_ids = fields.One2many('hostel.students',
                                  'room_id',
                                  string='Students in room',
                                  tracking=True,
                                  help='Students in room ')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 tracking=True,
                                 help='Company ')
    currency_id = fields.Many2one('res.currency',
                                  string='Currency',
                                  related='company_id.currency_id',
                                  help='Currency ')

    @api.model_create_multi
    def create(self, vals):
        for val in vals:
            if val.get('number', ('New')) == ('New'):
                val['number'] = (self.env['ir.sequence']
                                      .next_by_code('hostel.room'))
        return super(Hostel_Room, self).create(vals)
