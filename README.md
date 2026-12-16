
# 🛡️ FraudTrace

### Financial Cybercrime Investigation System

FraudTrace is a Python-based investigation tool designed to analyze financial transactions, identify suspicious activity, visualize money transfer networks, and verify digital evidence integrity.

## Project Objective

To simulate a financial cybercrime investigation and demonstrate how transaction analysis, risk scoring, and digital evidence verification can support investigators.

## Key Features

- Financial transaction analysis
- Rule-based suspicious transaction detection
- Transaction risk scoring
- Interactive money flow visualization
- Account-wise incoming and outgoing analysis
- Chronological transaction timeline
- SHA-256 digital evidence hashing
- Evidence integrity verification
- Automated investigation report generation
- CSV evidence upload

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Investigation dashboard |
| Pandas | Transaction analysis |
| Plotly | Interactive visualization |
| NetworkX | Money flow network |
| Hashlib | SHA-256 hashing |

## Simulated Investigation

Case ID: CF-2026-001

| Parameter | Result |
|---|---|
| Total Transactions | 10 |
| Transaction Volume | INR 431,500 |
| Flagged Transactions | 3 |
| High Risk Transactions | 1 |

### Investigation Findings

- Multiple senders transferring funds to a common account.
- Rapid movement of received funds.
- High-value financial transactions.
- Connected accounts requiring further investigation.

## Project Screenshots

### Investigation Dashboard
![Dashboard](screenshots/01-dashboard.png)

### Suspicious Transactions
![Risk Analysis](screenshots/02-suspicious-transactions.png)

### Money Flow Network
![Money Flow](screenshots/03-money-flow-network.png)

### Account Analysis
![Account Analysis](screenshots/04-account-analysis.png)

### Transaction Timeline
![Timeline](screenshots/05-transaction-timeline.png)

### Evidence Integrity Verification
![Verification](screenshots/06-evidence-verification.png)

### Integrity Failure Detection
![Integrity Warning](screenshots/07-evidence-integrity-failure.png)

### Investigation Report
![Report](screenshots/08-investigation-report.png)

## Installation and Usage

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Project Structure

```text
FraudTrace/
├── app.py
├── analyzer.py
├── evidence.py
├── requirements.txt
├── README.md
├── data/
│   └── transactions.csv
├── reports/
└── screenshots/
```

## Limitations

This project uses simulated financial data and rule-based risk detection. Flagged transactions are investigation indicators, not proof of criminal activity.

The tool is intended for educational and cybersecurity research purposes. It is not a production banking fraud detection system.

## Developer

**Virbhadrasinh Jadeja**

Cybersecurity | Digital Forensics | Cybercrime Investigation
