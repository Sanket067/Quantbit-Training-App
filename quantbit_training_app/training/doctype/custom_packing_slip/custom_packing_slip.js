// Copyright (c) 2026, Sanket Lohar and contributors
// For license information, please see license.txt


// frappe.ui.form.on("Custom Packing Slip", {
// 	refresh(frm) {
      
// 	},
// });

// try here  magprint when custom slip are loaded msg pop up
frappe.ui.form.on("Custom Packing Slip", {
	refresh(frm) {
      frappe.msgprint("from Loaded Successfully")
	},
});


// //Filter Delivery Note (Submitted only)
frappe.ui.form.on('Custom Packing Slip', {
    setup(frm) {
        frm.set_query("delivery_note", () => ({
            filters: {
                docstatus: 1
            }
        }));
    }
});

// Message Pop up on change of Delivery Note 
frappe.ui.form.on('Custom Packing Slip', {
    delivery_note(frm) {
        frappe.msgprint("Delivery Note Changed");
    }
});

//Fetch customer (CLIENT ONLY)
// frappe.ui.form.on('Custom Packing Slip', {
//     delivery_note(frm) {
//         if (!frm.doc.delivery_note) return;

//         frappe.db.get_value(
//             "Delivery Note",
//             frm.doc.delivery_note,
//             "customer"
//         ).then(r => {
//             frm.set_value("customer_name", r.message.customer);
//         });
//     }
// });


//Fetch customer (SERVER SIDE METHOD)
frappe.ui.form.on('Custom Packing Slip', {
    delivery_note(frm) {
        if (!frm.doc.delivery_note) return;

        frappe.call({
            method: "get_dn_customer",
            doc: frm.doc,
            args: {
                delivery_note: frm.doc.delivery_note
            },
            callback(r) {
                frm.set_value("customer_name", r.message.customer);
            }
        });
    }
});

//Items copied automatically
frappe.ui.form.on('Custom Packing Slip', {
    delivery_note(frm) {
        if (!frm.doc.delivery_note) {
            frm.clear_table("items");
            frm.refresh_field("items");
            return;
        }

        frappe.call({
            method: "get_dn_customer",
            doc: frm.doc,
            args: {
                delivery_note: frm.doc.delivery_note
            },
            callback(r) {
                frm.set_value("customer_name", r.message.customer);
                frm.refresh_field("items");
            }
        });
    }
});

// 


















