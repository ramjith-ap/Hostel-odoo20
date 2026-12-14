import { registry } from "@web/core/registry";
import { download } from "@web/core/network/download";
console.log('js loaded');
registry.category("ir.actions.report handlers").add("xlsx",async function(action,options,env){
    console.log('js');

    if(action.report_type !== "xlsx"){
        return false;
    }
    env.services.ui.block();
    console.log('blocked');

    try{
        await download({
            url:"/xlsx_reports",
            data:action.data,
        });
    }finally{
        env.services.ui.unblock();
    }
    console.log('unblocked')
    return true;
});