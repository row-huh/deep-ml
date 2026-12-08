def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    
    sum = 0

    for i in range(len(forecast)):
        diff = forecast[i] - actual[i]
        diff = diff ** 2
        sum+=diff
    
    print(sum) 
    return sum / len(forecast)