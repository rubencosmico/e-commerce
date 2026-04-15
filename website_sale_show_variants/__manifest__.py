###############################################################################
#    Copyright (C) 2026-Today Comercial Filcor 2015, S.L.
#    <ruben@filcorcomercial.com>
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.
###############################################################################
{
    "name": "Website Sale - Show Variants Snippet",
    "version": "16.0.1.0.0",
    "category": "Website",
    "summary": "Backport: Show Variants option for product snippets"
    " (Odoo 18.0 → 16.0)",
    "author": "Filcor, Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/e-commerce",
    "license": "AGPL-3",
    "development_status": "Beta",
    "maintainers": ["rubencosmico"],
    "depends": ["website_sale"],
    "data": [
        "views/templates.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "website_sale_show_variants/static/src/snippets/"
            "s_dynamic_snippet_products/dynamic_snippet_products.js",
        ],
        "website.assets_editor": [
            "website_sale_show_variants/static/src/snippets/"
            "s_dynamic_snippet_products/"
            "dynamic_snippet_products_options.js",
        ],
    },
}
