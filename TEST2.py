def new_func():
    print("-----dang ky tai khoan-----")
    quantity = input("so luong tai khoan : ")
    while True:
        if quantity.isdigit() and int(quantity) > 0:
            quantity = int(quantity)
            break
        else:
            quantity = input("so luong tai khoan : ")
    register = {}
    for _ in range(quantity):
        print("---Ban da dang ky---")
        id = input("dang ki id : ")
        password = input("tao mat khau : ")
        register[id] = password
    while True:
        id_input = input("nhap id : ")
        password_input = input("nhap password : ")
        if id_input in register and register[id_input] == password_input:
            print("-----welcome-----")
            break
        else:
            print("---id hoac password khong dung---")

new_func()