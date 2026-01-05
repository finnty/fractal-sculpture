import numpy as np

# Define initial shape
p1 = np.array([0.0, 0.0])
p2 = np.array([0.0, 1.0])
p3 = np.array([1.0, 0.0])

points = [p1, p2, p3]

scale = 1.0
shrink = 0.5
shift = scale/2.0

s1 = np.asarray(points)*scale + shift
s2 = np.asarray(points)*scale

points_2 = np.append(s1, s2, axis=0)

key = np.ones(len(s1))*1
key = np.append(key, np.ones(len(s2))*2)

print(key)

print(np.shape(s1))







