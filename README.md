# Corporate_Finance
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
