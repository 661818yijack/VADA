# Synthetic evidence ledger

These invented records demonstrate how to encode a reviewed cycle. No live search or timing took place. The two examples assume different retrieved evidence. Neither measures a workflow's quality.

## Source excerpts

- S1. Harbor May calendar, Saturday row. Reading room 09:00–13:00 local on ordinary Saturdays.
- S2. Harbor returns card, May edition, page 1. The street slot is accessible 24 hours daily, except during maintenance.
- S3. Harbor access bulletin, May edition, paragraph 2. The street slot is locked at 18:00 every Saturday.
- S4. Harbor erratum, effective 1 May, line 3. The 18:00 lock in the May bulletin concerns the interior chute. The exterior street slot remains available all day except during maintenance.
- S5. Reprint of S1 on a community noticeboard. Identical hours.
- S6. A bus timetable for the street outside the library.

## What changed

The initial scout extracted F1 (room hours from S1) and F2 (slot access from S2). Both packets use those IDs as expansion targets.

| Finding | 1.0 example | 2.0 example |
|---|---|---|
| F1 | B2 found S5. The host merged the reprint into F1 without counting it as independent support. | Yin found S5. Yang found no qualifying exception. The host kept F1 with the original source. |
| F2 | B2 found S3. A3 found no clarification. The two claims remain in conflict. | Yin retrieved S2 again. Yang found S3. The returning Dragonfly found S4, resolved the apparent conflict and retained the maintenance exception. |
| Outside scope | S6 stays in the audit log. | S6 stays in the audit log. |

The 1.0 example stops at the cap with a gap. The 2.0 example meets both evidence requirements. Exchanging the evidence while preserving each workflow's execution record exchanges the results. See the regression test.

The summaries are classified examples. Real runs also retain their frozen rankings, opening results, source passages and scope judgments separately. The checker does not authenticate those records.
