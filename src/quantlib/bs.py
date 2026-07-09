import numpy as np
from scipy.stats import norm
from dataclasses import dataclass
from functools import cached_property

@dataclass(frozen=True)
class BSInputs:
    f: float
    k: float
    t: float
    df: float
    sigma: float

    @cached_property
    def d1(self):
        vol = self.sigma * np.sqrt(self.t)
        return (np.log(self.f / self.k) + 0.5 * self.sigma**2 * self.t) / vol
    
    @cached_property    
    def d2(self):
        return self.d1 - self.sigma * np.sqrt(self.t)

    def call_price(self):
        return self.df * (self.f * norm.cdf(self.d1) - self.k * norm.cdf(self.d2))
    
    def put_price(self):
        return self.df * (self.k * norm.cdf(-self.d2) - self.f * norm.cdf(-self.d1))

    def delta_call(self):
        return self.df * norm.cdf(self.d1)
    
    def put_delta(self):
        return self.df * (norm.cdf(self.d1) - 1)
    
    def gamma(self):
        vol = self.sigma * np.sqrt(self.t)
        return self.df * norm.pdf(self.d1) / (self.f * vol)
    
    def vega(self):
        return self.df * self.f * norm.pdf(self.d1) * np.sqrt(self.t)

def hello():
    return "Day 1 works"
