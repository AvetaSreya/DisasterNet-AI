from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional, Sequence


@dataclass
class ValidationReport:
    valid: bool
    warnings: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    row_count: int = 0

    def to_dict(self) -> Dict:
        return {
            "valid": self.valid,
            "warnings": self.warnings,
            "errors": self.errors,
            "row_count": self.row_count,
        }


def validate_dataset_rows(
    rows: Sequence[Dict[str, str]],
    columns: Sequence[str],
    required_columns: Sequence[str] = (),
    id_column: Optional[str] = None,
    date_columns: Sequence[str] = (),
    numeric_columns: Sequence[str] = (),
) -> ValidationReport:
    errors: List[str] = []
    warnings: List[str] = []

    if not rows:
        errors.append("Dataset contains zero data rows.")
        return ValidationReport(valid=False, warnings=warnings, errors=errors, row_count=0)

    missing_cols = [c for c in required_columns if c not in columns]
    if missing_cols:
        errors.append(f"Missing required columns: {missing_cols}")

    if id_column and id_column in columns:
        seen = set()
        dups = set()
        for r in rows:
            val = (r.get(id_column) or "").strip()
            if not val:
                errors.append(f"Empty identifier in column '{id_column}'.")
            elif val in seen:
                dups.add(val)
            else:
                seen.add(val)
        if dups:
            errors.append(f"Duplicate IDs in '{id_column}': {sorted(dups)}")

    for col in date_columns:
        if col not in columns:
            continue
        bad_dates = 0
        for r in rows:
            val = (r.get(col) or "").strip()
            if not val or val.upper() == "UNKNOWN":
                continue
            ok = False
            for fmt in ("%Y-%m-%d", "%d-%m-%Y %H:%M", "%d-%m-%Y"):
                try:
                    datetime.strptime(val, fmt)
                    ok = True
                    break
                except ValueError:
                    pass
            if not ok:
                bad_dates += 1
        if bad_dates > 0:
            errors.append(f"Column '{col}' has {bad_dates} unparseable date values.")

    for col in numeric_columns:
        if col not in columns:
            continue
        missing_n = 0
        bad_n = 0
        for r in rows:
            val = (r.get(col) or "").strip()
            if val == "":
                missing_n += 1
                continue
            try:
                float(val)
            except ValueError:
                bad_n += 1
        if bad_n > 0:
            errors.append(f"Column '{col}' has {bad_n} non-numeric values.")
        if missing_n > 0:
            warnings.append(f"Column '{col}' has {missing_n} missing values.")

    return ValidationReport(
        valid=len(errors) == 0,
        warnings=warnings,
        errors=errors,
        row_count=len(rows),
    )
