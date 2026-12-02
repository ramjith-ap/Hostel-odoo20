from odoo import fields, models, api

class PropertyTags(models.Model):
    _name = 'property.tags'
    _description = 'Property Tags'
    _order = "name"

    name = fields.Char( string="Tag Name",required=True)
    color =fields.Integer(string="Tag Color",required=True)

    _check_tag_name = models.Constraint(
        'unique (name)',
        'The Tag name must be unique.',
    )