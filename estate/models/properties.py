

from odoo import fields, models, api
from dateutil.relativedelta import relativedelta
from odoo.exceptions import UserError
from odoo.exceptions import ValidationError

class Property(models.Model):
    _name = 'estate.properties'
    _description = 'Property'
    _order ="id desc"

    name = fields.Char(string='Property Name')
    description = fields.Text(string='Description')
    postcode = fields.Integer(string='Postcode')
    expected_price = fields.Float(string='Expected Price')
    bedrooms = fields.Integer(string='Bedrooms')
    facades = fields.Integer(string='Facades')
    gardens = fields.Boolean(string='Gardens',onchange='onchange_gardens')
    garden_orientation = fields.Selection([('Select','select'),('North','north'),('South','south')], string='Garden Orientation')
    availabe_from = fields.Datetime(string='Available from', default=fields.Datetime.now() + relativedelta(months=+3))
    selling_price = fields.Float(string='Selling Price',readonly=True )
    living_area = fields.Integer(string='Living Area')
    garage = fields.Boolean(string='Garage')
    garden_area = fields.Integer(string='Garden Area')
    total_area = fields.Integer(string='Total Area',compute='_compute_total_area',readonly=True)
    active = fields.Boolean(string='Active', default=True)
    status = fields.Selection([('New','new'),('Offer Recieved','offer recieved'),('Offer Accepted','offer accepted'),('Sold','sold'),('Cancelled','cancelled')],string='Status',default='New',copy=False)
    property_type = fields.Many2one('property.type',string='Property Type')
    sale_person = fields.Many2one('res.users',string='Sales Person',default=lambda self: self.env.user.id)
    buyer = fields.Many2one('res.partner',string='Buyer')
    property_tags = fields.Many2many('property.tags')
    offer_id = fields.One2many(comodel_name='property.offers',inverse_name='property_id',string='Offer')
    best_price = fields.Float(string='Best Price',compute='_compute_best_price')


    _check_expected_price = models.Constraint(
               'CHECK(expected_price >= 0.00)',
               'The expected price must be positive.',
    )



    @api.depends('living_area','garden_area')
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    @api.depends('offer_id.price')
    def _compute_best_price(self):
        for record in self:
            record.best_price =max(record.offer_id.mapped('price'),default='0.00')

    @api.onchange('gardens')
    def onchange_gardens(self):
        for record in self:
            if record.gardens:
                record.garden_area = 10
                record.garden_orientation = 'North'
            else:
                record.garden_area = 0
                record.garden_orientation = 'Select'

    def sold_button_action(self):
        for record in self:
            if record.status == 'Cancelled':
                raise UserError ("Even magicians can't sell cancelled property:) .")
            else:
                record.status = 'Sold'
                return True

    def cancel_button_action(self):
        for record in self:
            if record.status == 'Sold':
                raise UserError ("Even magicians can't Cancel Sold property:) .")
            else:
                record.status = 'Cancelled'
                return True

    @api.constrains('expected_price', 'selling_price')
    def check_selling_price_percentage(self):
        for record in self:
                if record.selling_price < record.expected_price * 0.9 and record.selling_price != 0:


                    raise ValidationError("Selling price cannot be below 90 % of expected price")
    @api.ondelete(at_uninstall=True)
    def new_unlink(self):
            if  self.status not in ['New','Cancelled']:
                 raise UserError (" can't delete property that has an offer:")
            # else:
            #      return True





    # @api.model
    # def create(self, vals):
    #     self.env['estate.properties'].browse(vals['offer_id']).check_granting()
    #     return super(Property, self).create(vals)
