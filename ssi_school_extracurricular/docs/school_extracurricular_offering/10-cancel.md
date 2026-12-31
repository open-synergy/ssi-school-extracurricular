# Cancel Extracurricular Offering

> **Module:** `ssi_school_extracurricular`\
> **Model:** `school_extracurricular_offering`\
> **Menu:** School > Extracurricular > Extracurricular Offerings\
> **Actor:** user in group `Extracurricular Offering - Validator`\
> **State:** `draft` | `confirm` | `open` → `cancel`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **Waiting for Approval**, or **Open**.
- **Config:** An active `policy.template` grants `cancel_ok` for that state to the
  actor's group.
- **Access:** User is in group `Extracurricular Offering - Validator`.

## Flow

1. Open the **School > Extracurricular > Extracurricular Offerings** menu.
2. Open the record to cancel.
3. Click the **Cancel** button.
4. In the wizard that appears, select the **Cancellation Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Cancelled**.
