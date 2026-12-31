"""README의 그림 두 장을 만듭니다. (표준 라이브러리만 사용)

- architecture: 서비스 아키텍처
- dev-workflow: 개발 · 배포 · 협업 흐름

python profile/assets/build_architecture.py [Chrome 실행 파일 경로]

Chrome 경로를 주지 않으면 SVG만 만듭니다. 아이콘은 icons/의 파일을 SVG 안에 넣습니다.
"""

import base64
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
W = 1920
FONT = "Pretendard, 'Noto Sans KR', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif"
INK, SUB, LINE = "#0F172A", "#475569", "#334155"
PLAN, LIVE = "#D9480F", "#15803D"
PUBLIC, PRIVATE, DB, VPC = "#5B8C00", "#0369A1", "#BE185D", "#7C3AED"

out: list[str] = []
labels: list[str] = []  # 선 위에 오도록 마지막에 그립니다.


def icon(name, x, y, size):
    path = next(HERE.glob(f"icons/{name}.*"))
    kind = "svg+xml" if path.suffix == ".svg" else "png"
    data = base64.b64encode(path.read_bytes()).decode()
    out.append(
        f'<image x="{x}" y="{y}" width="{size}" height="{size}" '
        f'href="data:image/{kind};base64,{data}"/>'
    )


def text(x, y, value, size=15, color=INK, weight=400, anchor="start", to=None):
    (out if to is None else to).append(
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
        f'font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>'
    )


def box(x1, y1, x2, y2, stroke, fill="#fff", width=1.5, dash="", r=10):
    out.append(
        f'<rect x="{x1}" y="{y1}" width="{x2 - x1}" height="{y2 - y1}" rx="{r}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
        f'stroke-dasharray="{dash}"/>'
    )


def pill(x, y, value, color, width):
    out.append(
        f'<rect x="{x}" y="{y}" width="{width}" height="24" rx="12" fill="{color}"/>'
    )
    text(x + width / 2, y + 17, value, 13, "#fff", 700, "middle")


def card(x1, y1, x2, y2, name, title, *lines, stroke="#CBD5E1", size=46):
    box(x1, y1, x2, y2, stroke)
    middle = (y1 + y2) / 2
    icon(name, x1 + 12, middle - size / 2, size)
    top = middle - (len(lines) * 19) / 2 + 6
    text(x1 + size + 24, top, title, 16, weight=700)
    for i, line in enumerate(lines, 1):
        text(x1 + size + 24, top + 19 * i + 1, line, 13.5, SUB)


def arrow(*points, color=LINE, dash="", head=True):
    path = " L".join(f"{x} {y}" for x, y in points)
    marker = {LINE: "a", PLAN: "p"}[color]
    end = f'marker-end="url(#{marker})"' if head else ""
    out.append(
        f'<path d="M{path}" fill="none" stroke="{color}" stroke-width="2.2" '
        f'stroke-linejoin="round" stroke-dasharray="{dash}" {end}/>'
    )


def label(x, y, value, color=LINE, anchor="middle", size=13.5):
    labels.append(
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="600" '
        f'text-anchor="{anchor}" paint-order="stroke" stroke="#fff" stroke-width="5" '
        f'stroke-linejoin="round">{escape(value)}</text>'
    )


def subnet(x1, y1, x2, y2, name, title, color, fill):
    box(x1, y1, x2, y2, color, fill, 2.2, r=6)
    icon(name, x1, y1, 26)
    text(x1 + 34, y1 + 19, title, 15, color, 700)


def marker(name, color):
    return (
        f'<marker id="{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" '
        f'markerHeight="5.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" '
        f'fill="{color}"/></marker>'
    )


def save(name, title, height):
    """지금까지 그린 내용을 파일로 저장하고 다음 그림을 위해 비웁니다."""
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
        f'viewBox="0 0 {W} {height}" font-family="{FONT}"><title>{title}</title>'
        f'<defs>{marker("a", LINE)}{marker("p", PLAN)}</defs>'
        f'<rect width="{W}" height="{height}" fill="#fff"/>{"".join(out)}{"".join(labels)}</svg>'
    )
    out.clear()
    labels.clear()
    target = HERE / f"{name}.svg"
    target.write_text(svg, encoding="utf-8", newline="\n")
    if len(sys.argv) < 2:
        return
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run(
            [sys.argv[1], "--headless", "--disable-gpu", "--hide-scrollbars",
             f"--user-data-dir={profile}", f"--window-size={W},{height}",
             "--force-device-scale-factor=2",
             f"--screenshot={HERE / f'{name}.png'}", target.as_uri()],
            check=True, timeout=60,
        )


