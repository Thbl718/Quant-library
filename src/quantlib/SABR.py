import numpy as np
import scipy.optimize as opt

def sabr_implied_vol(f, k, t, alpha, beta, rho, nu):
    k = np.asarray(k)

    if abs(f - k) > 1e-6:
        fk_beta = (f * k)**((1 - beta)*0.5)
        log_moneyness = np.log(f / k)
        
        z = (nu / alpha) * fk_beta * log_moneyness
        x_z = np.log((np.sqrt(1 - 2* rho*z + z**2) + z - rho) / (1 - rho))

        first_term = alpha / fk_beta

        if abs(z) < 1e-8:
            second_term = 1.0
        else:
            second_term = z / x_z

        correction = ((1 - beta)**2 / 24) * (alpha**2 / fk_beta**2 ) + (rho*beta*nu*alpha / (4*fk_beta)) + (((2 - 3*rho**2) / 24) * nu**2)

        return first_term * second_term * (1 + correction * t)
    
    fk_beta = f**(1 - beta) 

    first_term = alpha / fk_beta
    correction = ((1 - beta)**2 / 24) * (alpha**2 / fk_beta**2) + (rho*beta*nu*alpha / (4 * fk_beta)) + ((2 - 3 * rho**2) / 24 * nu**2)

    return first_term * (1 + correction * t)

def calibrate_sabr(f, strikes, t, vols, beta=0.5):
    def residuals(param):
        alpha, rho, nu = param
        model_vol = sabr_implied_vol(f, strikes, t, alpha, beta, rho, nu)        
        return np.array(model_vol) - vols
    
    bounds = (
        (1e-6, -0.999, 1e-6),  #lower bounds
        (5.0, 0.999, 5.0)   #upper bounds
    )

    x0 = [0.2, 0.0, 0.5]

    return opt.least_squares(residuals, x0, bounds=bounds)