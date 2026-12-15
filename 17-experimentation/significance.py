"""Approximate two-sided two-proportion z-test; fictional randomized counts."""
from math import sqrt, erfc
n_c,n_t=1000,1000
x_c,x_t=100,125
p_c,p_t=x_c/n_c,x_t/n_t
pooled=(x_c+x_t)/(n_c+n_t)
se_null=sqrt(pooled*(1-pooled)*(1/n_c+1/n_t))
diff=p_t-p_c
z=diff/se_null
se_ci=sqrt(p_c*(1-p_c)/n_c+p_t*(1-p_t)/n_t)
print({"lift_pp":100*diff,"p_value":erfc(abs(z)/sqrt(2)),"ci_95_pp":[100*(diff-1.96*se_ci),100*(diff+1.96*se_ci)]})
