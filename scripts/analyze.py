import argparse,json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def save(output):
    plt.tight_layout(); plt.savefig(output/"analysis.png",dpi=150); plt.close()
def analyze(d):
    r=d[['ORDERNUMBER','ORDERLINENUMBER','SALES','YEAR_ID','PRODUCTLINE','STATUS']].copy()
    r.SALES=pd.to_numeric(r.SALES,errors='raise')
    if r[['ORDERNUMBER','ORDERLINENUMBER']].duplicated().any(): raise ValueError('duplicate line key')
    return {'order_lines':len(r),'distinct_orders':int(r.ORDERNUMBER.nunique()),'recorded_sales':round(float(r.SALES.sum()),2),'sales_by_year':r.groupby('YEAR_ID').SALES.sum().round(2).to_dict(),'sales_by_product':r.groupby('PRODUCTLINE').SALES.sum().round(2).to_dict(),'sales_by_status':r.groupby('STATUS').SALES.sum().round(2).to_dict()}
def plot(s,output):
    pd.Series(s['sales_by_product']).sort_values().plot.barh(color='#287b8e',title='Recorded order-line sales by product')
    plt.xlabel('Recorded sales (source units)'); save(output)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--input",default="data/Sales Data Sample.csv");p.add_argument("--output",default="outputs");a=p.parse_args()
    out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
    result=analyze(pd.read_csv(a.input,encoding="latin-1"))
    (out/"summary.json").write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
    plot(result,out)
    print(json.dumps(result,indent=2))
