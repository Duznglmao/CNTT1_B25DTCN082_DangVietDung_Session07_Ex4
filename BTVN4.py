"""
Input:
- order_id: ID của đơn hàng cần tra cứu lịch sử thanh toán.

Output:
- Nếu thành công: Trả về trạng thái thanh toán và phương thức thanh toán của đơn hàng.
- Nếu thất bại:
Trả về lỗi nếu không tìm thấy đơn hàng.
Trả về thông báo nếu xảy ra lỗi hệ thống.

Đề xuất giải pháp

Giải pháp 1: Lưu dữ liệu bằng List
- Duyệt từng phần tử trong danh sách để tìm order_id.
- Dễ hiểu.
- Khi dữ liệu lớn sẽ tìm kiếm chậm vì phải duyệt lần lượt từng phần tử.

Giải pháp 2: Lưu dữ liệu bằng Dict
- Dùng order_id làm key để tra cứu trực tiếp.
- Tốc độ tìm kiếm nhanh hơn rất nhiều khi dữ liệu lớn.

So sánh hai giải pháp
- Tốc độ tìm kiếm
List: Chậm
Dict: Nhanh

- Bộ nhớ tiêu hao
List: Ít hơn
Dict: Nhiều hơn một chút

- Độ dễ hiểu
List: Dễ
Dict: Dễ

- Khả năng bảo trì
List: Tốt
Dict: Tốt

- Phù hợp dữ liệu lớn
List: Không
Dict: Có

Kết luận: Em chọn sử dụng Dict vì tốc độ tra cứu nhanh, phù hợp với hệ thống có nhiều đơn hàng.
"""

from fastapi import FastAPI, HTTPException, status

app = FastAPI()

orders_db = {
    1: {
        "id": 1,
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER",
    },
    2: {
        "id": 2,
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE",
    },
}


@app.get("/orders/{order_id}/payment")
def get_order_payment(order_id: int):
    try:
        order = orders_db.get(order_id)

        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Không tìm thấy đơn hàng",
            )

        return {
            "payment_status": order["payment_status"],
            "method": order["method"],
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Đã xảy ra lỗi hệ thống. Vui lòng thử lại sau.",
        )
