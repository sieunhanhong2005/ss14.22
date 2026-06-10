# bien total_points duoc khai bao o dong 2 la bien toan cuc boi vi no duoc dinh nghia o cap ngoai cung cua file
# vi o phep tinh total + point python co gang tim kiem gia tri cua bien cuc bo total_point de tinh toan tuy nhien bien cuc bo nay chua tung duoc khoi tao hay gan gia tri nao truoc do dan den loi tham chieu den bien cuc bo truoc khi gan du lieu 
# Neu chi doc bien total_point o ben trong ham ma ko thuc hien phep gan de thay doi gia tri cua no chuong trinh se hoat dong hoan toan binh thuong va ko xay ra loi 
# cach sua 1: tu khoa giup khai bao su dung va thay doi bien toan cuc ben trong ham la global. dong lenh khai bao chinh xac la global total_points
# cach sua 2: 1 ham tot nen nhan vao tham so va dung lenh return de tra kete qua tong diem da cong ra ngoai

total_points = 100

def add_reward_points(current_points, points_earned):
    print("Da cong them", points_earned, "diem.")
    return current_points + points_earned

total_points = add_reward_points(total_points, 50)

print("Tong diem hien tai cua khach hang:", total_points)