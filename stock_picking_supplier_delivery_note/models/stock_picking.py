from odoo import fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    delivery_note_supplier_number = fields.Char(
        string="Supplier Delivery Note Number",
        copy=False,
        index=True,
        states={
            "done": [("readonly", True)],
            "cancel": [("readonly", True)],
        },
        help="Reference printed on the physical delivery note received from the supplier.",
    )

