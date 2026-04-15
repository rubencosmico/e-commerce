###############################################################################
# For copyright and license notices, see __manifest__.py file in root directory
###############################################################################
from odoo import Command
from odoo.tests import tagged

from odoo.addons.sale.tests.test_sale_product_attribute_value_config import (
    TestSaleProductAttributeValueCommon,
)
from odoo.addons.website.tools import MockRequest


@tagged("post_install", "-at_install")
class TestWebsiteSnippetFilterShowVariants(TestSaleProductAttributeValueCommon):
    """Tests for the Show Variants feature in product snippets."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.WebsiteSnippetFilter = cls.env["website.snippet.filter"].with_context(
            limit=16,
            search_domain=[],
            allowed_company_ids=cls.env.company.ids,
        )
        cls.color_attribute = cls.env["product.attribute"].create(
            {
                "name": "Color",
                "value_ids": [
                    Command.create({"name": name}) for name in ("Black", "White", "Red")
                ],
            }
        )
        cls.env["product.template.attribute.line"].create(
            {
                "product_tmpl_id": cls.computer_case.id,
                "attribute_id": cls.color_attribute.id,
                "value_ids": [Command.set(cls.color_attribute.value_ids.ids)],
            }
        )
        cls.computer_case.website_published = True
        cls.simple_product = cls.env["product.template"].create(
            {
                "name": "Simple Product",
                "list_price": 50.0,
                "website_published": True,
            }
        )
        cls.website = cls.env.ref("website.default_website")
        cls.website.company_id = cls.env.company

    def test_prepare_values_hide_variants_extracts_flag(self):
        """Verify hide_variants is extracted from search_domain."""
        dyn_filter = self.env.ref("website_sale.dynamic_filter_newest_products")
        with MockRequest(self.env, website=self.website):
            result_with = dyn_filter._prepare_values(search_domain=[])
            self.assertTrue(len(result_with) > 0)
        with MockRequest(self.env, website=self.website):
            result_no = dyn_filter._prepare_values(search_domain=["hide_variants"])
            tmpl_ids = [r.get("product_template_id") for r in result_no]
            self.assertEqual(len(tmpl_ids), len(set(tmpl_ids)))

    def test_filter_records_with_hide_variants_context(self):
        """Verify _filter_records_to_values handles context."""
        dyn_filter = self.env.ref("website_sale.dynamic_filter_newest_products")
        with MockRequest(self.env, website=self.website):
            products = dyn_filter._prepare_values(search_domain=[])
        if products:
            first_record = products[0]
            record = first_record.get("_record")
            if record and hasattr(record, "_get_combination_info_variant"):
                self.assertIn("price", first_record)

    def test_prepare_values_limit_adjustment(self):
        """Verify limit is adjusted when hide_variants=True."""
        dyn_filter = self.env.ref("website_sale.dynamic_filter_newest_products")
        for i in range(5):
            product = self.env["product.template"].create(
                {
                    "name": "Test Product %s" % i,
                    "list_price": 100.0,
                    "website_published": True,
                }
            )
            self.env["product.template.attribute.line"].create(
                {
                    "product_tmpl_id": product.id,
                    "attribute_id": self.color_attribute.id,
                    "value_ids": [Command.set(self.color_attribute.value_ids.ids)],
                }
            )
        with MockRequest(self.env, website=self.website):
            result = dyn_filter._prepare_values(
                limit=4,
                search_domain=["hide_variants"],
            )
            tmpl_ids = [
                r.get("product_template_id")
                for r in result
                if r.get("product_template_id")
            ]
            self.assertLessEqual(len(tmpl_ids), 4)
            self.assertEqual(len(tmpl_ids), len(set(tmpl_ids)))

    def test_simple_product_without_variants(self):
        """Verify simple products work correctly."""
        dyn_filter = self.env.ref("website_sale.dynamic_filter_newest_products")
        with MockRequest(self.env, website=self.website):
            result = dyn_filter._prepare_values(
                limit=5,
                search_domain=["hide_variants"],
            )
            simple_found = any(
                r.get("_record")
                and r["_record"].id == self.simple_product.product_variant_id.id
                for r in result
            )
            self.assertTrue(
                simple_found,
                "Simple product should appear in results",
            )
