import pandas as pd
import statsmodels.formula.api as smf

ads = pd.DataFrame({
    "TV": [0, 10, 20, 30, 40],
    "Sales": [5, 7, 9, 11, 13],
    "Radio": [1, 2, 1, 3, 2]
})

model = smf.ols("Sales ~ TV", data=ads).fit()
print(model.params)

new_budget = pd.DataFrame({"TV": [25]})
prediction = model.predict(new_budget)

print(prediction)

model = smf.ols("Sales ~ TV + Radio", data=ads).fit()
print(model.params)

print(model.rsquared)
print(model.rsquared_adj)
print(model.summary())

new_ads = pd.DataFrame({"TV": [25], "Radio": [2]})
print(model.predict(new_ads))

import matplotlib.pyplot as plt

plt.figure()
plt.scatter(model.fittedvalues, model.resid)
plt.axhline(y=0, color="red", linestyle="--")
plt.xlabel("Predicted Sales")
plt.ylabel("Residuals")
plt.title("Residual Plot")
plt.show()