# ==============================================================================
# 1. 서비스 아키텍처
# ==============================================================================
text(40, 62, "KORUS 서비스 아키텍처", 34, weight=800)
text(40, 92, "Terraform · Compose 코드 기준 (점선은 예정 기능)", 16, SUB)

# --- AWS, VPC, 가용 영역 ---
box(400, 118, 1896, 1204, "#232F3E", "#FBFCFE", 2, r=8)
icon("aws-cloud", 400, 118, 34)
text(444, 141, "AWS Cloud", 17, "#232F3E", 700)
pill(1560, 130, "Terraform 코드 작성 완료 · 서버 환경 배포 전", PLAN, 324)

box(450, 270, 1465, 1182, VPC, "#FAF7FF", 3, r=8)
icon("aws-vpc-group", 450, 270, 32)
text(492, 292, "VPC", 17, VPC, 800)
for x1, x2, name in ((505, 1115, "가용 영역 A"), (1135, 1415, "가용 영역 C")):
    box(x1, 304, x2, 1166, "#64748B", "#ffffff", 1.6, "7 5", 6)
    text((x1 + x2) / 2, 324, name, 14.5, "#475569", 700, "middle")

for x1, x2 in ((515, 1105), (1145, 1405)):
    subnet(x1, 335, x2, 562, "aws-public-subnet", "퍼블릭 서브넷", PUBLIC, "#F3FAE3")
    subnet(x1, 598, x2, 956, "aws-private-subnet", "프라이빗 서브넷", PRIVATE, "#E8F5FD")
    subnet(x1, 990, x2, 1150, "aws-private-subnet", "격리 DB 서브넷", DB, "#FDEDF5")

# --- VPC 밖: 왼쪽 ---
box(40, 145, 310, 235, "#CBD5E1")
out.append(
    '<g fill="none" stroke="#334155" stroke-width="3"><circle cx="76" cy="179" r="10"/>'
    '<path d="M57 210c0-24 38-24 38 0z" stroke-linejoin="round"/></g>'
)
text(112, 185, "사용자 브라우저", 16, weight=700)
text(112, 206, "HTTPS 접속", 13.5, SUB)

box(40, 300, 310, 425, "#111827", width=2)
icon("vercel", 56, 314, 32)
text(100, 336, "Vercel", 17, weight=700)
pill(222, 314, "운영 중", LIVE, 74)
text(56, 367, "React 웹 화면 (시연용)", 14, SUB)
icon("react", 56, 378, 36)
icon("vitejs", 106, 378, 36)

for y1, name, title, note, state in (
    (440, "raspberrypi", "라즈베리 파이", "현장 온습도 측정", "추가 예정"),
    (680, "claude", "Claude API", "RAG (LLM)", "연동 예정"),
    (770, "openai", "OpenAI API", "ChatGPT · RAG (LLM)", "연동 예정"),
):
    card(40, y1, 310, y1 + 68, name, title, note, stroke=PLAN, size=36)
    pill(222, y1 + 8, state, PLAN, 78)
box(40, 522, 310, 642, PLAN)
icon("qwen", 52, 534, 36)
text(100, 550, "로컬 LLM PC", 16, weight=700)
pill(222, 530, "추가 예정", PLAN, 78)
text(100, 571, "Qwen 계열 (모델 미정)", 13.5, SUB)
icon("ollama", 55, 590, 32)
text(100, 604, "Ollama (후보) · 작업 워커", 13.5, SUB)
text(100, 624, "인바운드 포트 열지 않음", 13.5, SUB)
card(40, 896, 310, 964, "naver", "NAVER CLOVA OCR", "사진 글자 · 수치 추출", size=34)
card(40, 990, 310, 1062, "discord", "Discord", "서버 장애 · 복구 알림", size=42)
# --- VPC 밖: AWS 관리형 서비스 ---
card(620, 146, 890, 228, "aws-route53", "Route 53", "도메인 DNS")
pill(806, 156, "운영 중", LIVE, 74)
card(960, 146, 1230, 228, "aws-acm", "Certificate Manager", "HTTPS 인증서")
card(1545, 366, 1850, 450, "aws-cloudwatch", "CloudWatch 경보", "ALB · EC2 · RDS 지표")
card(1545, 486, 1850, 562, "aws-sns", "SNS", "운영자 이메일로 경보 전달")
card(1545, 640, 1850, 726, "aws-s3", "S3 (비공개)", "원본 문서 · 배포 번들")
card(1545, 746, 1850, 830, "aws-ecr", "ECR", "백엔드 Docker 이미지")
card(1545, 850, 1850, 940, "aws-ssm", "Systems Manager", "Parameter Store 설정값")
card(1545, 990, 1850, 1062, "aws-secrets-manager", "Secrets Manager", "RDS 관리자 암호")
card(1545, 1078, 1850, 1150, "aws-budgets", "Budgets", "월 비용 알림")

