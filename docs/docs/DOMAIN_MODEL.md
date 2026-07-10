# Rabbit ERP - Domain Model

## Główne moduły systemu

### CRM
- Companies
- Contact Persons
- Offers

### Events
- Event
- Event Requirements
- Event Status
- Event Costs

### Crew
- Workers
- Crew Chiefs
- Skills
- Availability

### Scheduling
- Crew Assignment
- Confirmations
- Calendar

### Operations
- Timesheets
- Reports
- Attachments

### Finance
- Invoices
- Payments
- Cost Analysis

### Administration
- Users
- Roles
- Permissions
- Audit Log

---

# Główne zależności

Company
 └── Events

Event
 ├── Crew Assignment
 ├── Timesheet
 ├── Report
 └── Invoice

Worker
 ├── Availability
 ├── Skills
 ├── Rates
 └── Documents
 