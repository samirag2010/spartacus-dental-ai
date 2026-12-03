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




def calculate_estimate(
    allowed_amount,
    coverage_percent,
    deductible_remaining,
    annual_max_remaining,
    deductible_applies=True,
):
    """Calculate costs under simplified fictional plan rules."""
    from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

    values = {
        "allowed_amount": allowed_amount,
        "coverage_percent": coverage_percent,
        "deductible_remaining": deductible_remaining,
        "annual_max_remaining": annual_max_remaining,
    }

    try:
        numbers = {}

        for name, value in values.items():
            if isinstance(value, bool):
                raise ValueError("Boolean values are not valid amounts.")

            number = Decimal(str(value))

            if not number.is_finite() or number < 0:
                raise ValueError("Amounts must be finite and nonnegative.")

            numbers[name] = number

        if numbers["coverage_percent"] > 100:
            raise ValueError("Coverage must be between 0 and 100.")

        if not isinstance(deductible_applies, bool):
            raise ValueError("Deductible applicability must be true or false.")

    except (InvalidOperation, ValueError, TypeError):
        return {
            "ok": False,
            "error": "Provide nonnegative numeric amounts, coverage from "
                     "0 to 100, and a true/false deductible setting.",
        }

    cents = Decimal("0.01")
    amount = numbers["allowed_amount"].quantize(
        cents, rounding=ROUND_HALF_UP
    )
    remaining_deductible = numbers["deductible_remaining"].quantize(
        cents, rounding=ROUND_HALF_UP
    )
    remaining_max = numbers["annual_max_remaining"].quantize(
        cents, rounding=ROUND_HALF_UP
    )

    deductible_used = (
        min(amount, remaining_deductible)
        if deductible_applies else Decimal("0.00")
    )

    eligible_amount = amount - deductible_used
    insurance_before_max = (
        eligible_amount * numbers["coverage_percent"] / 100
    ).quantize(cents, rounding=ROUND_HALF_UP)

    insurance_payment = min(insurance_before_max, remaining_max)
    patient_payment = amount - insurance_payment

    return {
        "ok": True,
        "allowed_amount": float(amount),
        "deductible_used": float(deductible_used),
        "insurance_payment": float(insurance_payment),
        "patient_payment": float(patient_payment),
        "annual_max_remaining_after": float(
            remaining_max - insurance_payment
        ),
        "assumptions": (
            "Fictional plan calculation for one procedure. "
            "The deductible is applied before coverage, when applicable. "
            "Insurance payment is capped by the remaining annual maximum. "
            "Excludes charges above the allowed amount and other plan rules. "
            "This is not a coverage or payment guarantee."
        ),
    }