# --- 연결: 진입 ---
arrow((310, 187), (620, 187))
label(360, 179, "DNS 조회")
arrow((175, 235), (175, 300))
label(175, 272, "www.korusrag.me")
arrow((310, 215), (350, 215), (350, 382), (415, 382))
label(350, 300, "HTTPS")
arrow((310, 408), (415, 408), color=PLAN, dash="8 6")
label(316, 429, "API 연동 예정", PLAN, "start")
arrow((310, 468), (415, 468), color=PLAN, dash="8 6")
label(316, 459, "측정값 전송", PLAN, "start")
arrow((310, 560), (326, 560), (326, 490), (415, 490), color=PLAN, dash="8 6")
label(331, 506, "mTLS 8443", PLAN, "start", 12)
arrow((485, 408), (530, 408))
arrow((755, 228), (755, 375))
label(765, 256, "api · monitor 도메인", anchor="start")
arrow((1095, 228), (1095, 375))
label(1105, 256, "TLS 인증서", anchor="start")
arrow((1395, 408), (1545, 408))
label(1505, 398, "지표")
arrow((1698, 450), (1698, 486))

# --- 연결: ALB 뒤, 외부 송신 ---
arrow((735, 440), (735, 640))
label(745, 500, "monitor 도메인", anchor="start")
label(745, 519, "HTTP 3000", anchor="start")
arrow((1010, 440), (1010, 628))
label(1020, 500, "api 도메인", anchor="start")
label(1020, 519, "HTTP 8000", anchor="start")
arrow((612, 598), (612, 548))
label(622, 585, "외부 송신 443", anchor="start")
arrow((530, 510), (485, 510))
arrow((415, 522), (346, 522), (346, 714), (310, 714), color=PLAN, dash="8 6")
arrow((346, 714), (346, 804), (310, 804), color=PLAN, dash="8 6")
arrow((415, 540), (374, 540), (374, 930), (310, 930))
arrow((374, 930), (374, 1026), (310, 1026))

# --- 퍼블릭 ---
box(530, 375, 1395, 440, "#8C4FFF", width=2)
icon("aws-alb", 546, 385, 45)
text(604, 403, "Application Load Balancer", 17, weight=700)
text(604, 425, "두 가용 영역에 걸친 공개 진입점 · 도메인별 분기", 13.5, SUB)
card(530, 476, 700, 546, "aws-nat", "NAT", "Gateway 1개", stroke="#8C4FFF", size=42)

box(415, 366, 485, 552, "#8C4FFF", width=2)
icon("aws-igw", 429, 424, 42)
text(450, 486, "Internet", 12.5, INK, 700, "middle")
text(450, 502, "Gateway", 12.5, INK, 700, "middle")

# --- 프라이빗: 모니터링, 앱 ---
box(530, 640, 770, 936, "#ED7100", width=2)
icon("aws-ec2", 542, 651, 40)
text(592, 669, "모니터링 EC2", 16, weight=700)
text(592, 688, "1대 · Docker", 13.5, SUB)
for y, name, title, note in (
    (738, "grafana", "Grafana", "대시보드 · 알림"),
    (808, "prometheus", "Prometheus", "지표 수집"),
    (878, "loki", "Loki", "로그 저장"),
):
    icon(name, 552, y - 21, 42)
    text(610, y - 2, title, 16, weight=700)
    text(610, y + 17, note, 13.5, SUB)

box(905, 628, 1395, 946, "#ED7100", "#FFF9F2", 2, "8 5", 6)
icon("aws-asg-group", 905, 628, 26)
text(1120, 648, "Auto Scaling Group · 1~3대", 14.5, "#B45309", 700)
for x in (922, 1170):
    box(x, 660, x + 176, 936, "#ED7100", width=2)
    icon("aws-ec2", x + 10, 670, 40)
    text(x + 60, 688, "앱 EC2", 16, weight=700)
    text(x + 60, 707, "Docker", 13.5, SUB)
    for y, name, title, note in (
        (808, "fastapi", "FastAPI", "REST API"),
        (878, "alloy", "Alloy", "로그 전송"),
    ):
        icon(name, x + 14, y - 20, 40)
        text(x + 68, y - 2, title, 16, weight=700)
        text(x + 68, y + 17, note, 13.5, SUB)
    icon("docker", x + 14, 729, 38)
    text(x + 68, 754, "Compose", 15, SUB, 600)

