print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age =  int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

#Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 55:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")

    if donor_age < 18:
        print("Under 18 years old.")
    if donor_weight < 55:
        print("Underweight.")
# Đang sử dụng sai toán tử logic OR thay vì AND
# Khi thực hiện với tuổi 15 và nặng 55kg thì nó vẫn đảm bảo đủ điều kiện
# AND là khi tất cả đều kiện đúng thì mới trả về true thỏa mãn (true)
# OR là chỉ cần có 1 điều kiện đúng thì sẽ trả về thỏa mãn (true)
