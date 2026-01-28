"""Populate the database with sample tickets."""
import database

# Sample tickets (support, bug, feature, access, billing, etc.)
TICKETS = [
    {
        "title": "Login error with expired password",
        "description": "User cannot log in because the password has expired. Generic message with no reset link.",
        "category": "Access",
        "status": "Open",
        "priority": "High",
    },
    {
        "title": "Password reset email not sent",
        "description": "Clicking 'Forgot password' does not trigger any email. Check SMTP and send queue.",
        "category": "Access",
        "status": "In progress",
        "priority": "High",
    },
    {
        "title": "Wrong invoice for January",
        "description": "The invoice shows incorrect amounts and duplicate lines. Customer requests correction.",
        "category": "Billing",
        "status": "Open",
        "priority": "High",
    },
    {
        "title": "How to download invoice as PDF",
        "description": "User asks where to find the button to download the invoice as PDF from the customer area.",
        "category": "Billing",
        "status": "Closed",
        "priority": "Low",
    },
    {
        "title": "Timeout when uploading large files",
        "description": "Upload of files over 50MB fails with timeout after about 2 minutes. Reproducible every time.",
        "category": "Bug",
        "status": "In progress",
        "priority": "High",
    },
    {
        "title": "Dashboard not updating in real time",
        "description": "Dashboard data stays stale until manual refresh. Automatic refresh every minute would help.",
        "category": "Bug",
        "status": "Open",
        "priority": "Medium",
    },
    {
        "title": "Request to export report to Excel",
        "description": "Customer requests the ability to export monthly reports to Excel in addition to current CSV.",
        "category": "Feature request",
        "status": "Open",
        "priority": "Medium",
    },
    {
        "title": "Insufficient permissions for orders module",
        "description": "'Operator' role cannot see the orders module despite permissions being assigned. Check permission cache.",
        "category": "Access",
        "status": "In progress",
        "priority": "High",
    },
    {
        "title": "Duplicate invoice for same period",
        "description": "System generated two invoices for the same period. One should be reversed.",
        "category": "Billing",
        "status": "Closed",
        "priority": "High",
    },
    {
        "title": "Slow ticket list loading",
        "description": "With more than 500 tickets the list takes 10+ seconds to load. Optimize query and pagination.",
        "category": "Performance",
        "status": "Open",
        "priority": "Medium",
    },
    {
        "title": "Error 500 on user profile page",
        "description": "In production, the user profile page returns 500. Log: NullPointerException in profile service.",
        "category": "Bug",
        "status": "Open",
        "priority": "High",
    },
    {
        "title": "API integration with external system",
        "description": "Request for documentation and endpoints to integrate our system with their ERP via REST API.",
        "category": "Feature request",
        "status": "In progress",
        "priority": "Medium",
    },
    {
        "title": "Account locked after too many login attempts",
        "description": "After 5 failed attempts the account is locked. User asks how to unlock without calling support.",
        "category": "Access",
        "status": "Closed",
        "priority": "Low",
    },
    {
        "title": "Email notifications not received",
        "description": "Notifications for new comments on tickets are not arriving. Check notification settings and mail server.",
        "category": "Notifications",
        "status": "Open",
        "priority": "Medium",
    },
    {
        "title": "Increase storage limit for Enterprise plan",
        "description": "Enterprise customer requests to increase storage limit from 100GB to 500GB as per contract.",
        "category": "Billing",
        "status": "In progress",
        "priority": "Medium",
    },
]


def run():
    database.init_db()
    existing = database.get_all_tickets()
    if existing:
        print(f"Database already populated ({len(existing)} tickets). No insert.")
        return
    for t in TICKETS:
        database.insert_ticket(
            title=t["title"],
            description=t["description"],
            category=t["category"],
            status=t["status"],
            priority=t["priority"],
        )
    print(f"Inserted {len(TICKETS)} sample tickets.")


if __name__ == "__main__":
    run()
