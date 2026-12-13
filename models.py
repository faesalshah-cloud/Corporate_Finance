import itertools
import numpy as np
import numpy_financial as nf
import pandas as pd

def ma(a):
    # Equity-funded portion issued at assumed acquirer share price of 20.
    new_shares=a.target_price*(1-a.debt_fraction)/20
    incremental_interest=a.target_price*a.debt_fraction*a.interest
    eps=(a.acquirer_income+a.target_income+(a.synergy-incremental_interest)*(1-a.tax))/(a.acquirer_shares+new_shares)
    standalone=a.acquirer_income/a.acquirer_shares
    return dict(eps=eps,standalone_eps=standalone,accretion=eps/standalone-1,illustrative_goodwill=a.target_price-a.target_book)

def lbo(a):
    ev=a.ebitda*a.entry_multiple
    debt=ev*a.debt_fraction
    equity=ev-debt
    rows=[]
    for year in range(1,6):
        ebitda=a.ebitda*(1+a.growth)**year
        interest=debt*a.interest
        cash=max(0,ebitda*.55-interest)
        repayment=min(debt,cash)
        debt-=repayment
        rows.append(dict(year=year,ebitda=ebitda,interest=interest,repayment=repayment,debt=debt))
    exit_equity=rows[-1]['ebitda']*a.exit_multiple-debt
    rows[-1].update(exit_equity=exit_equity,moic=exit_equity/equity,irr=nf.irr([-equity,0,0,0,0,exit_equity]))
    return pd.DataFrame(rows)

def allocation(a,projects):
    rows=[]
    for mask in itertools.product([False,True],repeat=len(projects)):
        p=projects.loc[list(mask)]
        cost=p.cost.sum()
        if cost>a.capex: continue
        flows=p[['year1','year2','year3','year4','year5']].sum().tolist()
        rows.append(dict(projects=', '.join(p.project) or 'None',cost=cost,npv=nf.npv(a.wacc,[-cost]+flows),irr=nf.irr([-cost]+flows) if cost else np.nan))
    return pd.DataFrame(rows).sort_values('npv',ascending=False).reset_index(drop=True)

def monte_carlo(a):
    rng=np.random.default_rng(42)
    growth=rng.normal(a.growth,.08,10000)
    margin=rng.triangular(.10,.16,.22,10000)
    flows=np.array([a.sales*(1+growth)**y*margin for y in range(1,6)])
    npv=(flows/(1+a.wacc)**np.arange(1,6)[:,None]).sum(axis=0)-a.capex
    return pd.DataFrame(dict(simulation=np.arange(1,10001),growth=growth,margin=margin,npv=npv))

def valuation(a):
    rows=[]
    for wacc in [a.wacc-.01,a.wacc,a.wacc+.01]:
        for g in [a.terminal_growth-.01,a.terminal_growth,a.terminal_growth+.01]:
            if wacc<=g: continue
            flows=[a.fcf*(1+a.growth)**y for y in range(1,6)]
            terminal=flows[-1]*(1+g)/(wacc-g)
            ev=sum(f/(1+wacc)**y for y,f in enumerate(flows,1))+terminal/(1+wacc)**5
            rows.append(dict(wacc=wacc,terminal_growth=g,enterprise_value=ev,equity_value=ev-a.debt,comparable_ev=a.ebitda*a.exit_multiple))
    return pd.DataFrame(rows)

def restructuring(a):
    rows=[]
    for label,rate,term in [('existing',a.old_rate,3),('refinance',a.refi_rate,5)]:
        debt=a.debt
        payment=-nf.pmt(rate,term,debt)
        for year in range(1,term+1):
            interest=debt*rate
            principal=payment-interest
            debt=max(0,debt-principal)
            rows.append(dict(option=label,year=year,interest=interest,principal=principal,debt_service=payment,closing_debt=debt,dscr=a.fcf/payment))
    return pd.DataFrame(rows)

def distress(a):
    z=1.2*a.working_capital/a.assets+1.4*a.retained_earnings/a.assets+3.3*a.ebit/a.assets+.6*a.equity_market/a.liabilities+a.sales/a.assets
    return dict(z_score=z,zone='distress' if z<1.81 else 'safe' if z>2.99 else 'grey')
