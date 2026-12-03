# Phân tích lỗi: số dư tiết kiệm online

## 1. Chạy tay balance_after(10000000, 6, 3)

| Tầng (years) | Giá trị trả về | Lãi được tính trên |
|---|---:|---:|
| 1 | 10.600.000 | 10.000.000 (principal ban đầu) |
| 2 | 11.200.000 | 10.000.000 (principal ban đầu) |
| 3 | 11.800.000 | 10.000.000 (principal ban đầu) |

Mã cũ luôn cộng `principal * rate // 100`, nên lãi mỗi năm đều tính trên số tiền gửi ban đầu, không tính trên số dư đã gồm lãi của năm trước. Năm 1 vẫn đúng vì số dư đầu năm 1 chính là `principal`, nên phép tính lãi ban đầu đúng.

## 2. Phần ghép đúng

Mỗi tầng phải tính số dư mới từ số dư hiện tại: `next_balance = principal + principal * rate // 100`, sau đó gọi đệ quy với `next_balance` và `years - 1`. Trường hợp cơ sở là `years == 0`, trả về `principal`.

Với 10.000.000đ, lãi 6%: năm 1 là 10.600.000đ; năm 2 là 11.236.000đ; năm 3 là 11.910.160đ. Vì vậy `balance_after(10000000, 6, 3)` trả về `11910160`.

## 3. years = 0 và cơ sở đúng

Ở mã hiện tại, khi gọi `balance_after(10000000, 6, 0)`, điều kiện `years == 1` sai và hàm tiếp tục gọi `balance_after(10000000, 6, -1)`, rồi -2, -3,... nên không tiến tới cơ sở và cuối cùng gây `RecursionError`.

Cần đổi trường hợp cơ sở thành `if years == 0: return principal`. Đây là đầu vào hợp lệ nhỏ nhất và số dư sau 0 năm chính là số tiền gửi.

## 4. Chạy tay history(10000000, 6, 2)

- Tầng `years = 0` trả về `[10000000]`.
- Tầng `years = 1` gọi `.append(10600000)` trên list đó. `append` sửa list tại chỗ nhưng trả về `None`, nên tầng `years = 1` trả về `None`.
- Tầng `years = 2` nhận `None` từ lời gọi nhỏ hơn rồi thực hiện `None.append(...)`, gây `AttributeError`.

## 5. history sau khi sửa; số lời gọi

Bản sửa không gọi `balance_after` ở mỗi tầng. Mỗi tầng gọi `history` với `years - 1`, lấy số dư cuối cùng từ `balances[-1]`, tính lãi trên số dư đó, thêm số dư mới vào list rồi trả về list.

Với `years = n`, có n bước gọi đệ quy và 1 lần gọi ở trường hợp cơ sở, tức n + 1 lần gọi hàm `history` tổng cộng. Cách này chỉ cần một chuỗi đệ quy tuyến tính, không lặp lại việc tính `balance_after` từ đầu ở từng tầng.

## 6. Làm tròn từng năm và làm tròn ở cuối

Ngân hàng quy định lãi phải làm tròn xuống tới đồng ngay trong từng năm. Số dư đã làm tròn của năm trước là cơ sở tính lãi năm sau; giữ phần lẻ qua nhiều năm rồi mới làm tròn sẽ tạo ra kết quả khác.

| Số tiền | Lãi suất | Số năm | Làm tròn từng năm | Làm tròn ở cuối |
|---:|---:|---:|---:|---:|
| 999đ | 7% | 2 | 1.142đ | 1.143đ |

Tính từng năm: năm 1 lãi `999 * 7 // 100 = 69`, số dư 1.068đ; năm 2 lãi `1068 * 7 // 100 = 74`, số dư 1.142đ. Nếu không làm tròn năm 1 mà tính một lần ở cuối: `999 * 1,07 * 1,07 = 1143,8499`, làm tròn xuống cuối cùng được 1.143đ.
