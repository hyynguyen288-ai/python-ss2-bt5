patient_name = input("Nhập họ và tên: ").strip()
patient_age = int(input("Nhập tuổi: "))
spo2_level = int(input("Nồng độ oxy trong máu là: "))
heart_rate = int(input("Nhập nhịp tim/ phút"))
has_insurance = input("Có bảo hiểm y tế ko? Có/Không: ").strip().lower()

if patient_name == '' or patient_age < 0 or spo2_level < 0 or heart_rate <0 or has_insurance not in ['có', 'không'] :
    print('Nhập lỗi')
else:
    if spo2_level < 90 or heart_rate > 120:
        print('Báo động ĐỎ (Cấp cứu khẩn)')
    elif 90 <=spo2_level<= 95 or 100 <=heart_rate <= 120:
        print("Báo động VÀNG (Theo dõi sát)")
    else:
        print('XANH (Khám thường):')

    expense = 500000
    if patient_age < 6 or patient_age >= 80:
        expense = 0
        print('Miễn phí viện phí')
    elif has_insurance == 'có':
        expense = 500000 / 2
        print('Giảm 50% viện phí')
    else: 
        print('Viện phí 500k')
    print("Số tiền cần trả:", int(expense), "VND")