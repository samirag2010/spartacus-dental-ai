# Spartacus — Dental Benefits Agent

Spartacus is an educational AI agent that interprets dental-benefit
questions, retrieves fictional plan information, calculates estimated
costs, and adapts explanation styles using user feedback.

## Group C&S

- Samira Gevara
- Chrishandra Lewich

## Project Scope

This project implements a Process Automation Agent using a
planning-then-execution architecture.

It extends an earlier rule-based Spartacus prototype with language-based
planning, two tools, session memory, and reward-based response adaptation.

All policy data is fictional. The application does not verify real
insurance benefits, diagnose conditions, or guarantee coverage or payment.

## Features

- Natural-language requests interpreted using OpenAI structured outputs
- Benefits lookup with a source reference
- Cost calculation using Python Decimal arithmetic
- Follow-up requests using session memory
- Brief and detailed explanations
- Helpful/not-helpful feedback that influences future style selection
- Scripted demonstration mode requiring no API key
- Visible plan and tool activity
- Validation and fallback messages

## Architecture

1. Input processing validates request length and empty input.
2. The language planner extracts an action and supplied details.
3. The executor combines new details with session memory.
4. The benefits tool retrieves fictional policy information.
5. For estimates, the calculator applies the retrieved benefit rules.
6. The response formatter presents tool results and source information.
7. User feedback updates the explanation-style policy.

The language model interprets requests. It does not calculate costs or
supply coverage percentages.

## Tools

### Benefits Lookup

Reads `data/sample_plans.json` and retrieves a benefit by plan and
procedure code. Unknown plans, missing procedures, and unreadable data
return explicit errors rather than invented benefits.

### Estimate Calculator

Uses the allowed amount, coverage percentage, remaining deductible,
deductible applicability, and remaining annual maximum.

The simplified calculation:

- Applies the deductible when required.
- Applies coverage to the amount remaining after the deductible.
- Caps insurance payment at the remaining annual maximum.
- Calculates the patient share as allowed amount minus insurance payment.

It excludes charges above the allowed amount and other real-world
policy rules.

## Fictional Demonstration Data

| Procedure | Demo Basic | Demo Plus | Deductible applies |
|---|---:|---:|---|
| D1110 — Cleaning | 100% | 100% | No |
| D2391 — Filling | 80% | 90% | Yes |
| D2740 — Crown | 50% | 60% | Yes |

Missing procedure data does not mean a procedure is excluded.

## Memory

Streamlit session state retains supplied request details, conversation
history, and explanation feedback.

Short follow-ups can reuse prior details. Previously supplied amounts
remain in memory until changed or reset; users must update them when
they no longer apply.

Memory is temporary and is not a patient database. Estimates do not
automatically deduct benefits from a real insurance balance.

## Reinforcement Learning Element

The response policy treats brief and detailed explanations as two actions.

- Helpful feedback produces a reward of +1.
- Not-helpful feedback produces a reward of -1.
- Each style is explored before the policy favors the highest average reward.
- Ties favor the brief style.

This is a small reinforcement-learning-inspired feedback mechanism,
not training or fine-tuning of the language model. After initial
exploration, the policy is greedy and has limited ability to discover
changing preferences.

Feedback changes presentation only. It does not change benefits,
calculations, sources, or demonstration notices.

## Run Locally

```bash
git clone https://github.com/samirag2010/spartacus-dental-ai.git
cd spartacus-dental-ai
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Activate on macOS or Linux:

```bash
source .venv/bin/activate
```

Install and run:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Before the assignment branch is merged, switch to it:

```bash
git switch feature/agent-assignment
```

### Scripted Mode

The app opens in scripted demonstration mode. Run the crown example
without an API key. This mode does not test AI interpretation.

### Live AI Mode

Disable scripted mode and enter your own OpenAI API key in the
password field. Alternatively, set `OPENAI_API_KEY` in the environment.

The default model is `gpt-4o-mini`. The `OPENAI_MODEL` environment
variable can override it with a compatible model.

Never commit API keys. Live requests may incur API charges.

## Example Conversation

Initial request:

> Estimate a crown under Demo Basic. The allowed amount is $1,000,
> my remaining deductible is $50, and my remaining annual maximum
> is $1,500.

Observed result:

- Patient share: $525
- Insurance share: $475

Follow-up:

> What about Demo Plus?

Observed result using the same amounts:

- Patient share: $430
- Insurance share: $570

These results apply only to the fictional demonstration rules.

## Evaluation

Testing was performed in Google Colab.

| Check group | Passed |
|---|---:|
| Benefits lookup and calculator | 8 |
| Execution and session memory | 4 |
| Mocked language integration | 4 |
| Feedback policy and formatting | 4 |
| Streamlit interface | 6 |
| Total automated checks | 26 |

Two live scenarios completed successfully: the initial crown estimate
and a follow-up changing plans.

The first live follow-up attempt was incorrectly classified as
unsupported. The planner instructions were clarified, and the retry
produced the expected result. This is a documented development finding,
not evidence of perfect reliability.

Mock tests validate integration behavior; they do not measure language
model accuracy. The live sample is too small to establish general
accuracy or safety.

See [the evaluation notebook](notebooks/spartacus_agent_tests.ipynb)
for executed checks and outputs.

## Safety and Limitations

- Uses fictional plans with explicit source labels.
- Requests missing amounts instead of intentionally guessing them.
- Validates numeric inputs and permitted execution actions.
- Instructs the planner to reject diagnosis, fraud, and coverage guarantees.
- Handles unavailable services and missing policy information.
- Does not provide real claim predictions or approval probabilities.
- Prompt-based boundaries are imperfect and require further evaluation.
- No real patient information should be entered.
- Session memory and feedback do not persist after the session ends.

## Repository Guide

| Path | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `agent.py` | Execution and session memory |
| `agent_tools.py` | Benefits lookup and calculator |
| `language_planner.py` | Structured language interpretation |
| `feedback_policy.py` | Reward-based style selection and formatting |
| `data/sample_plans.json` | Fictional policy data |
| `notebooks/` | Evaluation notebook |
| `insurance_logic.py` | Original prototype logic, retained for reference |
| `docs/` | Earlier prototype screenshots |
| `requirements.txt` | Runtime dependencies |

## Future Improvements

- Broader evaluation of follow-ups and unsupported requests
- Explicit confirmation when reusing financial details
- Verified policy sources and richer benefit rules
- Persistent preferences with appropriate privacy controls
- Continued exploration in the feedback policy

## Disclaimer

Educational demonstration only. Actual benefits and costs must be
confirmed with the insurer and applicable plan.
