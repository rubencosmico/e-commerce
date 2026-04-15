###############################################################################
# For copyright and license notices, see __manifest__.py file in root directory
###############################################################################
from odoo import http
from odoo.http import request
from odoo.osv import expression

from odoo.addons.website_sale.controllers.main import WebsiteSale


class WebsiteSaleTagFilter(WebsiteSale):
    def _get_search_options(
        self,
        category=None,
        attrib_values=None,
        pricelist=None,
        min_price=0.0,
        max_price=0.0,
        conversion_rate=1,
        **post
    ):
        options = super()._get_search_options(
            category=category,
            attrib_values=attrib_values,
            pricelist=pricelist,
            min_price=min_price,
            max_price=max_price,
            conversion_rate=conversion_rate,
            **post,
        )
        options["tags"] = post.get("tags")
        return options

    @http.route()
    def shop(
        self,
        page=0,
        category=None,
        search="",
        min_price=0.0,
        max_price=0.0,
        ppg=False,
        **post
    ):
        website = request.env["website"].get_current_website()
        filter_by_tags_enabled = website.is_view_active(
            "website_sale_tag_filter.filter_products_tags"
        )
        if filter_by_tags_enabled:
            tags = request.httprequest.args.getlist("tags")
            clean_tags = []
            for t in tags:
                if "," in str(t):
                    clean_tags.extend(
                        [x.strip() for x in str(t).split(",") if x.strip().isnumeric()]
                    )
                elif str(t).isnumeric():
                    clean_tags.append(str(t))
            if clean_tags:
                post["tags"] = clean_tags
            else:
                post["tags"] = []
        response = super().shop(
            page=page,
            category=category,
            search=search,
            min_price=min_price,
            max_price=max_price,
            ppg=ppg,
            **post,
        )
        if filter_by_tags_enabled:
            tags = post.get("tags") or []
            tags = {int(t) for t in tags}
            ProductTag = request.env["product.tag"]
            website_domain = website.website_domain()
            all_tags = ProductTag.search(
                expression.AND(
                    [
                        [
                            ("visible_on_ecommerce", "=", True),
                            "|",
                            (
                                "product_template_ids.website_published",
                                "=",
                                True,
                            ),
                            (
                                "product_product_ids.website_published",
                                "=",
                                True,
                            ),
                        ],
                        website_domain,
                    ]
                )
            )
            all_tags = all_tags.sorted(
                key=lambda t: (
                    t.category_id.sequence,
                    t.category_id.name or "",
                    t.sequence,
                )
            )
            response.qcontext.update(
                {
                    "all_tags": all_tags,
                    "tags": tags,
                    "tag_categories": all_tags.mapped("category_id").sorted("sequence"),
                }
            )
        return response
