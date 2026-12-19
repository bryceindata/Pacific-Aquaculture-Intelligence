# Pacific Aquaculture Intelligence (PAI)

**A commercial and regenerative decision-support prototype for aquaculture producers in Hawaiʻi and the Pacific Islands.**

PAI connects sales, pricing, production, inventory and environmental observations to help producers investigate business performance and evaluate next-best actions.

Use this link to access the dashboard:
https://pacific-aquaculture-intelligence.streamlit.app

> **Important:** This repository ships with synthetic demonstration data. It is not an operational aquaculture monitoring system, a fish-health diagnostic tool, a regulatory compliance tool, or evidence of actual seafood market trends. Replace assumptions with validated producer, buyer and sensor data before using outputs for real decisions.

## Included modules

1. Executive overview
2. Commercial and market intelligence
3. Production and operational intelligence
4. Environmental and regenerative intelligence
5. Next-best-action recommendations and action tracking
6. Financial scenario simulator

Each recommendation uses the six-part structure:
- What happened?
- Likely explanation to investigate
- Recommended action
- Estimated financial impact
- Environmental impact
- How success will be measured

The action register records Accepted, Implemented, Rejected or Under review status, owner, review date and notes. The demo stores these updates in Streamlit session state and offers CSV export. It is not persistent multi-user storage; production deployment should use an authenticated database and audit trail.

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Deploy a live Streamlit demo

1. Create a GitHub repository named `Pacific_Aquaculture_Intelligence`.
2. Upload or push the contents of this folder to the repository root.
3. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/).
4. Select **Create app**, connect the GitHub repository, choose branch `main` and main file path `app.py`.
5. Deploy. Streamlit will provide a public URL similar to `https://your-app-name.streamlit.app`.

A public live URL cannot be created from this ZIP alone; deployment requires the repository to be pushed to your GitHub account and authorized in Streamlit Community Cloud.

## Suggested next steps for a real pilot

- Confirm producer and buyer data rights, definitions and data quality.
- Add customer orders, sell-through, realized prices, discounts, freight, processing yield, spoilage and fixed costs.
- Validate demand forecasts against a holdout period and buyer commitments.
- Set environmental thresholds with qualified site operators and relevant permits.
- Add role-based access, persistent action tracking, backups and audit logging.
- Evaluate environmental outcomes with measured indicators and an appropriate baseline.

## Repository structure

```text
Pacific_Aquaculture_Intelligence/
├── app.py
├── dashboard/
│   ├── executive_overview.py
│   ├── commercial_intelligence.py
│   ├── production_intelligence.py
│   ├── environmental_intelligence.py
│   ├── decision_center.py
│   └── scenario_simulator.py
├── engines/
│   ├── data_loader.py
│   ├── metrics.py
│   ├── recommendation_engine.py
│   └── scenario.py
├── data/
│   ├── sales.csv
│   ├── production.csv
│   └── environmental_sensors.csv
├── tests/
├── requirements.txt
└── README.md
```

## License

Choose a license before making the repository public. Do not upload confidential producer, customer or sensor data.
