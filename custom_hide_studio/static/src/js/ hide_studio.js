/** @odoo-module */

import { session } from "@web/session";
import { patch } from "@web/core/utils/patch";
import { WebClient } from "@web/webclient/webclient";

patch(WebClient.prototype, {
    async setup() {
        await super.setup(...arguments);
        
        const hasGroup = await session.user_has_group('custom_hide_studio.group_show_studio_button');
        
        if (!hasGroup) {
            const checkStudioButton = () => {
                const studioButton = document.querySelector('.o_studio_navbar_item');
                if (studioButton) {
                    studioButton.style.display = 'none';
                } else {
                    // If not found, try again shortly
                    setTimeout(checkStudioButton, 100);
                }
            };
            checkStudioButton();
        }
    }
});