TAX_PERCENT = 10      # درصد مالیات (فعلاً یه عدد الکی هست)

subtotal = 0          # جمع کل خریدها، هنوز تخفیف نخورده
item_count = 0        # کلاً چند تا جنس برداشته شده

print("=" * 40)
print("   Small Shop Cash Register - v1")
print("=" * 40)

# منو هی تکرار میشه تا وقتی فاکتور بگیریم یا خارج بشیم
while True:
    print()
    print("1) Add item")
    print("2) Show current total")
    print("3) Print invoice and finish")
    print("0) Exit without invoice")
    choice = input("Choice: ").strip()

    match choice:
        case "1":
            name = input("Item name: ").strip()

            # تا وقتی یه قیمت درست (عدد صحیح و بزرگ‌تر از صفر) نده، دوباره می‌پرسیم
            while True:
                text = input("Unit price (Toman): ").strip()
                if text.isdecimal() and int(text) > 0:
                    price = int(text)
                    break
                print("Please enter a positive whole number.")

            # برای تعداد هم همین داستانه
            while True:
                text = input("Quantity: ").strip()
                if text.isdecimal() and int(text) > 0:
                    qty = int(text)
                    break
                print("Please enter a positive whole number.")

            # پول این جنس رو حساب کن و بریز روی جمع کل
            line_total = price * qty
            subtotal += line_total
            item_count += qty
            print(f"{name}: {qty} x {price:,} = {line_total:,} Toman")

        case "2":
            print(f"Items: {item_count}   Current total: {subtotal:,} Toman")

        case "3":
            # وقتی چیزی نخریده، فاکتور دادن معنی نداره
            if item_count == 0:
                print("No items yet.")
            else:
                # حواست باشه اول باید سقف بزرگ‌تر چک بشه، وگرنه ده درصد هیچ‌وقت اعمال نمیشه
                if subtotal >= 2_000_000:
                    percent = 10
                elif subtotal >= 500_000:
                    percent = 5
                else:
                    percent = 0

                # اول تخفیف رو کم می‌کنیم، بعد مالیات رو روی مبلغ باقی‌مونده حساب می‌کنیم
                discount = subtotal * percent // 100
                after_discount = subtotal - discount
                tax = after_discount * TAX_PERCENT // 100
                total = after_discount + tax

                # چاپ فاکتور
                print()
                print("=" * 40)
                print("                INVOICE")
                print("=" * 40)
                print(f"{'Items':<14}: {item_count:>12}")
                print(f"{'Subtotal':<14}: {subtotal:>12,} Toman")
                print(f"{'Discount':<14}: {discount:>12,} Toman ({percent}%)")
                print(f"{'Tax':<14}: {tax:>12,} Toman ({TAX_PERCENT}%)")
                print("-" * 40)
                print(f"{'Total to pay':<14}: {total:>12,} Toman")
                break

        case "0":
            print("Goodbye!")
            break

        # هر چیز دیگه‌ای وارد بشه
        case _:
            print("Invalid choice.")