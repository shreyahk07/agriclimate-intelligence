# AgriClimate Intelligence
Six-section historical case-study dashboard. No trained ML model or live forecasts. The rule-based demonstration uses hypothetical inputs and arbitrary thresholds. Data and references come from the supplied project workbook; original sources have not been independently verified. Crop profiles are general background explanations.

## Local run
Open Terminal in this folder and run:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    streamlit run app.py

## Public deployment
Create a GitHub repository and upload app.py, cases.csv, graphs.csv, sources.csv, dataset.xlsx, requirements.txt and optionally .streamlit/config.toml. Do not upload .venv. Sign into https://share.streamlit.io/ and create an app from the repository, selecting app.py as the entry point. Choose an available subdomain and deploy. Verify the generated URL in a private browser window. Review any personal information before making the repository or app public.

The code was syntax-checked, but Streamlit was unavailable in the authoring environment; browser execution and cloud deployment remain to be tested.
