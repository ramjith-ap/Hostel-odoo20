import { Component, onMounted } from "@odoo/owl";
import { renderToElement } from "@web/core/utils/render";
import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
console.log('js loaded')

export class RoomDetails extends Interaction {
    static selector = ".student-container";
    dynamicContent = {
        "select[name='room']": { "t-on-change": this.onRoomChange },
        "#input_btn": { "t-on-click": this.onCreateButton },
    };

    async onRoomChange(){
    let room_val=document.querySelector("#room_id").value;
    let div=document.querySelector(".room-dependent")
    if(room_val){
           const result = await rpc("/rpc/test/jsonrpc", {
               room: room_val,
           });
           this.message = result.message;
           document.getElementById('facility_in').value = result.facilities;
           document.getElementById('room_total_rent').value = result.total_rent;
           div.hidden = false;
       }
    else{
        div.hidden = true;
    }
    }
    async onCreateButton(){
        let name_val=document.querySelector("#name_data").value;
        let email_val=document.querySelector("#email_data").value;
        let phone_val=document.querySelector("#phone_data").value;
        let room_val=document.querySelector("#room_id").value;
        const result = await rpc("/rpc/create/student", {
               room: room_val,
               name: name_val,
               email: email_val,
               phone: phone_val,
           });
        if(result.status === "success"){
            renderToElement("student_success_template");
            // window.location.href = "/dashboard";

        }


    }





    }

registry.category("public.interactions").add("hostel_managment.room_details", RoomDetails);
