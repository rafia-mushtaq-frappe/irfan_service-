# Irfan Service — Frappe Cloud Setup & GM Demo Guide

## Part 1 — One-time setup (≈ 30 min)

### 1. Put the app on GitHub (nothing is pushed until you do this yourself)
```powershell
cd C:\FrappeDemo\irfan_service
git init
git add .
git commit -m "Irfan Service demo app"
# create an empty repo on github.com (private is fine), then:
git remote add origin https://github.com/<your-user>/irfan_service.git
git branch -M main
git push -u origin main
```

### 2. Frappe Cloud
1. Sign up at https://frappecloud.com (free trial).
2. **Benches → New Bench** → Frappe **Version 15 or 16** (both work) → name it e.g. `irfan-demo`.
3. In the bench: **Apps → Add App → From GitHub** → connect your GitHub account → select `irfan_service`, branch `main`.
4. **Deploy** the bench (takes ~10 min).
5. **Sites → New Site** on that bench → subdomain e.g. `irfan-demo.frappe.cloud` → tick `irfan_service` in the apps list → Create.
6. Open the site, log in as **Administrator** (password shown in Frappe Cloud → Site → Overview).

### 3. Post-install checks (as Administrator)
- `/app/workflow/Irfan Request Workflow` → confirm **Is Active** is ticked.
- `/app/user` → the 3 demo users exist. If you want emails to actually send, set up **Email Account** (Settings → Email Account) — otherwise notifications still appear as bell notifications inside the app, which is enough for a demo.
- `/app/portal-settings` → "Irfan Requests" menu item is listed.
- Optional: **Website Settings → Home Page** = `irfan-request` so portal users land on the service directly.

### 4. Website signup (optional but impressive)
Settings → **Website Settings** → tick **Allow Signup** (it's on by default). Any new signup automatically gets the `Irfan Applicant` role (set as Portal Settings → Default Role on install), so the GM can register from his own phone.

---

## Part 2 — Demo script (≈ 10 min)

Use two browsers (or one normal + one private window): **Portal** = applicant, **Desk** = HR.

### Scene 1 — External portal: submit a request (applicant)
1. Portal window → `https://<site>/login` → `applicant@demo.local` / `Irfan@123`.
2. Go to `https://<site>/irfan-request` → **New**.
3. Point out: Name, ID Number, Mobile, Email are **pre-filled and read-only** from the account (BRD "Retrieve from system").
4. Choose **Request Type = Service Certificate**, type **Employee ID = 10234**, **Service End Reason = Retirement**.
5. Click **Submit Request** (green button). → Status becomes **Submitted**; the applicant receives a notification.

### Scene 2 — Internal: case request data (HR Officer)
1. Desk window → `https://<site>/app` → `hr.officer@demo.local` / `Irfan@123`.
2. Land on **Irfan Request** list → filter by Status. Open the new request.
3. Show the **timeline** at the bottom: who submitted, when (BRD audit requirement).
4. Show **Tasks** table: 3 tasks were created automatically for a Service Certificate.
5. Click **Actions → Start Review** → status **Under HR Review**.

### Scene 3 — Return for modification (shows the loop)
1. Still HR: expand **HR Processing**, type `HR Remarks = "Please confirm your last position held."`.
2. **Actions → Return** → status **Returned to Applicant**.
3. Portal window: refresh → request shows **Returned to Applicant** + HR remarks. Fields are editable again.
4. Applicant fills **Last Position Held = Senior Accountant** → **Resubmit Request**.

### Scene 4 — Approve, work tasks, complete
1. HR: **Start Review** → **Approve**. Status **Approved**; applicant is notified.
2. In **Tasks**, set the first two tasks to **Done** (show `Completed On` stamps automatically).
3. Attach any PDF in **Generated Document**.
4. **Actions → Complete** → status **Completed**; all tasks auto-Done.
5. Portal window: refresh → applicant sees **Completed**, **Your Document** download link, and the **Task Details** table.

### Scene 5 — Management view (HR Manager)
1. Log in as `hr.manager@demo.local` → `/app/irfan-service`.
2. Number cards (Pending / Returned / Completed), donut chart by status, shortcuts.
3. Optional: **Irfan Request → Report view** → group by Request Type, export to Excel — "no code report builder".

### Talking points for the GM
- Everything shown was built as **configuration + ~150 lines of Python/JS**; no custom frontend.
- REST API exists for every object out of the box (`/api/resource/Irfan Request`) → integration with Safeer / HR systems later.
- Open source (MIT), no per-user licence; runs on Frappe Cloud or on-premise.
- Adding the real **Employee ID verification** = one server method calling the HR system.

---

## Troubleshooting
| Symptom | Fix |
|---|---|
| No "Actions" button on the request | Workflow not active → open `Irfan Request Workflow`, tick **Is Active**, save |
| Applicant sees "Not permitted" | User lacks `Irfan Applicant` role, or `user_type` is not Website User |
| Web form shows raw `{{ applicant_defaults }}` | App not in developer mode on Cloud is fine; make sure `is_standard` web form synced: run **bench migrate** (Frappe Cloud → Site → Actions → Migrate) |
| Emails not sent | No outgoing Email Account configured — bell notifications still work |
