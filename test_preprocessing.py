from src.preprocessing import load_and_clean
import pandas as pd
def test_load_and_clean(tmp_path):
    p = tmp_path / 'data.csv'
    p.write_text('customer_id,age,income\n1,30,50000\n')
    df = load_and_clean(str(p))
    assert 'customer_id' in df.columns
