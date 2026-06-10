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