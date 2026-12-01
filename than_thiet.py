"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    ds = []
    for b in buyers:
        ds.append(b.strip().upper())
    result = []
    for b in ds:  # gọi count() trong vòng lặp nên O(n^2)
        if ds.count(b) >= min_orders and b not in result:
            result.append(b)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    if len(buyers) == 0:
        return []
    ds = []
    for b in buyers:
        ds.append(b.strip().upper())
    ds.sort()  # sắp xếp O(n log n)
    result = []
    cur = ds[0]
    dem = 1
    for i in range(1, len(ds)):  # duyệt 1 vòng O(n)
        if ds[i] == cur:
            dem += 1
        else:
            if dem >= min_orders:
                result.append(cur)
            cur = ds[i]
            dem = 1
    if dem >= min_orders:
        result.append(cur)
    return result


if __name__ == "__main__":
    tests = [
        (["KH01", "KH02", "KH01"], 2),
        (["KH03", "kh03 ", " KH03"], 2),
        (["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["kh05", "KH05"], 2),
        ([], 2),
    ]
    for i in range(len(tests)):
        a, m = tests[i]
        print("Bộ", i + 1, ":", loyal_customers(a, m), loyal_customers_fast(a, m))
