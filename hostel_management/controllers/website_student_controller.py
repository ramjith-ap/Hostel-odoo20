from odoo import http
from odoo.http import request
class WebsiteStudentForm(http.Controller):
    @http.route('/website/student/form', type='http', auth='public', website=True)
    def student_form(self, **kw):
        """Render the student creation form"""
        rooms = request.env['hostel.room'].sudo().search([('status','!=','full')])
        datas = {
            'rooms': rooms, }
        return request.render('hostel_management.student_form_template',datas)
    @http.route('/website/student/create', type='http', auth='public', methods=['POST'], website=True, csrf=True)
    def create_student(self, **post):
        """Handle form submission and create a new student"""
        name = post.get('name')
        email = post.get('email')
        phone = post.get('phone')
        rooms = post.get('room')

        if not name:
            # If name is missing, redirect back to form with an error message
            return request.render('hostel_management.student_form_template', {
                'error': 'Name is required!'
            })
        if not rooms:
            return request.render('hostel_management.student_form_template', {'error': 'Room is required!'})
        request.env['hostel.students'].sudo().create({
            'name': name,
            'email': email or False,
            'phone': phone or False,
            'room_id':int(rooms)

        })

        return request.render('hostel_management.student_success_template')
