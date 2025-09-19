import pandas as pd
import plotly.express as px

data = "can_data.csv"
time_col = "timestamp"
rpm_col = "rpm"
tps_col = "tps"

df = pd.read_csv(data)

ai_cols = [c for c in df.columns if str(c).startswith("Analog Input")]
const_ai_cols = [c for c in ai_cols if df[c].nunique(dropna=False) <= 1]
df = df.drop(columns=const_ai_cols)

ts_parsed = pd.t0_datetime(df[time_col], errors="coerce", infer_datetime_format=True)
if ts_parsed.notna().mean() > 0.7:
    x = ts_parsed
else:
    x = df[time_col]
    
# two series on same axis   
fig_both = px.line(x=x, y=[df[rpm_col], df[tps_col]],
                   labels={"x": "Time", "value": "Value", "variable": "Signal"},
                   title="RPM and TPS over Time")
fig_both.update_traces(name="RPM", selector=0)
fig_both.update_traces(name="TPS", selector=1)
fig_both.write_html("rpm_tps_combined.html", include_plotlyjs="cdn")

