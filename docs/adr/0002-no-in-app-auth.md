# Không xác thực trong ứng dụng

App **không có đăng nhập/phân quyền**. Truy cập được kiểm soát hoàn toàn bằng
**cách ly mạng nội bộ** — app chỉ chạy trong mạng ngân hàng, cùng vùng mạng với
MySQL (`10.10.1.68`).

Đánh đổi: đơn giản, không phụ thuộc hạ tầng SSO. Chấp nhận được vì UI **chỉ đọc**
và mạng đã hạn chế truy cập. Nếu triển khai rộng hơn, hoặc bộ phận bảo mật yêu cầu
truy vết theo người dùng, cần nâng lên `st.login`/OIDC và xem lại quyết định này.
