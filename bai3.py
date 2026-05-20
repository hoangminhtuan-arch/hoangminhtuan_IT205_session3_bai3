for i in range(1, 4):

    print(f"\nNhap thong tin nhan vien thu {i}")

    id_staff = input("Nhap ma nhan vien: ").strip()
    name_staff = input("Nhap ho va ten: ").strip()
    working_department = input("Nhap phong ban: ").strip()

    if id_staff == "" or name_staff == "":
        print("[CANH BAO] Du lieu ten hoac ma khong hop le! Huy bo tao ho so cho nhan vien nay.")
        continue


    print(f"Ma nhan vien: {id_staff}")
    print(f"Ho va ten: {name_staff}")
    print(f"Phong ban: {working_department}")

print("\nDa hoan thanh  3 nhan su moi.")