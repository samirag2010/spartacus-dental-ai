"""A small reward-based policy for selecting explanation styles."""

STYLES = ("brief", "detailed")


def new_policy():
    """Create feedback memory for one user session."""
    return {
        style: {"count": 0, "total_reward": 0}
        for style in STYLES
    }


def choose_style(policy):
    """Try each style, then favor the highest average reward."""
    for style in STYLES:
        if policy[style]["count"] == 0:
            return style

    return max(
        STYLES,
        key=lambda style: (
            policy[style]["total_reward"] / policy[style]["count"]
        ),
    )


def record_feedback(policy, style, helpful):
    """Return updated memory using +1 or -1 as the reward."""
    if style not in STYLES:
        raise ValueError("Unknown explanation style.")

    if not isinstance(helpful, bool):
        raise ValueError("Feedback must be true or false.")

    updated = {
        name: dict(values)
        for name, values in policy.items()
    }

    updated[style]["count"] += 1
    updated[style]["total_reward"] += 1 if helpful else -1
    return updated


def format_response(result, style):
    """Explain tool results without inventing benefits or amounts."""
    if style not in STYLES:
        raise ValueError("Unknown explanation style.")

    lines = [result["message"]]
    benefit = result.get("benefit")
    estimate = result.get("estimate")

    if benefit:
        lines.append(
            f"Plan: {benefit['plan_name']} | "
            f"Procedure: {benefit['procedure_code']} | "
            f"Coverage: {benefit['coverage_percent']}%"
        )

    if estimate:
        lines.extend([
            f"Estimated patient share: ${estimate['patient_payment']:,.2f}",
            f"Estimated insurance share: ${estimate['insurance_payment']:,.2f}",
        ])

        if style == "detailed":
            lines.extend([
                f"Allowed amount: ${estimate['allowed_amount']:,.2f}",
                f"Deductible used: ${estimate['deductible_used']:,.2f}",
                estimate["assumptions"],
            ])

    if benefit:
        lines.append(f"Source: {benefit['source']}")

    lines.append(
        "Fictional educational demo. Actual benefits and costs "
        "must be verified with the insurer."
    )

    return "\n\n".join(lines)
