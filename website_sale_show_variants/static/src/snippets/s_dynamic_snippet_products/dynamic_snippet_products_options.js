/** @odoo-module **/

import DynamicSnippetProductsOptions from "website_sale.s_dynamic_snippet_products_options";
import {patch} from "@web/core/utils/patch";

patch(
    DynamicSnippetProductsOptions.prototype,
    "website_sale_show_variants.dynamic_snippet_products_options",
    {
        /**
         * @override
         */
        async _setOptionsDefaultValues() {
            await this._super(...arguments);
            this._setOptionValue("showVariants", true);
        },
    }
);
