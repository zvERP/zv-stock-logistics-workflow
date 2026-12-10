from lxml import etree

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
        self.assertEqual(self.picking.delivery_note_supplier_number, "ALB-2026/18394")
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
        field = self.env["stock.picking"]._fields["delivery_note_supplier_number"]
        self.assertFalse(field.copy)
        self.assertTrue(field.index)

    def test_field_is_readonly_and_hidden_in_views(self):
        """The ``states`` field attribute is gone in 17.0+.

        It used to be transferred to the ``readonly`` modifier of every view
        showing the field, and it became read-only for done and cancelled
        pickings. That rule now lives in the view arch of each view.
        """
        for xmlid, view_type in (
            ("stock.view_picking_form", "form"),
            ("stock.vpicktree", "list"),
        ):
            with self.subTest(view=view_type):
                view = self.env.ref(xmlid)
                arch = etree.fromstring(
                    self.env["stock.picking"].get_view(view.id, view_type)["arch"]
                )
                nodes = arch.xpath("//field[@name='delivery_note_supplier_number']")
                self.assertEqual(len(nodes), 1)
                self.assertEqual(
                    nodes[0].get("readonly"), "state in ['done', 'cancel']"
                )
                self.assertEqual(
                    nodes[0].get("invisible"), "picking_type_code != 'incoming'"
                )
