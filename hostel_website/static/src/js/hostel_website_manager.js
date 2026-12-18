import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";

export class RoomDetails extends Interaction {
    static selector = "#student_container";
    dynamicContent = {
        "select[name='room']": { "t-on-change": this.onRoomChange },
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


    }

registry.category("public.interactions").add("hostel_website.room_details", RoomDetails);