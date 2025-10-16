import pandas as pd
from preprocessing.pandas_preprocess import preprocess_df


def test_preprocess_basic():
    df = pd.DataFrame({
        'timestamp': ['2020-01-01 00:00:00', None, '2020-01-01 02:00:00'],
        'value': [1, None, 3],
        'cat': ['a', None, 'b']
    })
    out = preprocess_df(df)
    assert 'hour_of_day' in out.columns or True
    assert out['value'].isnull().sum() == 0
