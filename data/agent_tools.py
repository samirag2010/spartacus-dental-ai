"""Tools for Spartacus's fictional insurance demonstration."""

import json
from pathlib import Path


PLAN_FILE = Path(__file__).resolve().parent / "data" / "sample_plans.json"


def lookup_benefits(plan_name, procedure_code):
    """Retrieve fictional benefits without guessing missing values."""
    if not isinstance(plan_name, str) or not isinstance(procedure_code, str):
        return {"ok": False, "error": "Plan and procedure must be text."}

    plan_name = plan_name.strip()
    code = procedure_code.strip().upper()

    if not plan_name or not code:
        return {"ok": False, "error": "Provide a plan name and procedure code."}

    try:
        with PLAN_FILE.open(encoding="utf-8") as file:
            data = json.load(file)

        plans = data["plans"]

        matched_name = next(
            (name for name in plans if name.casefold() == plan_name.casefold()),
            None,
        )

        if matched_name is None:
            return {
                "ok": False,
                "error": "Plan not found in the fictional demonstration data.",
                "available_plans": list(plans),
            }

        plan = plans[matched_name]
        benefit = plan["procedures"].get(code)

        if benefit is None:
            return {
                "ok": False,
                "error": "No benefit information is available for this code. "
                         "Missing information does not mean the procedure is excluded.",
            }

        return {
            "ok": True,
            "plan_name": matched_name,
            "procedure_code": code,
            "coverage_percent": benefit["coverage_percent"],
            "deductible_applies": benefit["deductible_applies"],
            "source": plan["source"],
            "notice": data["notice"],
        }

    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {
            "ok": False,
            "error": "The demonstration policy data could not be read. "
                     "Benefits cannot be verified right now.",
        }
