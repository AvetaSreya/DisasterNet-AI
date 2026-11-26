# Milestone 3C — Station Eligibility Visualization Report

- **Default State:** `Show confirmed stations` = ON, `Show probable stations` = ON, `Show pending candidate stations` = OFF -> **`3` stations displayed** (`2` `confirmed`, `1` `probable`, `0` `pending`), **`16` excluded** (`6` `pending` + `10` `excluded`).
- **Pending Opt-In:** Checking `Show pending candidate stations` fetches `?include_pending=true` -> **`9` stations displayed** (`2` `confirmed`, `1` `probable`, `6` `pending`). The `10` `excluded` stations never appear.
- **Visual & Textual Distinction (Not Color-Only):**
  - `confirmed`: Solid green circle with `"C"` label (`Confirmed monitoring station`).
  - `probable`: Amber rounded badge with `"P"` label (`Probable station (verification required)`), detail panel displays `"Probable station — additional identity verification is required."`.
  - `pending`: Dashed slate circle with `"?"` label (`Pending candidate (unverified telemetry)`), detail panel displays `"Candidate station — identity/telemetry association not yet verified."`.
