###############################################################################
# For copyright and license notices, see __manifest__.py file in root directory
###############################################################################
from odoo import api, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.model
    def _search_get_detail(self, website, order, options):
        result = super()._search_get_detail(website, order, options)
        tags = options.get("tags")
        if tags:
            if isinstance(tags, str):
                tags = [int(t) for t in tags.split(",") if t.isnumeric()]
            elif isinstance(tags, (list, tuple)):
                tags = [int(t) for t in tags if str(t).isnumeric()]
            if tags:
                mapping = self.env["product.tag"]._get_tag_to_product_mapping(
                    website_id=website.id
                )
                tags_recordset = self.env["product.tag"].browse(tags)
                tags_by_category = {}
                for tag in tags_recordset:
                    cat_id = tag.category_id.id
                    if cat_id not in tags_by_category:
                        tags_by_category[cat_id] = self.env["product.tag"]
                    tags_by_category[cat_id] |= tag

                category_sets = [
                    set().union(*(mapping.get(tag.id, set()) for tag in cat_tags))
                    for cat_tags in tags_by_category.values()
                ]
                filtered_ids = (
                    set.intersection(*category_sets) if category_sets else None
                )
                if filtered_ids is not None:
                    result["base_domain"].append([("id", "in", list(filtered_ids))])
                else:
                    result["base_domain"].append([("id", "=", 0)])
        return result

    @api.model_create_multi
    def create(self, vals_list):
        res = super().create(vals_list)
        if any("product_tag_ids" in v for v in vals_list):
            self.env["product.tag"]._clear_mapping_cache()
        return res

    def write(self, vals):
        res = super().write(vals)
        if "product_tag_ids" in vals:
            self.env["product.tag"]._clear_mapping_cache()
        return res

    def unlink(self):
        self.env["product.tag"]._clear_mapping_cache()
        return super().unlink()
