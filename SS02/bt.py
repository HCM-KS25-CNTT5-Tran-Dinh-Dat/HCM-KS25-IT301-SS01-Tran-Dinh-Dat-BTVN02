
def has_duplicate_v1(codes):
    """
    Giải pháp 1: So sánh từng cặp mã vận đơn.
    Thời gian: O(n²), bộ nhớ phụ: O(1).
    """
    for i in range(len(codes)):
        for j in range(i + 1, len(codes)):
            code_1 = normalize_code(codes[i])
            code_2 = normalize_code(codes[j])

            if code_1 == code_2:
                return True

    return False


def has_duplicate_v2(codes):
    """
    Giải pháp 2: Chuẩn hóa, sắp xếp rồi so sánh liền kề.
    Thời gian: O(n log n), bộ nhớ phụ: O(n).
    """
    normalized_codes = []

    for code in codes:
        normalized_codes.append(normalize_code(code))

    normalized_codes.sort()

    for i in range(len(normalized_codes) - 1):
        if normalized_codes[i] == normalized_codes[i + 1]:
            return True

    return False


def print_check_message(codes):
    """
    Sử dụng giải pháp 2 để kiểm tra trước khi in.
    """
    if len(codes) == 0:
        return "Chưa có vận đơn để in."

    if has_duplicate_v2(codes):
        return "Phát hiện mã vận đơn trùng, dừng in."

    return f"Không có mã trùng, in {len(codes)} vận đơn."
