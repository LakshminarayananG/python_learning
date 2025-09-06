def password_retry_system():
    """
    Implements a password retry system with 3 attempts and detailed feedback.
    """
    correct_password = "openAI123"
    max_attempts = 3
    
    for attempt in range(1, max_attempts + 1):
        password = input(f"Enter password (Attempt {attempt}/{max_attempts}): ")
        
        if password == correct_password:
            print("Login Successful")
            return True
        else:
            remaining_attempts = max_attempts - attempt
            if remaining_attempts > 0:
                print(f"Incorrect password. {remaining_attempts} attempt(s) remaining.")
            else:
                print("Incorrect password.")
    
    print("Account Locked")
    return False

# Run the password retry system
password_retry_system()