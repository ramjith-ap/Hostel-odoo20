{
    'name': 'Ativity on delayed PO',
    'depends': ['base','stock','purchase'],
    'description': "delayed po activity",
    'version': '20.0.1.0.0',
    'license': 'LGPL-3',
    'author': 'RMJ',
    'installable': True,
    'data': [
        'data/mail_activity_type_data.xml',
        'data/ir_cron_data.xml',
    ]
}