from odoo import http
from odoo.http import request, Controller


class WebsiteStudentForm(http.Controller):
    @http.route('/website/student/form', type='http', auth='public', website=True)
    def student_form(self, **kw):
        """Render the student creation form"""
        rooms = request.env['hostel.room'].sudo().search([('status','!=','full')])
        datas = {
            'rooms': rooms, }
        return request.render('hostel_website.student_form_template',datas)
    @http.route('/website/student/create', type='http', auth='public', methods=['POST'], website=True, csrf=True)
    def create_student(self, **post):
        """Handle form submission and create a new student"""
        all_rooms = request.env['hostel.room'].sudo().search(
            [('status', '!=', 'full')])
        emails=self.env['hostel.students'].sudo().search([('email', '!=', False)]).mapped('email')
        name = post.get('name')
        email = post.get('email')
        phone = post.get('phone')
        rooms = post.get('room')

        if not name:
            # If name is missing, redirect back to form with an error message
            return request.render('hostel_website.student_form_template', {
                'error': 'Name is required!'
            })
        if not rooms:
            return request.render('hostel_website.student_form_template', {'error': 'Room is required!'})
        if email in emails:
            # return request.redirect('/website/student/form',local=True)
            return request.render('hostel_website.student_form_template', {'name':name,
                                                                              'error': 'Email already exists!',
                                                                              'email':email,'phone':phone,
                                                                              'rooms':all_rooms,'selected_room':int(rooms)},)

        student=request.env['hostel.students'].sudo().create({
            'name': name,
            'email': email or False,
            'phone': phone or False,
            'room_id':int(rooms)
        })
        data={'student_code':student.code,
              'room_number':student.room_id.number,}

        return request.render('hostel_website.student_success_template',data)

    @http.route('/rpc/test/jsonrpc', type='jsonrpc', auth='user',
                methods=['POST'])
    def test_jsonrpc(self, room):
        """json rpc call to fetch and return rooms """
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
#
class WebsiteRoom(http.Controller):
    @http.route('/get_hostel_rooms', auth="public", type='jsonrpc',
                website=True)
    def get_hostel_room(self):
        """Get the rooms for the snippet."""
        rooms = request.env[
            'hostel.room'].sudo().search_read([('status', '!=', 'full')],fields=['number', 'id','image'],
        limit=8)
        values = {
            'rooms': rooms,
        }
        return values

    @http.route('/website/room/<int:room_id>', type='http', auth='public',
                website=True)
    def hostel_room_details(self, room_id):
        """method to fetch and send specific room details"""
        room=request.env['hostel.room'].sudo().browse(room_id)
        attachments=request.env['ir.attachment'].sudo().search([('res_model','=','hostel.room'),('res_id','=',room_id)])
        return request.render('hostel_website.room_details_template', {'room': room,'attachments':attachments})

    @http.route('/website/student/form/from_details/<int:room_id>', auth="public", type='http',
                website=True)
    def get_room_default(self,room_id):
        """Get the rooms for the snippet."""
        all_rooms = request.env['hostel.room'].sudo().search(
            [('status', '!=', 'full')])
        print(room_id)
        return request.render('hostel_website.student_form_template',{'rooms':all_rooms,'selected_room':int(room_id)})