def calculate_roi(initial_prices, final_prices):
    roi_list = []
    for i in range(len(initial_prices)):
        roi = (final_prices[i] - initial_prices[i]) / initial_prices[i] * 100
        roi_list.append(roi)
    return roi_list


initial_prices = [100, 150, 200]
final_prices = [120, 180, 250]

roi_values = calculate_roi(initial_prices, final_prices)


for i in range(len(roi_values)):
    print("Stock", i+1, "ROI:", roi_values[i], "%")
