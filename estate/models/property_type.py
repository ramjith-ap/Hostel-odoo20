from itertools import count

from odoo import fields, models, api


class PropertyType(models.Model):
    _name = 'property.type'
    _description = 'Property Type'
    _order = "name"


    name = fields.Char(string='Property Type',required=True)
    property_type_adress = fields.Char(string='Property Type Adress',required=True)
    property_id = fields.One2many( 'estate.properties', 'property_type')
    sequence = fields.Integer(string='Sequence',default=1)
    offer_id = fields.One2many( 'property.offers', 'property_type_id' ,string='Offer',)
    offer_count = fields.Integer(string='Offer Count', compute='compute_offer_count')

    _check_type_name = models.Constraint(
        'unique (name)',
        'The Property type must be unique.',
    )



    @api.depends('offer_id')
    def compute_offer_count(self):
        for record in self:
            record.offer_count = len(record.offer_id)

    # def action_get_vehicles_record(self):
    #     self.ensure_one()
    #     return {
    #         'type': 'ir.actions.act_window',
    #         'name': 'Vehicles',
    #         'view_mode': 'tree',
    #         'res_model': 'property.type',
    #         'domain': [('property_id', '=', self.id)],
    #         'context': "{'create': False}"
    #     }

