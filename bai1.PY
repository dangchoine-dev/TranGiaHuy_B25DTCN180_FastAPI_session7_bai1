from fastapi import FastAPI, HTTPException
app = FastAPI()
orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]
@app.get("/orders/{order_id}")
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return {
                "id": order["id"],
                "customer_name": order["customer_name"],
                "total_amount": order["total_amount"]
            }
    raise HTTPException(status_code=404, detail="Order not found")
# STT 1
# dữ liệu gửi lên order_id = 999
# kết quả hiện tại 200 OK
# kết quả đúng 404 Not Found
# lỗi phát hiện Trả sai mã HTTP
# STT 2
# dữ liệu gửi lên order_id = 1
# kết quả hiện tại Trả cả profit_margin và supplier_id
# kết quả đúng Chỉ trả id customer_name total_amount
# lỗi phát hiện Lộ thông tin nhạy cảm