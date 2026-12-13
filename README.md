# Corporate_Finance

**Shah Faisal | Finance & Analytics**
Advanced corporate finance projects covering M&amp;A, LBO, business valuation, capital allocation, Monte Carlo simulation, debt restructuring and financial distress analysis using Python and Streamlit.


## Corporate finance portfolio

Seven models: M&A, LBO, constrained capital allocation, Monte Carlo risk, DCF valuation, debt restructuring and Altman Z-score. Each runs downside, base and upside scenarios using synthetic INR million inputs. See [model assumptions](MODEL_GUIDE.md).

```bash
pip install -r requirements.txt
python run.py
python -m unittest discover -s tests -v
streamlit run app.py
```

The runner exports seven model CSVs and a SQLite risk summary to outputs/. GitHub Actions validates the models and uploads results. Deploy app.py from main on Streamlit Community Cloud. No live market data or actual company information is used.


## Live dashboard

[![Launch Streamlit dashboard](https://img.shields.io/badge/Streamlit-Launch%20dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://shah-corporate-finance.streamlit.app/)

[Open Corporate Finance Studio](https://shah-corporate-finance.streamlit.app/) — public synthetic-data demonstration. Deployment confirmed by the portfolio owner; independent browser verification pending.

### Explore the finance analytics portfolio

| Application | Live demo | Source |
|---|---|---|
| Financial Modelling Studio | [Launch](https://shah-financial-modelling.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Financial_Modelling) |
| FP&A Analytics Studio | [Launch](https://shah-fpna-analytics.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/FPNA_Analytics) |
| Finance Process Intelligence | [Launch](https://shah-finance-process.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Finance_Process_Analytics) |
| Corporate Finance Studio (this project) | [Launch](https://shah-corporate-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Corporate_Finance) |
| AI Finance Intelligence | [Launch](https://shah-ai-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/AI_Finance_Automation) |
| Infrastructure Finance Studio | [Launch](https://shah-infrastructure-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Infrastructure_Project_Finance) |


## Professional profile

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Shah%20Faisal-0A66C2?logo=linkedin)](https://www.linkedin.com/in/shahfaisal11/)

[Shah Faisal | Finance & Analytics](https://faesalshah-cloud.github.io/)
