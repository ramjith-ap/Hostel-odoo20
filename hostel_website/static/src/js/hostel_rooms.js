/** @odoo-module */
import { renderToElement } from "@web/core/utils/render";
import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
export class HostelRoom extends Interaction {
    static selector = ".room_section";
   async willStart() {
       console.log("c call gone")
       const d=new Date()
       const result = await rpc('/get_hostel_rooms', {});
       if (result) {
           this.el.replaceChildren(renderToElement("hostel_website.rooms_data", {result: result,datetime:d.getTime()}));
       }
   }}

registry.category("public.interactions").add("hostel_website.hostel_rooms",HostelRoom);
export class HostelRoomDetails extends Interaction {
    static selector = "#room_detail_div";
    dynamicContent = {
        "#register_btn": {"t-on-click": this.onRegisterClick},

    };

    start() {
        console.log("Hostel Room Start");
    }

     async onRegisterClick() {
        let room = document.querySelector("#id_span").innerHTML;
        window.location.href = ("/website/student/form/from_details/"+room);
        console.log(room);

    }
}

registry.category("public.interactions").add("hostel_website.hostel_rooms_details",HostelRoomDetails);
