import frappe
from frappe.model.document import Document


class CustomPackingSlip(Document):

## Fetch customer from Delivery Note
    @frappe.whitelist()
    def get_dn_customer(self, delivery_note):
        return frappe.db.get_value(
            "Delivery Note",
            delivery_note,
            "customer",
            as_dict=True
        )
## Fetch items from Delivery Note
    def get_item_details(self):
        self.items = []

        items = frappe.get_all(
            "Delivery Note Item",
            filters={"parent": self.delivery_note},
            fields=["item_code", "item_name", "qty"]
        )

        for i in items:
            self.append("items", i)

    @frappe.whitelist()
    def get_dn_customer(self, delivery_note):
        self.get_item_details()
        return frappe.db.get_value(
            "Delivery Note",
            delivery_note,
            "customer",
            as_dict=True
        )
    
    ##Create new Doc on Submit
    def on_submit(self):
        dox = frappe.new_doc("Duplicate_customer_slip")
        dox.delivery_note = self.delivery_note,
        dox.customer_name = self.customer_name,
        dox.from_case_no = self.from_case_no
        for item in self.items:
            dox.append("items", {
                "item_code": item.item_code,
                "item_name": item.item_name,
                "qty": item.qty
            })
        dox.insert()
        dox.custom_packing_slip = self.name
        dox.submit()
        frappe.msgprint("Duplicate Packing Slip Created Successfully")


    

    




