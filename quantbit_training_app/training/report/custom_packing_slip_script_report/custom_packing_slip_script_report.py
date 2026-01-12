# Copyright (c) 2026, Sanket Lohar and contributors
# For license information, please see license.txt

import frappe


def get_columns():
    return [
        {
            "label": "Packing Slip",
            "fieldname": "name",
            "fieldtype": "Link",
            "options": "Custom Packing Slip",
            "width": 180
        },
        {
            "label": "Delivery Note",
            "fieldname": "delivery_note",
            "fieldtype": "Link",
            "options": "Delivery Note",
            "width": 150
        },
        {
            "label": "From Case No",
            "fieldname": "from_case_no",
            "fieldtype": "Int",
            "width": 120
        },
        {
            "label": "To Case No",
            "fieldname": "to_case_no",
            "fieldtype": "Int",
            "width": 120
        },
        {
            "label": "Created On",
            "fieldname": "creation",
            "fieldtype": "Date",
            "width": 120
        },
        {
    "label": "Item Code",
    "fieldname": "item_code",
    "fieldtype": "Link",
    "options": "Item",
    "width": 150
},
{
    "label": "Item Name",
    "fieldname": "item_name",
    "fieldtype": "Data",
    "width": 200
},
{
    "label": "Qty",
    "fieldname": "qty",
    "fieldtype": "Float",
    "width": 100
}

    ]

def get_data():
    data = []

    packing_slips = frappe.get_all(
        "Custom Packing Slip",
        fields=[
            "name",
            "delivery_note",
            "from_case_no",
            "to_case_no",
            "creation"
        ],
        order_by="creation desc"
    )

    for ps in packing_slips:
        doc = frappe.get_doc("Custom Packing Slip", ps.name)

        # loop child table
        for item in doc.items:
            data.append({
                "name": ps.name,
                "delivery_note": ps.delivery_note,
                "from_case_no": ps.from_case_no,
                "to_case_no": ps.to_case_no,
                "creation": ps.creation,

                # child table fields
                "item_code": item.item_code,
                "item_name": item.item_name,
                "qty": item.qty
            })

    return data



def execute(filters=None):
    columns = get_columns()
    data = get_data()
    return columns, data