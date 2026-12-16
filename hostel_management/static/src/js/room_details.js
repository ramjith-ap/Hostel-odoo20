import { Interaction } from "@website/js/content/interaction";
import { registry } from "@web/core/registry";
console.log('hiiiiiiii')
export class TodoListInteraction extends Interaction {


}

registry.category("public.interactions").add("hostel_managment.key_name", TodoListInteraction);
