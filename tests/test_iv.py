import quantlib.iv as iv
import quantlib.bs as bs
import numpy as np

def test_vol_roundtrip():
    x = bs.BSInputs(f=100, k=100, t=1.0, df=0.95, sigma=0.2)
    price_BSformula = x.call_price
    iv_from_price = iv.implied_vol_call(price_BSformula, x.f, x.k, x.t, x.df)
    assert abs(x.sigma - iv_from_price) < 1e-6

def test_arbitrage_rejection():
    bad_price = -1
    iv = iv.implied_vol_call(bad_price, 100, 95, 1, 0.95)
    assert np.isnan(iv)
