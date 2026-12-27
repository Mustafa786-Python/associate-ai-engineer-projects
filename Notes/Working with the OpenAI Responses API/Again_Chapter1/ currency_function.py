import requests


#Amount convversion function
def currency_conversion(amount, from_currency, to_currency):
    url = f"https://api.frankfurter.dev/v1/latest?base={from_currency}&symbols={to_currency}"

    try:
        response = requests.get(url) 
        response.raise_for_status()
        data = response.json()
        try:
            rate = data["rates"].get(to_currency)
        except KeyError as e:
            
            return f"Not a currency format {str(e)}"


        if rate is None:
            return f"No rate found for {from_currency}"

        converted_currency = amount * rate

        return f"{amount} {from_currency.upper()} -- {converted_currency:.2f} {to_currency.upper()}"

    except requests.exceptions.RequestException as e:
        return f"Error {str(e)}"

while True:
    try: 
        amount = float(input("Enter amount of money: "))
    except ValueError:
        print("Enter valid amount")
        continue

    from_currency = input("Enter from currency: ").upper()
    to_currency = input("Enter from currency: ").upper()
    

    print(currency_conversion(amount, from_currency, to_currency), end="\n\n")

    again = input("Do you want more exchanges (yes/no): ").lower().strip()
    if again == "no":
            break
    print("*" * 1000)