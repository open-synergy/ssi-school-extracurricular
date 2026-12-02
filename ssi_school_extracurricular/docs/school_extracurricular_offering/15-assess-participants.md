# Assess Extracurricular Participants

> **Module:** `ssi_school_extracurricular`\
> **Model:** `school_extracurricular_offering`\
> **Menu:** School > Extracurricular > Extracurricular Offerings\
> **Actor:** user in group `Extracurricular Offering - User` and in group `Extracurricular Offering - Teacher in Charge`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The Offering has at least one Participant whose Status is **Open** or
  **Done**. The **Predicate** and **Coach Note** of a Participant stay read-only in any
  other Status, so the row of such a Participant cannot be assessed in the table. The
  table has no **Add a line** link and no delete icon; Participants are added through
  the **Extracurricular Participants** menu.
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
5. In the participants table, click the **Predicate** cell of the Participant row to
   assess. The row becomes editable in place. The table shows **Student ID**,
   **Student** and **Grade Class** to help you recognise the student.
6. Select the **Predicate** (**Very Good**, **Good**, **Fair** or **Poor**).
7. Fill in the **Coach Note** on the same row if needed.
8. Click **Save** on the Offering.

## Post-Condition

- The Participants tab shows the chosen **Predicate** and **Coach Note** on the row of
  the assessed Participant.
