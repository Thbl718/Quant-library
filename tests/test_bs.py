from quantlib.bs import hello
from quantlib.bs import BSInputs

def test_hello():
    assert hello() == "Day 1 works"

    
def test_BS_put_call_parity():
    x = BSInputs(f=100, k=100, t=1, df=0.95, sigma=0.2)
    c = x.call_price()
    p = x.put_price()
    assert abs(c - p - x.df * (x.f - x.k)) < 1e-6

def test_price_increase_with_col():
    x = BSInputs(f=100, k=100, t=1, df=0.95, sigma=0.2)
    y = BSInputs(f=100, k=100, t=1, df=0.95, sigma=0.3)
    assert y.call_price() > x.call_price()

def test_is_vega_positive():
    x = BSInputs(f=100, k=100, t=1, df=0.95, sigma=0.2)
    assert x.vega() > 0

def test_price_above_intrinsic():
    x = BSInputs(f=100, k=100,t=1, df=0.95, sigma=0.2)
    price = x.call_price()
    intrinsic = x.df * max(x.f - x.k, 0)
    assert price >= intrinsic

def test_call_price_increase_with_strike():
    x = BSInputs(f=100, k=90, t=1.0, df=0.95, sigma=0.2)
    y = BSInputs(f=100, k=110, t=1.0, df=0.95, sigma=0.2)
    assert x.call_price() > y.call_price()

