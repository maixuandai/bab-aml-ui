# UI chỉ đọc — không sinh file NHNN, không import log / update status

AML UI chỉ phục vụ tra cứu: tìm kiếm, xem, và export Excel trên `REPORTS`,
`AML_REPORT_RECORDS` và `SBV_TRANSACTION_LOGS`. UI **không bao giờ ghi** vào database.

Việc (a) tổng hợp `REPORTS` + `AML_REPORT_RECORDS` thành file `.TXT` gửi NHNN, và
(b) import file log NHNN vào `SBV_TRANSACTION_LOGS` rồi `UPDATE` ngược
`AML_REPORT_RECORDS.status = 'S'` — là các tiến trình nền riêng, **cố ý nằm ngoài
phạm vi** UI này, dù phần bối cảnh nghiệp vụ mô tả cả pipeline. Ghi lại để người
đọc sau không thắc mắc "sao UI không update status".
