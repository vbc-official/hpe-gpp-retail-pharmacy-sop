# Chuẩn hóa bộ SOP vận hành Nhà thuốc đạt chuẩn Thực hành tốt (GPP)

> **Nhóm chuyên môn:** Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục | **Kho độc lập:** `vbc-official/hpe-gpp-retail-pharmacy-sop` | **Giấy phép:** MIT

Xây dựng hệ thống Quy trình thao tác chuẩn (SOP) và hồ sơ pháp lý vận hành Nhà thuốc bán lẻ đạt chuẩn Thực hành tốt cơ sở bán lẻ thuốc (GPP), sẵn sàng thẩm định cấp mới, tái đánh giá định kỳ và hậu kiểm.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Chuẩn hóa bộ SOP vận hành Nhà thuốc đạt chuẩn Thực hành tốt (GPP)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Chuẩn bị mở mới Nhà thuốc hoặc Quầy thuốc và cần hoàn thiện bộ hồ sơ thẩm định đạt chuẩn GPP tại Sở Y tế.
- Nhà thuốc đến kỳ tái đánh giá duy trì đáp ứng GPP (3 năm/lần) hoặc cần khắc phục các tồn tại sau thanh tra.
- Chủ nhà thuốc muốn chuẩn hóa quy trình nhập hàng, kiểm soát nhiệt độ - độ ẩm, bán thuốc kê đơn và quản lý thuốc phải kiểm soát đặc biệt.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hpe-gpp-retail-pharmacy-sop` để thực hiện: Chuẩn hóa bộ SOP vận hành Nhà thuốc đạt chuẩn Thực hành tốt (GPP)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Chuẩn hóa bộ SOP vận hành Nhà thuốc đạt chuẩn Thực hành tốt (GPP)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Chuẩn hóa bộ SOP vận hành Nhà thuốc đạt chuẩn Thực hành tốt (GPP)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Dược 105/2016/QH13 (và Luật sửa đổi, bổ sung một số điều của Luật Dược) cùng Nghị định 54/2017/NĐ-CP, Nghị định 155/2018/NĐ-CP.
- Thông tư 02/2018/TT-BYT (sửa đổi bởi Thông tư 12/2020/TT-BYT) quy định về Thực hành tốt cơ sở bán lẻ thuốc (GPP).
- Quy định về kết nối liên thông dữ liệu Dược quốc gia và bán thuốc theo đơn điện tử (Thông tư 27/2021/TT-BYT, Thông tư 04/2022/TT-BYT).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin nhân sự & Chứng chỉ hành nghề** | Chứng chỉ hành nghề dược của Dược sĩ phụ trách chuyên môn và bằng cấp chuyên môn của toàn bộ nhân viên bán thuốc. |
| **Mặt bằng & Trang thiết bị nhà thuốc** | Sơ đồ mặt bằng (tối thiểu 10m2), khu vực trưng bày, khu vực ra lẻ, máy lạnh, nhiệt ẩm kế tự ghi, máy tính kết nối mạng. |
| **Danh mục nhóm thuốc kinh doanh** | Xác định nhà thuốc có kinh doanh thuốc phải kiểm soát đặc biệt (gây nghiện, hướng thần, tiền chất, thuốc độc, phóng xạ) hay không. |
| **Phần mềm quản lý nhà thuốc** | Thông tin phần mềm quản lý đã tích hợp API liên thông với Cơ sở dữ liệu Dược quốc gia. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin nhân sự & Chứng chỉ hành nghề": "<Chứng chỉ hành nghề dược của Dược sĩ phụ trách c>",
  "Mặt bằng & Trang thiết bị nhà thuốc": "<Sơ đồ mặt bằng (tối thiểu 10m2), khu vực trưng b>",
  "Danh mục nhóm thuốc kinh doanh": "<Xác định nhà thuốc có kinh doanh thuốc phải kiểm>",
  "Phần mềm quản lý nhà thuốc": "<Thông tin phần mềm quản lý đã tích hợp API liên >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra điều kiện cơ sở vật chất và bố trí khu vực GPP
  - Đảm bảo diện tích tối thiểu 10m2, có khu vực riêng cho thuốc kê đơn, thuốc không kê đơn, khu vực tư vấn, khu vực ra lẻ và khu vực sản phẩm không phải thuốc (TPCN, mỹ phẩm, TTBYT).
  - Lắp đặt nhiệt ẩm kế tự ghi đã hiệu chuẩn còn hạn, duy trì điều kiện bảo quản chuẩn (nhiệt độ <= 30 độ C, độ ẩm <= 75%) và bố trí tủ khóa riêng cho thuốc cần kiểm soát đặc biệt (nếu có).

### Bước 2: Soạn thảo đầy đủ bộ Quy trình thao tác chuẩn (SOP)
  - Xây dựng tối thiểu 6-10 SOP cốt lõi: Mua thuốc và kiểm soát chất lượng; Bán thuốc theo đơn; Bán thuốc không kê đơn; Bảo quản và theo dõi chất lượng; Giải quyết khiếu nại và thu hồi thuốc; Đào tạo nhân sự; Vệ sinh nhà thuốc.
  - Ban hành đầy đủ các sổ sách/biểu mẫu ghi chép đi kèm (hoặc quản lý điện tử): Sổ theo dõi nhiệt độ độ ẩm 2 lần/ngày, Sổ kiểm nhập, Sổ theo dõi ADR, Sổ theo dõi thuốc cận date.

### Bước 3: Thiết lập kết nối Liên thông Dược quốc gia và Đơn thuốc điện tử
  - Đăng ký tài khoản liên thông dữ liệu Dược quốc gia tại Sở Y tế và cấu hình đồng bộ hóa đơn nhập - xuất hàng ngày trên phần mềm nhà thuốc.
  - Kiểm tra quy trình tiếp nhận và gạch đơn thuốc điện tử quốc gia, đảm bảo không bán thuốc kê đơn (kháng sinh, corticoid, thuốc tim mạch) khi không có đơn hợp lệ.

### Bước 4: Lập hồ sơ đề nghị cấp/cấp lại GCN Đủ điều kiện kinh doanh dược & GPP
  - Tổng hợp Đơn đề nghị, bản sao Chứng chỉ hành nghề dược, sơ đồ mặt bằng, danh mục trang thiết bị, danh mục SOP và tài liệu kỹ thuật GPP.
  - Nộp hồ sơ tại Sở Y tế địa phương và chuẩn bị hiện trường tiếp đoàn thẩm định thực tế theo Bảng điểm đánh giá GPP (Checklist Phụ lục II Thông tư 02/2018/TT-BYT).

### Bước 5: Tự thanh tra định kỳ và duy trì tuân thủ sau cấp phép
  - Tổ chức tự kiểm tra (Self-inspection) hàng quý theo bảng điểm GPP, kiểm tra hạn dùng thuốc (lập danh sách cảnh báo trước 6 tháng) và hiệu chuẩn nhiệt ẩm kế hàng năm.
  - Đảm bảo Dược sĩ phụ trách chuyên môn có mặt trong giờ hoạt động hoặc thực hiện ủy quyền bằng văn bản đúng quy định khi vắng mặt.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Điều kiện bảo quản tiêu chuẩn nhà thuốc GPP: Nhiệt độ <= 30 độ C, Độ ẩm tương đối <= 75% (ghi nhận tự động hoặc thủ công tối thiểu 2 lần/ngày: sáng và chiều).
- Phân tách 100% khu vực trưng bày: Thuốc kê đơn (cần có chữ 'Thuốc kê đơn') | Thuốc không kê đơn | Sản phẩm không phải thuốc (ghi rõ 'Sản phẩm này không phải là thuốc').
- Chấm điểm GPP (Phụ lục II): Nhà thuốc đạt GPP khi không mắc điểm không chấp nhận (lỗi nghiêm trọng) và tổng điểm đạt >= 90% tổng điểm tối đa.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Để lẫn thực phẩm bảo vệ sức khỏe hoặc mỹ phẩm vào tủ thuốc mà không có vách ngăn và biển hiệu phân biệt rõ ràng.
- [!] Nhiệt ẩm kế tự ghi hết hạn hiệu chuẩn hoặc không có dữ liệu ghi nhận liên tục trong các ngày nghỉ lễ.
- [!] Bán thuốc kê đơn (đặc biệt là kháng sinh) không có đơn hoặc không cập nhật dữ liệu xuất nhập lên Cổng Dược quốc gia đúng hạn.

### Checklist đầu ra bắt buộc
- [ ] Bộ 10 Quy trình thao tác chuẩn (SOP) GPP kèm đầy đủ biểu mẫu, sổ theo dõi chuẩn hóa.
- [ ] Sơ đồ bố trí mặt bằng nhà thuốc và danh mục trang thiết bị (nhiệt ẩm kế, máy lạnh, phần mềm).
- [ ] Bảng tự chấm điểm thẩm định GPP theo Phụ lục II Thông tư 02/2018/TT-BYT.
- [ ] Tài liệu hướng dẫn nhân sự bán thuốc quy trình tiếp nhận đơn điện tử và liên thông Dược quốc gia.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hpe-gpp-retail-pharmacy-sop.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hpe-gpp-retail-pharmacy-sop` (Windows) hoặc `~/.gemini/config/plugins/hpe-gpp-retail-pharmacy-sop` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hpe-gpp-retail-pharmacy-sop/` vào `.agents/skills/hpe-gpp-retail-pharmacy-sop` hoặc `.claude/skills/hpe-gpp-retail-pharmacy-sop`.

### Cấu trúc tệp trong Repository
```text
hpe-gpp-retail-pharmacy-sop/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hpe-gpp-retail-pharmacy-sop/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
