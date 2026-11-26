# Milestone 3B — Station Registry Report

Source: `data/interim/station_registry.csv` (`19` stations, `24` columns, `READ_ONLY`).

## Verification Status Breakdown

| Normalized Status | Raw `registry_status` | Count | Stations |
|---|---|---:|---|
| `confirmed` | `WATERSHED_ADJACENT_CWC_CONFIRMED` | 2 | `WS_AKHU_IF694` (Akhuapada), `WS_JENA_IF759` (Jenapur) |
| `probable` | `INDOFLOODS_1EVENT_ONLY` | 1 | `MH_MUND_MH03` (Munduli-Naraj, Mahanadi) |
| `pending` | `PENDING_CWC_MANUAL_DOWNLOAD` | 6 | Basantpur, Tikerpara, Kantamal, Hirakud Dam, Kesinga, Salebhata (Mahanadi) |
| `excluded` | `EXCLUDED` | 10 | Preliminary Milestone 2A/2B non-Mahanadi exclusions |

- **Validation Status:** `valid = True` (`0` duplicate IDs, `0` critical errors).
