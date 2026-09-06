#! /usr/bin/env python3
import sys
import pyhf
pyhf.set_backend("numpy")
import math

def significance_data(data, bkg, bkgunc):
    model = pyhf.simplemodels.uncorrelated_background(
        signal=[1]*len(bkg), bkg=bkg, bkg_uncertainty=bkgunc
    )
    observations = data
    data = pyhf.tensorlib.astensor(observations + model.config.auxdata)
    test_mu = 0.0
    init_pars = model.config.suggested_init()
    par_bounds = model.config.suggested_bounds()
    fixed_params = model.config.suggested_fixed()
    q0 = pyhf.infer.test_statistics.q0(test_mu, data, model, init_pars, par_bounds, fixed_params)
    return math.sqrt(q0)

def significance_signal(sig, bkg, bkgunc):
    model = pyhf.simplemodels.uncorrelated_background(
        signal=sig, bkg=bkg, bkg_uncertainty=bkgunc
    )
    observations = [s+b for s,b in zip(sig,bkg)]
    data = pyhf.tensorlib.astensor(observations + model.config.auxdata)
    test_mu = 0.0
    init_pars = model.config.suggested_init()
    par_bounds = model.config.suggested_bounds()
    fixed_params = model.config.suggested_fixed()
    q0 = pyhf.infer.test_statistics.q0(test_mu, data, model, init_pars, par_bounds, fixed_params)
    return math.sqrt(q0)

def limit(sig, bkg, bkgunc):

    model = pyhf.simplemodels.uncorrelated_background(
        signal=sig, bkg=bkg, bkg_uncertainty=bkgunc
    )
    observations = [s+b for s,b in zip(sig,bkg)]
    data = pyhf.tensorlib.astensor(observations + model.config.auxdata)
    obs_limit, exp_limits = pyhf.infer.intervals.upper_limits.upper_limit( data, model )
    return obs_limit, exp_limits

if __name__ == "__main__":
    print("Significance (data input)",significance_data([float(sys.argv[1])],[float(sys.argv[2])],[float(sys.argv[3])]))
    print("Significance (signal input)",significance_signal([float(sys.argv[1])],[float(sys.argv[2])],[float(sys.argv[3])]))
    print("Limit       ",limit([float(sys.argv[1])],[float(sys.argv[2])],[float(sys.argv[3])]))
    #print("Run 2 sig:",significance([ 2.14], [3.2], [0.5]))
    #for lumi in (10,50,100,150):
    #    lumisf = lumi/139.
    #    sigsf = lumisf*1.27
    #    bkgsf = lumisf*1.10
    #    sig = significance([ 2.14, 2.14*sigsf], [3.2, 3.2*bkgsf], [0.5, 0.5*bkgsf])
    #    print("Run 2+3 sig {}fb:".format(lumi) , sig)
        
