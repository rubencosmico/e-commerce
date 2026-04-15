###############################################################################
# For copyright and license notices, see __manifest__.py file in root directory
###############################################################################
"""Product Variant models."""
from odoo import models


class ProductProduct(models.Model):
    """Extension for product.product to support hide_variants context."""

    _inherit = "product.product"

    def name_get(self):
        """Returns the template name if hide_variants context is active."""
        if self.env.context.get("hide_variants"):
            return [(p.id, p.product_tmpl_id.display_name) for p in self]
        return super().name_get()
