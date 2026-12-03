"""Plan execution and session memory for the Spartacus demo."""

from agent_tools import lookup_benefits, calculate_estimate


FIELDS = (
    "plan_name",
    "procedure_code",
    "allowed_amount",
    "deductible_remaining",
    "annual_max_remaining",
)


def execute_plan(plan, memory=None):
    """Execute a structured plan. Memory belongs to one user session."""
    saved = dict(memory or {})
    trace = []

    def result(ok, message, **details):
        return {
            "ok": ok,
            "message": message,
            "memory": saved,
            "trace": trace,
            **details,
        }

    if not isinstance(plan, dict):
        return result(False, "I could not understand the request. Please rephrase.")

    action = plan.get("action")

    if action not in ("lookup", "estimate"):
        return result(
            False,
            "I can look up fictional plan benefits or estimate procedure costs.",
        )

    # Keep only recognized details; unspecified details remain in memory.
    for field in FIELDS:
        value = plan.get(field)
        if value is not None:
            saved[field] = value

    required = ["plan_name", "procedure_code"]
    missing = [
        field for field in required
        if saved.get(field) is None or saved.get(field) == ""
    ]

    if missing:
        return result(
            False,
            "Please provide: " + ", ".join(missing).replace("_", " ") + ".",
            missing=missing,
        )

    trace.append("Look up benefits in the fictional policy data.")

    try:
        benefit = lookup_benefits(
            saved["plan_name"], saved["procedure_code"]
        )
    except Exception:
        return result(False, "The benefits tool is unavailable. Please try again.")

    if not benefit["ok"]:
        return result(False, benefit["error"])

    if action == "lookup":
        return result(
            True,
            "Fictional benefits retrieved.",
            benefit=benefit,
        )

    required = [
        "allowed_amount",
        "deductible_remaining",
        "annual_max_remaining",
    ]
    missing = [
        field for field in required
        if saved.get(field) is None or saved.get(field) == ""
    ]

    if missing:
        return result(
            False,
            "Before estimating, please provide: "
            + ", ".join(missing).replace("_", " ")
            + ". Enter 0 if no deductible remains.",
            missing=missing,
            benefit=benefit,
        )

    trace.append("Calculate using retrieved benefits and supplied amounts.")

    try:
        estimate = calculate_estimate(
            allowed_amount=saved["allowed_amount"],
            coverage_percent=benefit["coverage_percent"],
            deductible_remaining=saved["deductible_remaining"],
            annual_max_remaining=saved["annual_max_remaining"],
            deductible_applies=benefit["deductible_applies"],
        )
    except Exception:
        return result(
            False,
            "The calculator could not complete this estimate. Check the amounts.",
            benefit=benefit,
        )

    if not estimate["ok"]:
        return result(False, estimate["error"], benefit=benefit)

    return result(
        True,
        "Fictional estimate completed.",
        benefit=benefit,
        estimate=estimate,
    )
