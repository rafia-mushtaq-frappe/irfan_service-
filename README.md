# Irfan Service — Frappe App

Dummy implementation of the **Irfan Service** (BRD v1.00) on Frappe Framework v15 / v16.
Former employees (retired or resigned) request a **Professional Amendment Letter**
or a **Service Certificate**; HR reviews, approves/rejects/returns, and uploads the
generated document for download.

## What is inside

| Piece | Frappe object | Where |
|---|---|---|
| Request form / request details / task details (**external portal**) | Web Form `irfan-request` at `/irfan-request` | `irfan_service/web_form/irfan_request/` |
| Case request data (**internal**) | DocType `Irfan Request` (Desk list + form) | `irfan_service/doctype/irfan_request/` |
| Task details (**internal**) | Child DocType `Irfan Task` (table inside the request + Report view) | `irfan_service/doctype/irfan_task/` |
| Workflow | `Irfan Request Workflow` (7 states, 7 transitions) | `fixtures/workflow.json` |
| Roles | `Irfan Applicant` (portal), `HR Officer`, `HR Manager` | `fixtures/role.json` |
| Email + bell notifications on every status change | 6 `Notification` records | `fixtures/notification.json` |
| HR dashboard | Workspace `Irfan Service` + 3 number cards + 1 chart | `irfan_service/workspace/`, `number_card/`, `dashboard_chart/` |
| Demo users | created by `after_install` | `setup/install.py` |

## Workflow

```
Draft ──Submit (Applicant)──▶ Submitted ──Start Review (HR Officer)──▶ Under HR Review
                                   ▲                                        │
                                   │                     ┌──────────────────┼──────────────────┐
                                   │                 Approve             Reject             Return
                                   │                     ▼                  ▼                  ▼
                                   │                 Approved           Rejected     Returned to Applicant
                                   │                     │                                     │
                                   │             Complete (HR Officer,                         │
                                   │             document attached)                            │
                                   │                     ▼                                     │
                                   │                 Completed                                 │
                                   └──────────────── Resubmit (Applicant) ─────────────────────┘
```

Business rules enforced in `irfan_request.py`:

- `Submitted`: stamps `submitted_on`; auto-creates the default HR tasks for the request type.
- `Rejected` / `Returned to Applicant`: `HR Remarks` are mandatory.
- `Approved` / `Rejected` / `Returned`: stamps `reviewed_by` / `reviewed_on`.
- `Completed`: `Generated Document` must be attached; all tasks are marked Done.
- Applicants can only see and edit their own requests, and only while in `Draft` or `Returned to Applicant`.
- Every action is logged in the document timeline (Frappe `track_changes`) — BRD audit rule.

## Demo users (created on install, password `Irfan@123`)

| User | Role | Sees |
|---|---|---|
| `applicant@demo.local` | Irfan Applicant | Portal only: `/irfan-request` |
| `hr.officer@demo.local` | HR Officer | Desk: `/app/irfan-request` |
| `hr.manager@demo.local` | HR Manager + HR Officer | Desk + dashboard: `/app/irfan-service` |

## Install

### On Frappe Cloud
1. Push this folder to a Git repository (GitHub).
2. Frappe Cloud → your Bench → **Apps** → **Add App** → "From GitHub" → select the repo, branch `main`.
3. Deploy the bench, then **Site → Apps → Install** `irfan_service`.

### Locally (bench)
```bash
bench get-app /path/to/irfan_service
bench --site <site> install-app irfan_service
bench --site <site> migrate
```

Re-running `bench --site <site> migrate` re-syncs the fixtures (workflow, notifications, roles).

## Not implemented (by design, for the demo)

- **Employee ID "Verify" button** — placeholder field only; to be wired to the HR system later.
- **Safeer track integration** — the routing described in the BRD is represented by the HR review states.
- **Automatic report generation** — HR attaches the document manually (`Generated Document`).
