# Migration Plan to Odoo 18.0

## `website_sale_show_variants`

The goal of this backport module in Odoo 16.0 is to replicate the "Show Variants" toggle
functionality inside dynamic product snippets, which is natively included in Odoo 18.0.

Because this functionality will be absorbed by the Odoo core in version 18.0, the
migration strategy is simple: **Graceful Deletion**.

### 1. Data Compatibility Checklist

- This module relies entirely on QWeb parameters injected into the Website Builder JS
  context.
- **No custom database models** were created or altered.
- **No custom fields** were added to `product.template` or `product.product`.
- The state of the dynamic snippets (whether "show variants" is toggled or not) is saved
  in the block's `data-*` attributes within the `ir.ui.view` architecture, which Odoo's
  native upgrade scripts handle natively if the attributes match.

### 2. Migration Steps (16.0 -> 17.0 -> 18.0)

For the eventual upgrade loop in 2027:

#### 16.0 to 17.0

This module may still be required in 17.0 if Odoo 17.0 does not natively include the
feature. If an upgrade to 17.0 happens before 18.0, carry this module over via a simple
version bump. No data migration scripts are required.

#### 17.0 to 18.0

1. **Uninstall Module**: Before running the standard Odoo 18 upgrade process, you must
   uninstall this `website_sale_show_variants` module.
2. **Remove from Repository**: Remove the module's folder from your `odoo_modules`
   repository entirely and commit the change to ensure it is not loaded into the Odoo 18
   path.
3. **Automatic Absorption**: Since the HTML `data-` attributes saved in the DOM of the
   snippets in the database perfectly match those that Odoo 18 standard features expect
   (e.g., `data-show-variants="true"`), the native v18 functionality will read the state
   previously set by this custom module without any interaction needed.

### 3. Fail-Safes

If for some reason the `data-` attributes are stripped during a major version upgrade,
the only consequence is that the snippets will default back to the Odoo 18.0 standard
behavior for variants. The end user logic will not break, and editors can simply
re-toggle the option on their website pages.
