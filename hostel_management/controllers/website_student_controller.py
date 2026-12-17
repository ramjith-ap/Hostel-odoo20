from odoo import http
from odoo.http import request, Controller


class WebsiteStudentForm(http.Controller):
    @http.route('/website/student/form', type='http', auth='public', website=True)
    def student_form(self, **kw):
        """Render the student creation form"""
        rooms = request.env['hostel.room'].sudo().search([('status','!=','full')])
        datas = {
            'rooms': rooms, }
        return request.render('hostel_management.student_form_template',datas)
    # @http.route('/website/student/create', type='http', auth='public', methods=['POST'], website=True, csrf=True)
    # def create_student(self, **post):
    #     """Handle form submission and create a new student"""
    #     emails=self.env['hostel.students'].search([('email', '!=', False)]).mapped('email')
    #     name = post.get('name')
    #     email = post.get('email')
    #     phone = post.get('phone')
    #     rooms = post.get('room')
    #
    #     if not name:
    #         # If name is missing, redirect back to form with an error message
    #         return request.render('hostel_management.student_form_template', {
    #             'error': 'Name is required!'
    #         })
    #     if not rooms:
    #         return request.render('hostel_management.student_form_template', {'error': 'Room is required!'})
    #     if email in emails:
    #         # return request.redirect('/website/student/form',qcontext:{'error': 'Email already exists!'})
    #         return request.render('hostel_management.student_form_template', {'redirect_url': '/website/student/form', 'error': 'Email already exists!'})
    #
    #     request.env['hostel.students'].sudo().create({
    #         'name': name,
    #         'email': email or False,
    #         'phone': phone or False,
    #         'room_id':int(rooms)
    #     })
    #
    #     return request.render('hostel_management.student_success_template')

    @http.route('/rpc/test/jsonrpc', type='jsonrpc', auth='user',
                methods=['POST'])
    def test_jsonrpc(self, room):
        room_id=self.env['hostel.room'].sudo().browse(int(room))
        total_rent=room_id.total_rent
        facility_list=[]
        for facility in room_id.room_facilities_ids:
            facility_list.append(facility.name)
        return {
            "status": "success",
            "facilities":facility_list,
            "total_rent":total_rent,
            "message": f"Hello {room}, RPC is working in Odoo 19 "
        }

    @http.route('/rpc/create/student', type='jsonrpc', auth='user',
                methods=['POST'])
    def create_student(self, room,name,phone,email):
        emails = self.env['hostel.students'].search(
            [('email', '!=', False)]).mapped('email')
        if email in emails:
            return {
                'status': 'fail',}
        else:
            request.env['hostel.students'].sudo().create({
                        'name': name,
                        'email': email or False,
                        'phone': phone or False,
                        'room_id':int(room)
                    })

            return {
                'status': 'success',}