arrow((770, 808), (905, 808))
label(837, 778, "/metrics")
label(837, 797, "HTTP 8000")
arrow((905, 878), (770, 878))
label(837, 849, "JSON 로그")
label(837, 868, "HTTP 3100")

# --- 앱과 관리형 서비스 ---
arrow((1395, 683), (1430, 683))
arrow((1500, 683), (1545, 683))
box(1430, 634, 1500, 734, "#8C4FFF", width=2)
icon("aws-endpoint", 1446, 641, 38)
text(1465, 695, "S3", 12.5, INK, 700, "middle")
text(1465, 710, "Gateway", 12, INK, 700, "middle")
text(1465, 725, "Endpoint", 12, INK, 700, "middle")
arrow((1545, 788), (1395, 788))
label(1505, 779, "이미지")
arrow((1545, 895), (1395, 895))
label(1505, 886, "설정값")

# --- DB ---
arrow((1010, 936), (1010, 1034))
label(1020, 978, "TLS 5432", anchor="start")
box(735, 1034, 1090, 1134, "#C925D1", width=2)
icon("aws-rds", 749, 1048, 44)
icon("postgresql", 803, 1048, 44)
text(860, 1066, "RDS PostgreSQL 16", 16, weight=700)
text(860, 1087, "pgvector · Single-AZ", 13.5, SUB)
pill(860, 1098, "기본 꺼짐 · 필요할 때 생성", PLAN, 196)
text(535, 1078, "인터넷 · NAT", 14, DB, 700)
text(535, 1099, "경로 없음", 14, DB, 700)
text(1275, 1078, "DB 서브넷 그룹용", 14, DB, 700, "middle")
text(1275, 1099, "(인스턴스 없음)", 14, DB, 400, "middle")

# --- 범례 ---
arrow((44, 1246), (92, 1246))
text(102, 1251, "코드에 있는 연결", 14, SUB)
arrow((236, 1246), (284, 1246), color=PLAN, dash="8 6")
text(294, 1251, "아직 연동 전 (예정)", 14, SUB)
x = 450
for title, color, fill, step in (
    ("VPC", VPC, "#FAF7FF", 90),
    ("퍼블릭 서브넷", PUBLIC, "#F3FAE3", 150),
    ("프라이빗 서브넷", PRIVATE, "#E8F5FD", 164),
    ("격리 DB 서브넷", DB, "#FDEDF5", 164),
):
    box(x, 1235, x + 28, 1257, color, fill, 2.2, r=4)
    text(x + 37, 1251, title, 14, SUB)
    x += step
save("architecture", "KORUS 서비스 아키텍처", 1290)


# ==============================================================================
# 2. 개발 · 배포 · 협업 흐름
# ==============================================================================
NOT_YET = "AWS 설정 전 · 건너뜀"


def flow(*points):
    """AWS 설정이 없어 아직 실행되지 않는 연결입니다."""
    arrow(*points, color=PLAN, dash="8 6")


def workflow(y, title, *lines, skipped=False):
    card(450, y, 900, y + 66, "githubactions", title, *lines,
         stroke=PLAN if skipped else "#CBD5E1", size=40)
    if skipped:
        pill(742, y + 8, NOT_YET, PLAN, 148)


text(40, 62, "KORUS 개발 · 배포 · 협업 흐름", 34, weight=800)
text(40, 92, "세 저장소의 GitHub Actions 워크플로 기준", 16, SUB)
for x, value in ((200, "저장소"), (675, "GitHub Actions"), (1240, "배포 · 알림"), (1660, "AWS")):
    text(x, 126, value, 15, SUB, 700, "middle")

for y1, y2 in ((140, 316), (334, 556), (574, 864)):
    box(50, y1, 930, y2, "#E2E8F0", "#F8FAFC")
box(430, 880, 930, 970, "#E2E8F0", "#F8FAFC")

card(70, 184, 330, 268, "github", "korus-infra", "Terraform 인프라", size=42)
card(70, 346, 330, 460, "github", "korus-frontend", "React 웹 화면", size=42)
card(70, 660, 330, 760, "github", "korus-backend", "FastAPI 서버", size=42)

