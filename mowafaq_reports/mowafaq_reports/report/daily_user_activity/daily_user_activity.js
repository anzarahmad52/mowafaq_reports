frappe.query_reports["Daily User Activity"] = {
    filters: [
        {
            fieldname: "date_range",
            label: __("Date Range"),
            fieldtype: "DateRange",
            default: [
                frappe.datetime.get_today(),
                frappe.datetime.get_today()
            ],
            reqd: 1
        },
        {
            fieldname: "user",
            label: __("User"),
            fieldtype: "Link",
            options: "User"
        },
        {
            fieldname: "module",
            label: __("Module"),
            fieldtype: "Link",
            options: "Module Def"
        },
        {
            fieldname: "doctype_name",
            label: __("DocType"),
            fieldtype: "Link",
            options: "DocType"
        }
    ],

    onload: function(report) {
        report.page.set_title("Daily User Activity Dashboard");
    }
};

// frappe.query_reports["Daily User Activity"] = {
//     filters: [
//         {
//             fieldname: "report_date",
//             label: __("Report Date"),
//             fieldtype: "Date",
//             default: frappe.datetime.get_today(),
//             reqd: 1
//         }
//     ],

//     onload: function(report) {
//         report.page.set_title(" Daily User Activity Dashboard");
//     }
// };