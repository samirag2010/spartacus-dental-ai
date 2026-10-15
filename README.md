# 🦷 Spartacus: Dental Insurance Assistant

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Status](https://img.shields.io/badge/Status-Rule--Based_Prototype-green)

## 🚀 Live Demo

Try Spartacus here:  
https://spartacus-dental-ai.streamlit.app/

## Overview

Spartacus is a dental insurance decision-support prototype that explores a simpler way to present procedure-related information.

The current application uses predefined Python rules to display simulated coverage ranges, approval categories, and documentation notes. It demonstrates the lookup workflow and interface that could support future integration with verified insurance information.

**Current status:** Working rule-based prototype. No language model or live insurance API is connected.

---

## 🎥 Demo

### Crown Procedure
![Spartacus crown demonstration](docs/spartacus-D2740-demo.png)

### Adult Cleaning
![Spartacus cleaning demonstration](docs/spartacus-D1110-demo.png)

### Orthodontic Treatment
![Spartacus orthodontic demonstration](docs/spartacus-D8080-demo.png)

### Unknown Procedure Code
![Spartacus unknown-code demonstration](docs/spartacus-demo-unknown.png)

### Supported Demo Procedures
![Spartacus procedure-code table](docs/spartacus-demo-procedure-codes.png)

Screenshots document demonstration outputs and may reflect an earlier interface version.

---

## Problem Statement

Understanding dental coverage can involve reviewing several pieces of information:

- Coverage percentages
- Patient financial responsibility
- Pre-authorization requirements
- Supporting documentation
- Plan exclusions and limitations

Spartacus explores how an organized interface could make this information easier to navigate. The current prototype demonstrates predefined lookups rather than actual policy verification.

---

## Why This Matters

Clear explanations can help people ask better questions about their dental benefits and treatment costs.

This project focuses on presenting structured information in an accessible interface, with future development aimed at using verified sources and plan-specific information.

---

## Solution

Users enter:

- A dental procedure code, such as D1110 or D2740
- An insurance provider name

For supported codes, the application displays:

- Procedure name and category
- Simulated coverage range
- Predefined approval category
- Documentation and limitation notes

**Provider limitation:** The provider name is displayed in the results but does not change the lookup. Current outputs are not specific to an insurer or individual plan.

The application does not calculate actual out-of-pocket costs.

---

## Key Features

- **Structured Procedure Lookup**  
  Retrieves predefined information from a Python dictionary.

- **Input Normalization**  
  Removes extra whitespace and standardizes procedure-code capitalization.

- **Unsupported-Code Handling**  
  Explains when a procedure is not included in the demo data.

- **Interactive Streamlit Interface**  
  Displays results and a table of supported procedure codes.

- **Transparent Demonstration Outputs**  
  Identifies estimates as simulated information rather than verified insurance determinations.

---

## My Contributions

- Built the Streamlit interface and results display.
- Organized procedure information in a Python dictionary.
- Separated lookup logic into its own module.
- Added input normalization and unknown-code handling.
- Created a table of supported demonstration procedures.
- Included notices explaining the limits of the outputs.

---

## Tech Stack

- Python
- Streamlit
- pandas
- Python dictionaries
- Rule-based lookup logic
- Git and GitHub

LLM integration, prompt-based explanations, and insurance API access are future development goals.

---

## How It Works

1. The user enters a procedure code and provider name.
2. The application normalizes the input.
3. The lookup function checks the procedure code against predefined rules.
4. A supported code returns its associated demonstration information.
5. An unsupported code returns an explanation that an estimate is unavailable.
6. Streamlit displays the results.

The provider name is used for display only. There is no live policy verification or claim prediction.

---

## Example Output

**Input:**
- Procedure: D2740
- Insurance: Aetna

**Demonstration output:**
- Procedure: Porcelain Crown
- Category: Major Restorative
- Estimated Coverage: 40%–60%
- Approval Likelihood: Medium
- Notes: Pre-authorization is often recommended. Documentation and X-rays may be required.

These values come from predefined demo rules. The approval label is not a measured probability, and entering Aetna does not make the result Aetna-specific.

---

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/samirag2010/spartacus-dental-ai.git
cd spartacus-dental-ai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

**Activate on Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Activate on macOS or Linux:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the application

```bash
python -m streamlit run app.py
```

The current version does not require an API key.

---

## Repository Guide

| File or Folder | Purpose |
|---|---|
| [app.py](app.py) | Streamlit interface and results display |
| [insurance_logic.py](insurance_logic.py) | Procedure dictionary and lookup function |
| [requirements.txt](requirements.txt) | Python dependencies |
| [docs/](docs/) | Demonstration screenshots |

---

## Future Improvements

- Integration with verified insurance information sources
- Plan-specific rules and benefit calculations
- LLM-assisted explanations grounded in retrieved information
- Retrieval-augmented generation (RAG) for policy documents with source citations
- Expanded input validation and testing
- Patient-facing dashboard
- Multi-user clinic support
- Database integration using SQLite or PostgreSQL

These features are planned and are not implemented in the current prototype.

---

## What I Learned

- Building interactive applications with Python and Streamlit
- Organizing structured information using dictionaries
- Separating interface code from application logic
- Normalizing inputs and handling unsupported values
- Presenting results with clear explanations and limitations
- Defining a baseline workflow before adding more complex AI capabilities

---

## Portfolio Context

Spartacus is part of my personal technology portfolio, exploring insurance information accessibility and application development.

The current version establishes a rule-based baseline for future work with verified data sources and AI-assisted explanations.

---

## Contact

- GitHub: https://github.com/samirag2010
- LinkedIn: https://www.linkedin.com/in/samira-gevara
- Email: samirad2012@hotmail.com

---

## Disclaimer

This project is for demonstration purposes only. Coverage ranges and approval categories are simulated, predefined values.

It does not provide real insurance determinations, coverage guarantees, or clinical or financial advice. Actual benefits and costs must be confirmed with the insurer and the applicable plan.
