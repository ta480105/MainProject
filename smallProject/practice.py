from sklearn.linear_model import LinearRegression
import numpy as np

x = np.array([[600],[800],[1000],[1200],[1400]])
y = np.array([30,38,46,54,62])

model = LinearRegression()
model.fit(x,y)

prediction = model.predict([[1500], [900]])
print(x)
print(y)