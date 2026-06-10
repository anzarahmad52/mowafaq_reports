frappe.ui.form.on('Tracked Doctype', {
    doctype_name: function(frm) {
        if (!frm.doc.doctype_name) {
            frm.set_value('module', '');
            return;
        }

        frappe.db.get_value(
            'DocType',
            frm.doc.doctype_name,
            'module'
        ).then(r => {
            frm.set_value(
                'module',
                r.message?.module || ''
            );
        });
    }
});