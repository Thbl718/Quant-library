import numpy as np
from scipy.optimize import brentq
from .bs import BSInputs, call_price

def implied_vol_call(price, f, k, t, df):
    intrinsic = df * max(f- k, 0.0)
    if price < intrinsic or price > df * f:
        return np.nan
    
    def obj(sigma):
        x = BSInputs(f=f, k=k, t=t, df=df, sigma = sigma)
        return call_price(x) - price
    
    try: 
        return brentq(obj, 1-6, 5.0, maxiter=200)
    except ValueError:
        return np.nan