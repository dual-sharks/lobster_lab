from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import pandas as pd
import quantstats as qs
import ffn

app = FastAPI()

class EquityPoint(BaseModel):
    date: str   # ISO 8601 string
    value: float


class EquityCurve(BaseModel):
    points: List[EquityPoint]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/quant/metrics")
def quant_metrics(curve: EquityCurve):
    # 1) Convert payload to pandas Series
    s = pd.Series(
        data=[p.value for p in curve.points],
        index=pd.to_datetime([p.date for p in curve.points]),
    ).sort_index()

    # 2) Build returns
    returns = s.pct_change().fillna(0)

    # 3) Use quantstats + ffn
    qs_stats = qs.reports.metrics(returns)  # Pandas Series
    perf = ffn.core.PerformanceStats(s)     # has .stats (Series)

    return {
        "quantstats": qs_stats.to_dict(),
        "ffn": perf.stats.to_dict(),
    }