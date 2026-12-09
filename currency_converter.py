while True:
    try:
        amount = float(input("Введіть суму у вихідній валюті: "))
        exchange_rate = float(input("Введіть курс обміну: "))

        if amount <= 0 or exchange_rate <= 0:
            raise ValueError("Сума та курс мають бути додатними.")
        break
    except ValueError as e:
        print(f"Помилка: {e} Спробуйте ще раз.")

converted_amount = amount * exchange_rate
inverse_rate = 1 / exchange_rate

print("\nРезультати конвертації:")
print(f"Вихідна сума: {amount:.2f}")
print(f"Курс обміну: {exchange_rate:.4f}")
print(f"Сума в іншій валюті: {converted_amount:.2f}")
print(f"Зворотний курс: {inverse_rate:.4f}")

if exchange_rate == 1:
    print("Курс обміну є паритетним (1:1).")
elif exchange_rate > 1:
    print("Вихідна валюта дорожча за цільову.")
else:
    print("Вихідна валюта дешевша за цільову.")
