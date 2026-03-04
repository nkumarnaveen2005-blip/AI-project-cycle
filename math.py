import math

data = [5, 10, 15, 20, 25]

sum_val = 0
for v in data:
    sum_val += v
mean = sum_val / len(data)
print("Mean:", mean)


var_total = 0
for v in data:
    diff = v - mean
    var_total += diff * diff
variance = var_total / len(data)
print("Variance:", variance)

std = math.sqrt(variance)
print("Standard Deviation:", std)

value = 15
z = (value - mean) / std
print("Z Score:", z)

min_v = data[0]
max_v = data[0]

for v in data:
    if v < min_v:
        min_v = v
    if v > max_v:
        max_v = v

scaled = []
for v in data:
    scaled.append((v - min_v) / (max_v - min_v))

print("Scaled Data:", scaled)

success = 4
total = 10
prob = success / total
print("Probability:", prob)

p_b_given_a = 0.7
p_a = 0.5
p_b = 0.6
bayes = (p_b_given_a * p_a) / p_b
print("Bayes Result:", bayes)

x_values = [1,2,3,4,5]
actual = [3,6,9,12,15]

intercept = 2
slope = 3

pred = []
for x in x_values:
    pred.append(intercept + slope * x)

error = 0
for i in range(len(actual)):
    error += (actual[i] - pred[i])**2

mse = error / len(actual)
print("MSE:", mse)

x = 2
sig = 1 / (1 + math.exp(-x))
print("Sigmoid:", sig)

probs = [0.6, 0.4]
entropy = 0

for p in probs:
    entropy += -p * math.log2(p)

print("Entropy:", entropy)