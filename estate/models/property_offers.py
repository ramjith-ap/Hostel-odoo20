from odoo import fields, models,api
from dateutil.relativedelta import relativedelta

from odoo.exceptions import UserError


class PropertyOffers(models.Model):
    ''''''
    _name = 'property.offers'
    _description = 'Property Offers'
    _order = "price desc"



    price = fields.Float(string='Price')
    status = fields.Selection([('accepted','Accepted'),('rejected','Rejected')])
    partner_id = fields.Many2one(comodel_name='res.partner',string='Partner')
    property_id = fields.Many2one(comodel_name='estate.properties',string='Property')
    deadline_offer = fields.Datetime(string='Deadline Offer',compute='compute_deadline',inverse='inverse_deadline')
    # create_date = fields.Date(string='Create Date', default=fields.Date.today() )
    validity = fields.Integer(string='Validity',default=7)
    property_type_id = fields.Many2one(related='property_id.property_type')

    _check_offer_price = models.Constraint(
        'CHECK(price > 0.00)',
        'The Offer  price must be positive.',
    )

    @api.depends('create_date', 'validity')
    def compute_deadline(self):
        for record in self:
            if  record.create_date:
                val = record.validity
                record.deadline_offer = relativedelta(days=val) + record.create_date
            else:
                val = record.validity
                record.deadline_offer = relativedelta(days=val) + fields.Datetime.now().date()


    def inverse_deadline(self):
        for record in self:
            record.validity = (record.deadline_offer - record.create_date).days

    def accept_offer_action(self):
        for record in self:
            if 'accepted' not in record.property_id.offer_id.mapped('status'):
                record.status = 'accepted'
                record.property_id.buyer = record.partner_id.id
                record.property_id.selling_price = record.price
                record.property_id.status = 'Offer Accepted'

            else:
                raise UserError("1 offer is already accepted")



    def refuse_offer_action(self):
        for record in self:
            record.status = 'rejected'
            print(self)


