{
    'name': 'Hostel Website',
    'depends': ['base',],
    'description': "Hostel website module",
    'version': '20.0.1.0.0',
    'license': 'LGPL-3',
    'author': 'RMJ',
    'installable': True,
    'data': ['data/hostel_website_data.xml',
             ],
'assets':{
        'web.assets_frontend':
                    ['hostel_website/static/src/js/room_details.js']
            }
}