# AML UI

Công cụ web nội bộ (Streamlit) để BAC A BANK **tra cứu** các báo cáo AML đã gửi NHNN và trạng thái xử lý trả về. Chỉ đọc: tìm kiếm, xem, export Excel.

## Language

**Report**:
Một báo cáo AML theo ngày mà ngân hàng nộp cho NHNN — một dòng trong `REPORTS`, được vật chất hoá thành file `.TXT`. Định danh bởi `reportType` + `tnxDate` + `sequence`.
_Avoid_: file báo cáo, batch

**Report Record**:
Một dòng giao dịch bên trong một Report (`AML_REPORT_RECORDS`), là con của Report qua `reportId`. Dữ liệu gốc nằm trong `payload`/`rowContent`.
_Avoid_: record, transaction, dòng

**SBV Transaction Log**:
Một mục xác nhận do NHNN trả về cho từng giao dịch đã xử lý (`SBV_TRANSACTION_LOGS`), đối chiếu ngược về Report Record.
_Avoid_: log, response

**Report Type**:
Loại báo cáo — chỉ có **CTR**, **DWT**, **EFT**.

**Record Status**:
Trạng thái xử lý của một Report Record: **P** = chờ NHNN xử lý; **S** = NHNN đã xử lý thành công. Giá trị `NULL` mang nghĩa tương đương **P** (chưa xử lý).
_Avoid_: state, tình trạng

**NHNN**:
Ngân hàng Nhà nước Việt Nam — cơ quan nhận báo cáo. Trong code/DB dùng mã **SBV** (State Bank of Vietnam) cho cùng thực thể này.
_Avoid_: dùng lẫn lộn "NHNN" và "SBV" trong code — code luôn dùng `SBV`.
