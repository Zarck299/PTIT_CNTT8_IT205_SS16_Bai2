#Phân tích:
#(1) Khi thực hiện: new_prescription = old_prescriptionthì cả hai biến sẽ cùng trỏ đến cùng một List
#nên new_prescription.append("Oresol") thực chất là thêm phần tử vào chính danh sách chung đó, khiến:
# yesterday_prescription cũng bị thay đổi ngoài ý muốn.
#(2) khi muốn tạo 1 bản sao độc lập của list ta có thể dùng:
# + phương thức copy()
# + dùng hàm list()
#(3) lệnh new_prescription[0].replace("Panadol", "Paracetamol") không có tác dụng vì String là bất biến(immutable)
#(4) sửa lại lệnh ở câu 3 như sau:
# new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
#Phần code:
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]
def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)