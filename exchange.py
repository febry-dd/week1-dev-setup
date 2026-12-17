
# IDR to KRW Currency Converter
# Version 2: Added input validation

try:
    # Get input from the user
    amount_idr = float(input("Enter amount in IDR: "))
    exchange_rate = float(
        input("Enter exchange rate (1 IDR = ? KRW): ")
    )

    # Validate input
    if amount_idr < 0 or exchange_rate < 0:
        print("Error: Amount and exchange rate cannot be negative.")

    else:
        # Calculate currency conversion
        amount_krw = amount_idr * exchange_rate

        # Display the conversion result
        print(f"IDR {amount_idr:,.2f} = KRW {amount_krw:,.2f}")

except ValueError:
    print("Error: Please enter valid numeric values.")