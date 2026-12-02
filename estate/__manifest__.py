{
    'name': 'estate',
    'application': True,
    'sequence': 5,
    'depends': ['base'],
    'author': 'ramu',
    'data': [
        'security/ir.access.csv',
        'views/estate_property_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_property_tag.xml',
        'views/estate_property_offers_view.xml',
    ]
}
