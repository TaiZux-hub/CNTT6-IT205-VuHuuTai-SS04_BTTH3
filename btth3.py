num = int(input("Hay nhap so luong hoa don trong ca: "));

max = None;
min = None;

for i in range(1, num + 1) :
    price_num = int(input(f"Nhap gia tri cua hoa don thu {i}:"));
    if(max is None or price_num > max) :
        max = price_num;
    if(min is None or price_num < min) :
        min = price_num;

print("--- KET QUA KIEM TOAN CA RIKKEI STORE ---");
print(f"Hoa don co gia tri cao nhat: {max} VND");
print(f"Hoa don co gia tri thap nhat: {min} VND");