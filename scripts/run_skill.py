#!/usr/bin/env python3
"""Python runner and input validator for hpe-gpp-retail-pharmacy-sop."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
