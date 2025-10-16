import os
import pandas as pd
from preprocessing.pandas_preprocess import preprocess_df


def main(input_path="..\\data\\sample_input.csv", output_path="..\\data\\processed_output.csv"):
    here = os.path.dirname(__file__)
    inp = os.path.normpath(os.path.join(here, input_path))
    out = os.path.normpath(os.path.join(here, output_path))

    df = pd.read_csv(inp)
    df_clean = preprocess_df(df)
    df_clean.to_csv(out, index=False)
    print(f"Wrote processed data to: {out}")
    print(df_clean.head())


if __name__ == '__main__':
    main()
