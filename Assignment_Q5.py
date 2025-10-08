def next_month(sales):
    
    total_sales = sum(sales)          
    num_months = len(sales)           
    average_sales = total_sales / num_months  
    return average_sales


monthly_sales = [120, 135, 150, 160, 145]


predicted_sales = next_month(monthly_sales)


print("Predicted sales for next month:", predicted_sales)
