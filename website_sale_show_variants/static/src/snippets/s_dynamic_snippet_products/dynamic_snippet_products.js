/** @odoo-module **/

import DynamicSnippetProducts from "website_sale.s_dynamic_snippet_products";
import {patch} from "@web/core/utils/patch";

patch(
    DynamicSnippetProducts.prototype,
    "website_sale_show_variants.dynamic_snippet_products",
    {
        /**
         * @override
         */
        _getSearchDomain() {
            const searchDomain = this._super.apply(this, arguments);
            if (
                !this.el.dataset.showVariants ||
                this.el.dataset.showVariants === "false"
            ) {
                searchDomain.push(["hide_variants", "=", true]);
            }
            return searchDomain;
        },
    }
);
