epochs = 10000
m = 5
lr = 0.001

def calc_mse(xs, ys, m):
    sum = 0
    for i in range(len(xs)):
        sum += xs[i] * (ys[i] - (m*xs[i]))

    return sum

def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    
    m = 1

    for i in range(epochs):
        mse = calc_mse(xs, ys, m)
        m = m - (lr * (-(2/len(xs)) * mse))
    print("Slope", m)
    return m
