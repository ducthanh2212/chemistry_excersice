from database import ChemDB
from generator import solve_synthesis

def main():
    # 1. Khởi tạo kết nối Database
    db = ChemDB()
    
    # 2. Lấy toàn bộ "Luật dẫn" (Phản ứng) từ Cơ sở tri thức
    all_reactions = db.get_all_reactions()
    
    # 3. Định nghĩa "Bộ nhớ làm việc" (Working Memory) - Các chất ban đầu đề bài cho
    initial_substances = ['NaCl', 'H2O', 'S', 'O2']
    
    # 4. Danh sách các chất mục tiêu cần điều chế
    targets = ['Na', 'HCl', 'Na2SO4']
    
    print("--- HỆ THỐNG TỰ ĐỘNG TÌM KIẾM QUY TRÌNH ĐIỀU CHẾ ---")
    print(f"Chất đầu vào: {', '.join(initial_substances)}\n")

    for target in targets:
        print(f"Đang tìm cách điều chế {target}...")
        # Gọi Bộ suy diễn để tìm giải pháp tự động [cite: 39]
        result_path = solve_synthesis(initial_substances, target, all_reactions)
        
        if result_path:
            print(f" Thắng lợi! Chuỗi phản ứng để có {target}:")
            for i, step in enumerate(result_path, 1):
                print(f"  Bước {i}: {step}")
        else:
            print(f" Thất bại: Không tìm thấy lộ trình điều chế {target} từ tri thức hiện có.")
        print("-" * 30)

if __name__ == "__main__":
    main()