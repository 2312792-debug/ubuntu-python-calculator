#!/usr/bin/env python3

def tinh_tong(n):
    return sum(range(1, n+1))

def tinh_tich(n):
    tich = 1
    for i in range(1, n+1):
        tich *= i
    return tich

def tim_min(ds):
    if not ds:
        return None
    return min(ds)

def main():
    print("=== CHUONG TRINH TINH TOAN CO BAN ===")
    
    try:
        n = int(input("Nhap n: "))
        if n <= 0:
            print("Nhap so duong!")
            return
    except:
        print("Loi du lieu!")
        return

    print("Tong tu 1 den", n, ":", tinh_tong(n))
    print("Tich tu 1 den", n, ":", tinh_tich(n))

    s = input("Nhap danh sach so (cach nhau): ")
    ds = [int(x) for x in s.split() if x.isdigit()]
    m = tim_min(ds)
    if m is not None:
        print("So nho nhat:", m)
    else:
        print("Danh sach rong!")

if __name__ == "__main__":
    main()
