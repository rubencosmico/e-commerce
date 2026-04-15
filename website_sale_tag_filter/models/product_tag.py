###############################################################################
# For copyright and license notices, see __manifest__.py file in root directory
###############################################################################
from odoo import api, fields, models, tools


class ProductTagCategory(models.Model):
    _name = "product.tag.category"
    _description = "Product Tag Category"
    _order = "sequence, id"

    name = fields.Char(
        required=True,
        translate=True,
    )
    sequence = fields.Integer(
        default=10,
    )
    product_tag_ids = fields.One2many(
        comodel_name="product.tag",
        inverse_name="category_id",
        string="Product Tags",
    )


class ProductTag(models.Model):
    _name = "product.tag"
    _inherit = ["product.tag", "website.multi.mixin"]

    category_id = fields.Many2one(
        comodel_name="product.tag.category",
        string="Category",
        index=True,
    )
    visible_on_ecommerce = fields.Boolean(
        string="Visible on eCommerce",
        default=True,
    )
    sequence = fields.Integer(
        default=10,
    )
    image = fields.Image(
        max_width=200,
        max_height=200,
    )
    ecommerce_color = fields.Char(
        string="eCommerce Color",
        default="#3C3C3C",
    )

    @api.model
    @tools.ormcache("self.env.uid", "website_id")
    def _get_tag_to_product_mapping(self, website_id=None):
        """Returns {tag_id: set(product_tmpl_ids)}"""
        mapping = {}
        templates = self.env["product.template"].search_read(
            [("product_tag_ids", "!=", False)], ["product_tag_ids"]
        )
        for tmpl in templates:
            for tag_id in tmpl["product_tag_ids"]:
                mapping.setdefault(tag_id, set()).add(tmpl["id"])

        variants = self.env["product.product"].search_read(
            [("additional_product_tag_ids", "!=", False)],
            ["additional_product_tag_ids", "product_tmpl_id"],
        )
        for variant in variants:
            tmpl_id = variant["product_tmpl_id"][0]
            for tag_id in variant["additional_product_tag_ids"]:
                mapping.setdefault(tag_id, set()).add(tmpl_id)

        return mapping

    def _clear_mapping_cache(self):
        type(self)._get_tag_to_product_mapping.clear_cache(self.env["product.tag"])
