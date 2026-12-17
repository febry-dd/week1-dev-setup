# Simple IDR to KRW currency converter
amount_idr = float(input("Enter amount in IDR: "))
exchange_rate = float(input("Enter exchange rate (1 IDR = ? KRW): "))

amount_krw = amount_idr * exchange_rate

print(f"IDR {amount_idr:,.2f} = KRW {amount_krw:,.2f}")