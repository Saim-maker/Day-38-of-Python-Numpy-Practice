import numpy as np
data = np.array([20, 40, 60, 80, 100])
normalized = data / 100
print(normalized)

import numpy as np
data = np.array([5, 10, 15, 20, 25])
a = data + 10
print(a)

import numpy as np
data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
a = data + 5
print(a)

import numpy as np
marks = np.array([
    [80, 70, 90],
    [60, 85, 75],
    [90, 95, 80]
])
weights = np.array([0.3, 0.3, 0.4])
product = marks * weights
print(product)

import numpy as np
data = np.array([
    [10, 20, 30],
    [20, 30, 40],
    [30, 40, 50]
])
column_mean = np.mean(data, axis=0)
result = data - column_mean
print(result)

import numpy as np
marks = np.array([85, 45, 70, 30, 90, 55])
print(np.where(marks >= 50 ,"Pass","Fail"))

import numpy as np
marks = np.array([45, 90, 75, 88, 60, 95])
print(np.where(marks >= 80)[0])

import numpy as np
data = np.array([10, -5, 20, -10, 30, -2])
print(np.where(data < 0 , 0,data))

import numpy as np
scores = np.array([-20, 10, 50, 120, 150, 80])
print(np.clip(scores, 0, 100))

import numpy as np
confidence = np.array([
    -0.2, 0.3, 0.7, 1.2, 0.95
])
print(np.clip(confidence, 0, 1))