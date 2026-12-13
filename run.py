from pathlib import Path
import pandas as pd
import sqlite3
import models
ROOT=Path(__file__).resolve().parent
def run():
    assumptions=pd.read_csv(ROOT/'data/assumptions.csv')
    projects=pd.read_csv(ROOT/'data/investments.csv')
    results={}
    for name in ['ma','lbo','allocation','monte_carlo','valuation','restructuring','distress']:
        frames=[]
        for a in assumptions.itertuples(index=False):
            fn=getattr(models,name)
            result=fn(a,projects) if name=='allocation' else fn(a)
            if isinstance(result,dict): result=pd.DataFrame([result])
            frames.append(result.assign(scenario=a.scenario))
        results[name]=pd.concat(frames,ignore_index=True)
    out=ROOT/'outputs'
    out.mkdir(exist_ok=True)
    with sqlite3.connect(':memory:') as db:
        for name,df in results.items():
            df.to_csv(out/(name+'.csv'),index=False)
            df.to_sql(name,db,index=False)
        pd.read_sql_query((ROOT/'sql/risk_summary.sql').read_text(),db).to_csv(out/'risk_summary.csv',index=False)
    return results
if __name__=='__main__': run()
