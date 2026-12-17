{
    'name': 'Hostel Management',
    'depends': ['base', 'mail','sale','account','base_automation',],
    'description': "New module for managing hostels",
    'version': '20.0.1.0.0',
    'license': 'LGPL-3',
    'author': 'RMJ',
    'application': True,
    'installable': True,
    'auto_install': False,
    'data': [
        'security/groups.xml',
        'security/ir.access.csv',
        'data/ir_sequence_data.xml',
        'data/product_product_data.xml',
        'data/ir_actions_server_data.xml',
        'data/mail_activity_type_data.xml',
        'reports/report_hostel_management_template.xml',
        'reports/ir_actions_report.xml',
        'data/mail_template.xml',
        'data/ir_cron_data.xml',
        'views/hostel_facilities_views.xml',
        'views/hostel_room_views.xml',
        'views/hostel_student_views.xml',
        'views/hostel_leave_request_views.xml',
        'views/res_partner_views.xml',
        'views/account_move_views.xml',
        'views/hostel_cleaning_service_views.xml',
        'views/res_config_settings_views.xml',
        'wizard/allot_room_wizard_views.xml',
        'wizard/hostel_report_wizard_views.xml',
        'views/student_form.xml',
        'views/hostel_menu.xml',],
    'demo': [
        'demo/demo_facilities.xml',
    ],
    'assets':{
        'web.assets_backend':
                    ['hostel_management/static/src/js/action_manager.js'],
        'web.assets_frontend':
                    ['hostel_management/static/src/js/room_details.js']
            }

}
