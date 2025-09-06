def atm_withdrawal_retry():
    """
    ATM withdrawal with multiple attempts for invalid input.
    """
    max_attempts = 3
    
    for attempt in range(1, max_attempts + 1):
        try:
            amount = int(input(f"Enter withdrawal amount (Attempt {attempt}/{max_attempts}): "))
            
            if amount > 0 and amount % 100 == 0:
                print(f"Dispensing ₹{amount}")
                return
            else:
                remaining = max_attempts - attempt
                if remaining > 0:
                    print(f"Invalid amount. Must be a positive multiple of 100. {remaining} attempt(s) remaining.")
                else:
                    print("Invalid amount. Transaction cancelled.")
        
        except ValueError:
            remaining = max_attempts - attempt
            if remaining > 0:
                print(f"Please enter a valid number. {remaining} attempt(s) remaining.")
            else:
                print("Too many invalid inputs. Transaction cancelled.")

# Run the ATM with retry option
atm_withdrawal_retry()