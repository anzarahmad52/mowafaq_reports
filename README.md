# Mowafaq Reports

Advanced ERPNext Reporting & Executive Dashboard Suite

## Overview

Mowafaq Reports is a custom ERPNext application designed to provide management-level reporting, KPI dashboards, automated email notifications, Excel exports, and executive summaries.

The application focuses on delivering actionable business insights for CEOs, CFOs, Finance Managers, HR Managers, and Department Heads.

---

## Features

### Daily User Activity Dashboard

Monitor ERPNext user productivity across departments.

Features:

* User-wise activity tracking
* Module-wise filtering
* DocType-wise filtering
* Created vs Submitted document analysis
* Active user monitoring
* Top user identification
* Top business process identification
* KPI dashboard widgets
* Interactive charts
* Executive summary

---

### Automated Daily Email Reports

Automatically send daily activity reports to management.

Features:

* Scheduled daily email delivery
* Custom email subject
* Multiple email recipients
* Executive KPI dashboard
* Management insights section
* Outlook-compatible email template

---

### Excel Report Export

Automatically generates Excel attachments.

Included Sheets:

#### Sheet 1 – Executive Summary

* Total Documents Created
* Total Documents Submitted
* Active Users
* Top User
* Top DocType

#### Sheet 2 – User Activity

* User Name
* Total Documents Created

#### Sheet 3 – DocType Activity

* DocType
* Total Documents Created

#### Sheet 4 – Detailed Matrix

* DocType vs User Activity Matrix
* Department productivity analysis

---

## Configuration

### Activity Report Settings

Configure:

* Company
* Email Time
* Email Subject
* Send Daily Email
* Attach Excel Report
* Attach PDF Report (Future)
* Working Users
* Email Recipients
* Tracked DocTypes

---

## Scheduler

Example:

```python
scheduler_events = {
    "cron": {
        "55 23 * * *": [
            "mowafaq_reports.mowafaq_reports.api.daily_activity_email.send_daily_activity_email"
        ]
    }
}
```

---

## Installation

### Get App

```bash
cd ~/frappe-bench/apps

git clone https://github.com/anzarahmad52/mowafaq_reports.git
```

### Install App

```bash
bench --site your-site install-app mowafaq_reports
```

### Migrate

```bash
bench --site your-site migrate
```

### Clear Cache

```bash
bench clear-cache
```

---

## Requirements

* ERPNext v15
* Frappe v15
* Python 3.10+
* MariaDB
* Redis

---

## Roadmap

### Phase 1

* Daily User Activity Dashboard
* Email Automation
* Excel Export

### Phase 2

* Sales Performance Dashboard
* Collection Dashboard
* Inventory Dashboard
* HR Dashboard

### Phase 3

* Executive KPI Dashboard
* PDF Reporting
* Company Branding
* Advanced Analytics

---

## Author

Anzar Ahmad

ERPNext Consultant & Solution Architect

GitHub:
https://github.com/anzarahmad52

---

## License

MIT License
