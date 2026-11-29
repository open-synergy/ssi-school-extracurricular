# Assess Extracurricular Participants

> **Module:** `ssi_school_extracurricular`\
> **Model:** `school_extracurricular_offering`\
> **Menu:** School > Extracurricular > Extracurricular Offerings\
> **Actor:** user in group `Extracurricular Offering - User` and in group `Extracurricular Offering - Teacher in Charge`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The Offering has at least one Participant whose Status is **Open** or
  **Done**. The **Predicate** and **Coach Note** of a Participant stay read-only in any
  other Status.
- **Data:** The user is the Teacher in Charge of the Offering, that is, the user linked
  to the Employee of the Offering's **Teacher**. An Offering run by an **External
  Coach** has no Teacher in Charge and is assessed by a user in group
  `Extracurricular Offering - Company` or higher.
- **Access:** User is in groups `Extracurricular Offering - User`,
  `Extracurricular Offering - Teacher in Charge`, `Extracurricular Participant - User`
  and `Extracurricular Participant - Teacher in Charge`.

## Flow

1. Open the **School > Extracurricular > Extracurricular Offerings** menu.
2. Find and open the Offering whose Participants you coach.
3. Click the **Edit** button.
4. Open the **Participants** tab.
5. Click the Participant row to assess. A dialog with the Participant form opens.
6. Select the **Predicate** (**Very Good**, **Good**, **Fair** or **Poor**).
7. Fill in the **Coach Note** if needed.
8. Click **Save** on the dialog.
9. Click **Save** on the Offering.

## Post-Condition

- The Participants tab shows the chosen **Predicate** and **Coach Note** on the row of
  the assessed Participant.
