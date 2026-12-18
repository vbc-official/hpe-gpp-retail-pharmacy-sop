#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "356",
  "slug": "hpe-gpp-retail-pharmacy-sop",
  "title": "Chuẩn hóa bộ SOP vận hành Nhà thuốc đạt chuẩn Thực hành tốt (GPP)",
  "description": "Xây dựng hệ thống Quy trình thao tác chuẩn (SOP) và hồ sơ pháp lý vận hành Nhà thuốc bán lẻ đạt chuẩn Thực hành tốt cơ sở bán lẻ thuốc (GPP), sẵn sàng thẩm định cấp mới, tái đánh giá định kỳ và hậu kiểm.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin nhân sự & Chứng chỉ hành nghề",
      "detail": "Chứng chỉ hành nghề dược của Dược sĩ phụ trách chuyên môn và bằng cấp chuyên môn của toàn bộ nhân viên bán thuốc."
    },
    {
      "field": "Mặt bằng & Trang thiết bị nhà thuốc",
      "detail": "Sơ đồ mặt bằng (tối thiểu 10m2), khu vực trưng bày, khu vực ra lẻ, máy lạnh, nhiệt ẩm kế tự ghi, máy tính kết nối mạng."
    },
    {
      "field": "Danh mục nhóm thuốc kinh doanh",
      "detail": "Xác định nhà thuốc có kinh doanh thuốc phải kiểm soát đặc biệt (gây nghiện, hướng thần, tiền chất, thuốc độc, phóng xạ) hay không."
    },
    {
      "field": "Phần mềm quản lý nhà thuốc",
      "detail": "Thông tin phần mềm quản lý đã tích hợp API liên thông với Cơ sở dữ liệu Dược quốc gia."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện cơ sở vật chất và bố trí khu vực GPP",
      "actions": [
        "Đảm bảo diện tích tối thiểu 10m2, có khu vực riêng cho thuốc kê đơn, thuốc không kê đơn, khu vực tư vấn, khu vực ra lẻ và khu vực sản phẩm không phải thuốc (TPCN, mỹ phẩm, TTBYT).",
        "Lắp đặt nhiệt ẩm kế tự ghi đã hiệu chuẩn còn hạn, duy trì điều kiện bảo quản chuẩn (nhiệt độ <= 30 độ C, độ ẩm <= 75%) và bố trí tủ khóa riêng cho thuốc cần kiểm soát đặc biệt (nếu có)."
      ]
    },
    {
      "stepTitle": "Soạn thảo đầy đủ bộ Quy trình thao tác chuẩn (SOP)",
      "actions": [
        "Xây dựng tối thiểu 6-10 SOP cốt lõi: Mua thuốc và kiểm soát chất lượng; Bán thuốc theo đơn; Bán thuốc không kê đơn; Bảo quản và theo dõi chất lượng; Giải quyết khiếu nại và thu hồi thuốc; Đào tạo nhân sự; Vệ sinh nhà thuốc.",
        "Ban hành đầy đủ các sổ sách/biểu mẫu ghi chép đi kèm (hoặc quản lý điện tử): Sổ theo dõi nhiệt độ độ ẩm 2 lần/ngày, Sổ kiểm nhập, Sổ theo dõi ADR, Sổ theo dõi thuốc cận date."
      ]
    },
    {
      "stepTitle": "Thiết lập kết nối Liên thông Dược quốc gia và Đơn thuốc điện tử",
      "actions": [
        "Đăng ký tài khoản liên thông dữ liệu Dược quốc gia tại Sở Y tế và cấu hình đồng bộ hóa đơn nhập - xuất hàng ngày trên phần mềm nhà thuốc.",
        "Kiểm tra quy trình tiếp nhận và gạch đơn thuốc điện tử quốc gia, đảm bảo không bán thuốc kê đơn (kháng sinh, corticoid, thuốc tim mạch) khi không có đơn hợp lệ."
      ]
    },
    {
      "stepTitle": "Lập hồ sơ đề nghị cấp/cấp lại GCN Đủ điều kiện kinh doanh dược & GPP",
      "actions": [
        "Tổng hợp Đơn đề nghị, bản sao Chứng chỉ hành nghề dược, sơ đồ mặt bằng, danh mục trang thiết bị, danh mục SOP và tài liệu kỹ thuật GPP.",
        "Nộp hồ sơ tại Sở Y tế địa phương và chuẩn bị hiện trường tiếp đoàn thẩm định thực tế theo Bảng điểm đánh giá GPP (Checklist Phụ lục II Thông tư 02/2018/TT-BYT)."
      ]
    },
    {
      "stepTitle": "Tự thanh tra định kỳ và duy trì tuân thủ sau cấp phép",
      "actions": [
        "Tổ chức tự kiểm tra (Self-inspection) hàng quý theo bảng điểm GPP, kiểm tra hạn dùng thuốc (lập danh sách cảnh báo trước 6 tháng) và hiệu chuẩn nhiệt ẩm kế hàng năm.",
        "Đảm bảo Dược sĩ phụ trách chuyên môn có mặt trong giờ hoạt động hoặc thực hiện ủy quyền bằng văn bản đúng quy định khi vắng mặt."
      ]
    }
  ],
  "rules": [
    "Điều kiện bảo quản tiêu chuẩn nhà thuốc GPP: Nhiệt độ <= 30 độ C, Độ ẩm tương đối <= 75% (ghi nhận tự động hoặc thủ công tối thiểu 2 lần/ngày: sáng và chiều).",
    "Phân tách 100% khu vực trưng bày: Thuốc kê đơn (cần có chữ 'Thuốc kê đơn') | Thuốc không kê đơn | Sản phẩm không phải thuốc (ghi rõ 'Sản phẩm này không phải là thuốc').",
    "Chấm điểm GPP (Phụ lục II): Nhà thuốc đạt GPP khi không mắc điểm không chấp nhận (lỗi nghiêm trọng) và tổng điểm đạt >= 90% tổng điểm tối đa."
  ],
  "pitfalls": [
    "Để lẫn thực phẩm bảo vệ sức khỏe hoặc mỹ phẩm vào tủ thuốc mà không có vách ngăn và biển hiệu phân biệt rõ ràng.",
    "Nhiệt ẩm kế tự ghi hết hạn hiệu chuẩn hoặc không có dữ liệu ghi nhận liên tục trong các ngày nghỉ lễ.",
    "Bán thuốc kê đơn (đặc biệt là kháng sinh) không có đơn hoặc không cập nhật dữ liệu xuất nhập lên Cổng Dược quốc gia đúng hạn."
  ],
  "checklist": [
    "Bộ 10 Quy trình thao tác chuẩn (SOP) GPP kèm đầy đủ biểu mẫu, sổ theo dõi chuẩn hóa.",
    "Sơ đồ bố trí mặt bằng nhà thuốc và danh mục trang thiết bị (nhiệt ẩm kế, máy lạnh, phần mềm).",
    "Bảng tự chấm điểm thẩm định GPP theo Phụ lục II Thông tư 02/2018/TT-BYT.",
    "Tài liệu hướng dẫn nhân sự bán thuốc quy trình tiếp nhận đơn điện tử và liên thông Dược quốc gia."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
