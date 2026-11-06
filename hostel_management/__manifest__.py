{
    'name': 'Hostel Management',
    'depends': ['base','mail'],
    'description': "New module for managing hostels",
    'version': '20.0.1.0.0',
    'license': 'LGPL-3',
    'author': 'RMJ',
    'application': True,
    'installable': True,
    'data': [
        'security/ir.access.csv',
        'data/ir_sequence_data.xml',
        'views/hostel_facilities_views.xml',
        'views/hostel_student_views.xml',
        'views/hostel_room_views.xml',
        'views/hostel_menu.xml'],
    'demo': [
        'data/demo_facilities.xml',
    ]

}

