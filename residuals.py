import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.formula.api as smf

curve_ads = pd.DataFrame({
    "TV": [0, 10, 20, 30, 40, 50, 60],
    "Sales": [2, 3, 6, 11, 18, 27, 38]
})

curve_model = smf.ols("Sales ~ TV", data=curve_ads).fit()

plt.figure()
plt.scatter(curve_model.fittedvalues, curve_model.resid)
plt.axhline(y=0, color="red", linestyle="--")
plt.xlabel("Predicted Sales")
plt.ylabel("Residuals")
plt.title("Residual Plot: Straight Line Fit to Curved Data")
plt.show()


curve_model = smf.ols(
    "Sales ~ TV + I(TV**2)",
    data=curve_ads
).fit()

plt.figure()
plt.scatter(curve_model.fittedvalues, curve_model.resid)
plt.axhline(y=0, color="red", linestyle="--")
plt.xlabel("Predicted Sales")
plt.ylabel("Residuals")
plt.title("Residual Plot: Straight Line Fit to Curved Data")
plt.show()