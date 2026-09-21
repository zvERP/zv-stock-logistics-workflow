====================================
Stock Picking Supplier Delivery Note
====================================

This module adds the supplier's physical delivery note number to stock
receipts. It deliberately keeps this reference separate from the source
purchase order and from the vendor reference on that purchase order.

Usage
=====

#. Open *Inventory > Operations > Receipts*.
#. Open a receipt.
#. Enter the value shown on the supplier's physical delivery note in
   *Supplier Delivery Note Number*.

The field is shown only for incoming pickings. It is available in the receipts
list and as a search field, and becomes read-only when the transfer is done or
cancelled.

The value is not copied when a picking is duplicated or a backorder is made,
because each physical receipt can have a different supplier delivery note.

Known limitations
=================

The field intentionally has no global uniqueness constraint: different
suppliers may use the same delivery note number.

