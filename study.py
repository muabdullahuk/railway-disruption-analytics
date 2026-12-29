"""Assess transfer to held-out months for reported railway incidents."""
import sys
import json
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def evaluate(df):
    dates = pd.to_datetime(df.date).dt.to_period('M')
    periods = sorted(dates.unique())
    if len(periods)<6 or dates.isna().any():
        raise ValueError('Need six or more valid months')
    train = dates < periods[-3]
    if periods != list(pd.period_range(periods[0], periods[-1], freq="M")):
        raise ValueError("Consecutive calendar months required")
    if not df.disorder_flag.isin([0, 1]).all():
        raise ValueError("Expected binary disorder flags")
    y = df.disorder_flag.astype(int)
    if any(y[mask].nunique() != 2 for mask in (train, ~train)):
        raise ValueError("Both periods must contain both classes")
    results = {'train':int(train.sum()), 'test':int((~train).sum()),
               'test_months':list(map(str, periods[-3:])),
               'test_prevalence':round(y[~train].mean(),4)}
    for name, columns in [('station', []), ('weather', ['temperature_avg_c','humidity_avg','precipitation'])]:
        inputs = [('station', OneHotEncoder(handle_unknown='ignore'), ['station'])]
        if columns:
            inputs.append(('numeric', StandardScaler(), columns))
        model = make_pipeline(ColumnTransformer(inputs), LogisticRegression(max_iter=500))
        features = df[['station']+columns]
        model.fit(features[train], y[train])
        scores = model.predict_proba(features[~train])[:,1]
        results[name] = {key:round(float(fn(y[~train],scores)),4) for key,fn in
                         [('roc_auc',roc_auc_score),('average_precision',average_precision_score)]}
    return results


if __name__=='__main__':
    print(json.dumps(evaluate(pd.read_csv(sys.argv[1])), indent=2))
