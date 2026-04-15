###############################################################################
# For copyright and license notices, see __manifest__.py file in root directory
###############################################################################
"""Website Snippet Filter models."""
from functools import partial

from odoo import models


class WebsiteSnippetFilter(models.Model):
    """Extension for website.snippet.filter to manage variants visibility."""

    _inherit = "website.snippet.filter"

    def _prepare_values(self, limit=None, search_domain=None):
        """Adds support for hide_variants in the search domain."""
        hide_variants = False
        if search_domain:
            for leaf in search_domain:
                is_hide = leaf == "hide_variants" or (
                    isinstance(leaf, (tuple, list)) and leaf[0] == "hide_variants"
                )
                if is_hide:
                    hide_variants = True
                    search_domain = list(search_domain)
                    search_domain.remove(leaf)
                    break
        product_limit = limit or self.limit
        if hide_variants:
            self = self.with_context(hide_variants=True, product_limit=product_limit)
        update_limit_cache = False
        stored_limit = self.limit
        if hide_variants and self.model_name == "product.product":
            update_limit_cache = partial(
                self.env.cache.set,
                record=self,
                field=self._fields["limit"],
            )
            limit = product_limit**2
            update_limit_cache(value=limit)
        res = super()._prepare_values(
            limit=limit,
            search_domain=search_domain,
        )
        if update_limit_cache:
            update_limit_cache(value=stored_limit)

        return res

    def _filter_records_to_values(self, records, is_sample=False):
        """Processes records and applies hide_variants logic."""
        hide_variants = self.env.context.get("hide_variants") and hasattr(
            records, "product_tmpl_id"
        )
        if hide_variants:
            product_limit = self.env.context.get("product_limit") or self.limit
            unique_products = self.env["product.product"]
            seen_tmpl_ids = set()
            for p in records:
                if p.product_tmpl_id.id not in seen_tmpl_ids:
                    unique_products |= p
                    seen_tmpl_ids.add(p.product_tmpl_id.id)
                if len(unique_products) >= product_limit:
                    break
            records = unique_products
        res_products = super()._filter_records_to_values(records, is_sample)
        if self.model_name == "product.product":
            for res_product in res_products:
                product = res_product.get("_record")
                if not is_sample and product:
                    if product.is_product_variant:
                        res_product.update(product._get_combination_info_variant())
                    else:
                        res_product.update(product._get_combination_info())
                    if hasattr(records, "env") and records.env.context.get(
                        "add2cart_rerender"
                    ):
                        res_product["_add2cart_rerender"] = True
        return res_products