workflow(152, "Terraform CI", "fmt · validate · test · TFLint · Trivy")
workflow(238, "Shared Apply", "main push 시 공용 AWS 리소스 반영", skipped=True)
workflow(386, "CI", "Prettier · Oxlint · Vitest · 빌드")
workflow(476, "Vercel 배포 알림", "Vercel의 배포 결과 이벤트를 받아 실행")
workflow(588, "CI", "Ruff · pytest · Docker 빌드")
workflow(674, "배포", "main push 시 이미지 빌드와 서버 배포", skipped=True)
workflow(782, "API 명세 동기화", "develop push 시 OpenAPI 명세를 추출")
workflow(892, "작업 현황 동기화", "세 저장소 공통 · 변경 시와 매일 새벽 실행")

# 저장소 → 워크플로
arrow((330, 226), (390, 226), (390, 185), (450, 185))
arrow((390, 226), (390, 271), (450, 271))
arrow((330, 419), (450, 419))
arrow((330, 710), (450, 710))
arrow((390, 710), (390, 621), (450, 621))
arrow((390, 710), (390, 815), (450, 815))
for y in (226, 403, 710):
    arrow((70, y), (30, y), head=False)
arrow((30, 226), (30, 925), (450, 925))
label(240, 916, "이슈 · PR · 브랜치 변경")

# 프론트엔드 배포
box(1060, 344, 1410, 426, "#111827", width=2)
icon("vercel", 1076, 368, 34)
text(1128, 381, "Vercel", 17, weight=700)
text(1128, 402, "www.korusrag.me", 13.5, SUB)
pill(1322, 354, "운영 중", LIVE, 74)
arrow((330, 362), (1060, 362))
label(675, 354, "Vercel Git 연동으로 직접 배포")
arrow((1120, 426), (1120, 494), (900, 494))
label(1010, 485, "배포 결과 이벤트")
card(1060, 512, 1410, 604, "discord", "Discord", "프론트엔드 · 백엔드 배포 결과 알림", size=44)
arrow((900, 527), (1060, 527))

# 백엔드와 인프라 배포
box(1440, 140, 1880, 740, "#232F3E", "#FBFCFE", 2, r=8)
icon("aws-cloud", 1440, 140, 32)
text(1482, 162, "AWS Cloud", 16, "#232F3E", 700)
pill(1730, 150, "서버 환경 배포 전", PLAN, 138)
box(1460, 196, 1580, 726, "#CBD5E1")
icon("aws-iam", 1496, 390, 48)
text(1520, 464, "IAM", 16, weight=700, anchor="middle")
text(1520, 485, "GitHub OIDC", 13.5, SUB, anchor="middle")
text(1520, 505, "단기 자격 증명", 13.5, SUB, anchor="middle")
card(1650, 236, 1864, 306, "terraform", "공용 리소스", "VPC · DNS 등", size=42)
card(1650, 350, 1864, 420, "aws-ecr", "ECR", "이미지 push", size=42)
card(1650, 440, 1864, 510, "aws-s3", "S3", "배포 번들", size=42)
card(1650, 530, 1864, 600, "aws-ssm", "SSM", "Run Command", size=42)
card(1650, 656, 1864, 726, "aws-ec2", "EC2 서버", "앱 · 모니터링", size=42)
flow((900, 271), (1460, 271))
label(1180, 262, "terraform apply", PLAN)
flow((900, 692), (1000, 692), (1000, 580), (1060, 580))
flow((900, 722), (1460, 722))
label(1230, 713, "OIDC 로그인 후 배포", PLAN)
for y in (271, 385, 475, 565):
    flow((1580, y), (1650, y))
flow((1757, 600), (1757, 656))

# 협업 · 작업 추적
box(1060, 748, 1880, 970, "#0F172A", "#FAFAF9", 2)
icon("notion", 1078, 757, 20)
text(1108, 773, "Notion · 협업 · 작업 추적", 16, weight=700)
card(1080, 784, 1860, 846, "notion", "API 명세", "백엔드 OpenAPI에서 추출한 API 목록", size=36)
card(1080, 894, 1860, 956, "notion", "작업 현황", "세 저장소의 이슈 · PR 상태와 내용", size=36)
arrow((900, 815), (1080, 815))
arrow((900, 925), (1080, 925))

arrow((54, 1016), (102, 1016))
text(112, 1021, "실행 중인 흐름", 14, SUB)
flow((250, 1016), (298, 1016))
text(308, 1021, "워크플로는 있지만 AWS 설정 전이라 아직 실행되지 않는 흐름", 14, SUB)
save("dev-workflow", "KORUS 개발 · 배포 · 협업 흐름", 1056)
