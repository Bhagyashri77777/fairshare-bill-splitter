# A smart utility to split bills among friends
print("--- 💸 Welcome to Neural Knights FairShare 💸 ---")

while True:
    print("\n--- Main Menu ---")
    print("1. Split a Restaurant Bill")
    print("2. Exit the tool")
    
    choice = input("What do you want to do? (Enter 1 or 2): ")
    
    if choice == '1':
        # Get the bill details from the user
        total_amount = float(input("Enter the total bill amount (₹): "))
        friends = int(input("How many friends are splitting the bill?: "))
        tip = float(input("Enter the tip amount (₹) (or type 0 if none): "))
        
        # Calculate the math
        final_total = total_amount + tip
        per_person = final_total / friends
        
        # Show the final result
        print("\n--- 🧾 Final Bill Summary ---")
        print("Total amount to pay (with tip): ₹", final_total)
        print("Each person must pay: ₹", round(per_person, 2))
        print("Status: Bill split successfully! ✅")
        
    elif choice == '2':
        print("Bye! Exiting FairShare...")
        print("Keep coding! ✨ - Built by Bhagyashri Gawali")
        break
        
    else:
        print("Wrong choice! Please enter 1 or 2.")
