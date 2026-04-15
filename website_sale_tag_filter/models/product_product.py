###############################################################################
# For copyright and license notices, see __manifest__.py file in root directory
###############################################################################
from odoo import api, fields, models


class ProductProduct(models.Model):
    _inherit = "product.product"

    additional_product_tag_ids = fields.Many2many(
        comodel_name="product.tag",
        relation="product_tag_product_product_rel",
        column1="product_product_id",
        column2="product_tag_id",
        string="Additional Product Tags",
    )

    all_product_tag_ids = fields.Many2many(
        comodel_name="product.tag",
        string="All Product Tags",
        compute="_compute_all_product_tag_ids",
    )

    @api.depends("product_tmpl_id.product_tag_ids", "additional_product_tag_ids")
    def _compute_all_product_tag_ids(self):
        for product in self:
            product.all_product_tag_ids = (
                product.product_tmpl_id.product_tag_ids
                | product.additional_product_tag_ids
            )

    @api.model_create_multi
    def create(self, vals_list):
        res = super().create(vals_list)
        if any("additional_product_tag_ids" in v for v in vals_list):
            self.env["product.tag"]._clear_mapping_cache()
        return res

    def write(self, vals):
        res = super().write(vals)
        if "additional_product_tag_ids" in vals:
            self.env["product.tag"]._clear_mapping_cache()
        return res

    def unlink(self):
        self.env["product.tag"]._clear_mapping_cache()
        return super().unlink()
