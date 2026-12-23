{
    'name': 'Hostel Website',
    'depends': ['base','web','website'],
    'description': "Hostel website module",
    'version': '20.0.1.0.0',
    'license': 'LGPL-3',
    'author': 'RMJ',
    'installable': True,
    'data': [
             'data/hostel_website_data.xml',
             'data/website_portal_templates.xml',
             'views/snippet/rooms_template.xml',
             'views/snippet/room_details_template.xml',
             'views/portal_leave_template.xml',
             ],
'assets':{
        'web.assets_frontend':
                    ['hostel_website/static/src/js/hostel_website_manager.js',
                     'hostel_website/static/src/js/hostel_rooms.js',
                     'hostel_website/static/src/xml/rooms_highlight_content.xml',
                     ]
            }
}