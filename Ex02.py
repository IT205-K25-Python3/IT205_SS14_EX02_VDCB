'''
PHAN TICH LOI:

1. Bien total_points duoc khai bao o dong 2 la bien toan cuc (Global) hay cuc bo (Local)? Tai sao?
   - Bien total_points o dong 2 la bien toan cuc (Global).
   - Ly do: No duoc khai bao ben ngoai moi ham (function), nen co the duoc truy cap tu bat cu noi nao trong chuong trinh.

2. Hieu bao loi: UnboundLocalError: local variable 'total_points' referenced before assignment.
   - Tai sao Python coi total_points ben trong ham la bien cuc bo (local variable) du ngoai da khai bao roi?
   - Ly do: Khi Python doc den dong code: total_points = total_points + points_earned ben trong ham, no nhan thay phep gan (=) ben trai.
   - Theo quy tac, Python tu dong cho rang moi bien duoc gan gia tri ben trong ham se la bien cuc bo (local).
   - Do do, khi thuc hien phep tinh 'total_points + points_earned', Python co gang doc gia tri cua bien cuc bo 'total_points' ma chua bao gio duoc gan gia tri trong ham nay (vì no chua duoc tao ra), dan den loi UnboundLocalError.

3. Neu chung ta chi muon doc (print) bien total_points ben trong ham thay vi thay doi (gan) thi chuong trinh co bi loi khong?
   - Khong bi loi.
   - Ly do: Neu chi doc, Python se tim bien trong pham vi cuc bo truoc. Khong tim thay, no se tra ve bien toan cuc. Loi chi xay ra khi co phep gan (=) tao ra bien cuc bo moi.

4. Cach sua 1: Tu khoa (keyword) nao trong Python giup khai bao ben trong ham: "Hay su dung va thay doi bien toan cuc o ben ngoai"?
   - Tu khoa la: global.
   - Lenh: global total_points (de gan vao dau ham).

5. Cach sua 2 (Clean code hon - Uu tien): Thay vi can thiep truc tiep vao bien toan cuc, mot ham tot (pure function) nen nhan tham so dau vao va dung lenh gi de tra ve tong diem da cong?
   - Ham nen nhan tham so: current_points va points_earned.
   - Lenh tra ve: return current_points + points_earned.
   - Loi ich: Ham khong phu thuoc vao bien toan cuc, de test, de du tri va re-use.
'''

def add_reward_points(current_points, points_earned):
    '''
    Cong diem thuong vao tong diem hien co.
    Tham so:
        current_points: Tong diem hien tai cua khach hang
        points_earned: So diem moi duoc thuong
    Tra ve:
        new_total: Tong diem moi sau khi cong
    '''
    new_total = current_points + points_earned
    return new_total


total_points = 100

updated_points = add_reward_points(total_points, 50)

total_points = updated_points

print("Da cong them", 50, "diem.")
print("Tong diem hien tai cua khach hang:", total_points)