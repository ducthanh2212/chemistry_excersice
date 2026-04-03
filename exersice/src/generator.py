from collections import deque

def solve_synthesis(start_substances, target_formula, all_data):
    # Tổ chức lại dữ liệu phản ứng thành dạng dễ truy vấn
    # rules = { reaction_id: { 'reactants': set(), 'products': set(), 'text': str } }
    rules = {}
    for row in all_data:
        rid = row['id']
        if rid not in rules:
            rules[rid] = {'reactants': set(), 'products': set(), 'text': row['equation_text']}
        if row['role'] == 'reactant':
            rules[rid]['reactants'].add(row['formula'])
        else:
            rules[rid]['products'].add(row['formula'])

    # Thuật toán Suy diễn tiến (Forward Chaining)
    known_substances = set(start_substances)
    path = []
    used_reactions = set()

    progress = True
    while progress:
        progress = False
        for rid, rule in rules.items():
            if rid not in used_reactions and rule['reactants'].issubset(known_substances):
                # Nếu đủ chất tham gia, "kích hoạt" phản ứng
                known_substances.update(rule['products'])
                path.append(rule['text'])
                used_reactions.add(rid)
                progress = True
                if target_formula in known_substances:
                    return path # Tìm thấy mục tiêu!
                    
    return None # Không thể điều chế