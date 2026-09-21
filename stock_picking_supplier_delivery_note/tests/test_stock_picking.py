from odoo.tests import TransactionCase


class TestStockPickingSupplierDeliveryNote(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.warehouse = cls.env["stock.warehouse"].search(
            [("company_id", "=", cls.env.company.id)], limit=1
        )
        cls.supplier_location = cls.env.ref("stock.stock_location_suppliers")
        cls.picking = cls.env["stock.picking"].create(
            {
                "picking_type_id": cls.warehouse.in_type_id.id,
                "location_id": cls.supplier_location.id,
                "location_dest_id": cls.warehouse.lot_stock_id.id,
                "delivery_note_supplier_number": "ALB-2026/18394",
            }
        )

    def test_delivery_note_is_stored_and_searchable(self):
        self.assertEqual(
            self.picking.delivery_note_supplier_number, "ALB-2026/18394"
        )
        self.assertEqual(
            self.env["stock.picking"].search(
                [("delivery_note_supplier_number", "=", "ALB-2026/18394")]
            ),
            self.picking,
        )

    def test_delivery_note_is_not_copied(self):
        duplicate = self.picking.copy()
        self.assertFalse(duplicate.delivery_note_supplier_number)

    def test_field_definition(self):
        field = self.env["stock.picking"]._fields[
            "delivery_note_supplier_number"
        ]
        self.assertFalse(field.copy)
        self.assertTrue(field.index)
        self.assertEqual(field.states["done"], [("readonly", True)])
        self.assertEqual(field.states["cancel"], [("readonly", True)])
