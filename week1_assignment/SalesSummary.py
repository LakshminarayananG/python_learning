def analyze_sales_detailed():
    """
    Sales analysis showing each calculation step clearly.
    """
    # Store sales data in a list
    sales = [1200, 3400, 560, 4500, 2100]
    
    print("Sales Data:", sales)
    print()
    
    # 1. Total sales using sum()
    total_sales = sum(sales)
    print(f"1. Total Sales = sum({sales}) = {total_sales}")
    
    # 2. Average sales using len()
    num_sales = len(sales)
    average_sales = total_sales / num_sales
    print(f"2. Average Sales = {total_sales} / {num_sales} = {average_sales:.2f}")
    
    # 3. Highest sale using max()
    highest_sale = max(sales)
    print(f"3. Highest Sale = max({sales}) = {highest_sale}")
    
    # 4. Lowest sale using min()
    lowest_sale = min(sales)
    print(f"4. Lowest Sale = min({sales}) = {lowest_sale}")

# Call the function
analyze_sales_detailed()