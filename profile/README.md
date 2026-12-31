<div align="center">

# KORUS

**KOLAS 시험기관을 위한 규정·성적서 AI 도우미**

[![Live Demo](https://img.shields.io/badge/Demo-www.korusrag.me-2563EB?style=for-the-badge&logo=vercel&logoColor=white)](https://www.korusrag.me)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI%20%C2%B7%20Python%203.13-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://github.com/korus-org/korus-backend)
[![React](https://img.shields.io/badge/Frontend-React%2019%20%C2%B7%20Vite%208-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://github.com/korus-org/korus-frontend)
[![Terraform](https://img.shields.io/badge/Infra-Terraform%20%C2%B7%20AWS-844FBA?style=for-the-badge&logo=terraform&logoColor=white)](https://github.com/korus-org/korus-infra)

</div>

---

## 프로젝트 소개

**KORUS**는 KOLAS 공인 시험기관의 실무자와 책임자가 **규정 검색(RAG)**, **시험 기록·측정값 OCR 추출 및 검증**, **불확도 계산·성적서 초안 작성**, **규정 개정안 검토·승인 워크플로**를 안전하고 일관되게 처리할 수 있도록 돕는 AI 기반 업무 플랫폼입니다.

- **시연 페이지**: [https://www.korusrag.me](https://www.korusrag.me) *(현재 프론트엔드 시연 화면 운영 중)*
- **아키텍처 원칙**: 프론트엔드·백엔드·인프라를 3개 저장소로 분리하고, GitHub OIDC와 AWS 관리형 리소스(ECR · S3 · SSM)를 통해 느슨하게 결합합니다.

---

## 저장소 구성

| 저장소 | 역할 | 주요 기술 스택 | 배포 / 도메인 |
| :--- | :--- | :--- | :--- |
| [**`korus-frontend`**](https://github.com/korus-org/korus-frontend) | 웹 애플리케이션 UI | React 19, TypeScript 7, Vite 8, Tailwind CSS v4, React Router v8, TanStack Query v5, Axios, Vitest, `oxlint` | Vercel CDN<br>`https://www.korusrag.me` |
| [**`korus-backend`**](https://github.com/korus-org/korus-backend) | REST API · RAG · OCR · 관측 번들 | Python 3.13, FastAPI, `uv`, SQLAlchemy, Alembic, PostgreSQL 16 + `pgvector`, CLOVA OCR, `structlog`, Ruff, pytest | AWS EC2 ASG + RDS<br>`https://api.korusrag.me` |
| [**`korus-infra`**](https://github.com/korus-org/korus-infra) | 클라우드 인프라 IaC · 보안 · 배포 자동화 | Terraform (`>= 1.10`), AWS (VPC · ALB · ASG · RDS · S3 · ECR · SSM · Route 53/ACM), GitHub OIDC, TFLint, Trivy IaC | 4단계 State (`bootstrap` / `shared` / `dev` / `demo`)<br>`https://monitor.korusrag.me` |

---

## 전체 시스템 아키텍처

```mermaid
flowchart LR
    user["사용자 브라우저"] -->|"HTTPS"| vercel["Vercel CDN<br/>www.korusrag.me"]
    user -->|"HTTPS (Route 53 + ACM)"| alb["AWS Public ALB"]

    subgraph aws["AWS VPC (2 AZ · 3계층 서브넷 격리)"]
        alb -->|"api.korusrag.me (:8000)"| app["Private App ASG<br/>FastAPI + Grafana Alloy"]
        alb -->|"monitor.korusrag.me (:3000)"| mon["Private Monitoring EC2<br/>Prometheus · Grafana · Loki"]
        mon -->|"/metrics 수집"| app
        app -->|"JSON 로그 전송"| mon
        app -->|"TLS 5432"| rds[("Isolated DB<br/>PostgreSQL 16 + pgvector")]
        app -->|"S3 Endpoint"| s3[("Private S3<br/>원본 문서 · 배포 번들")]
    end

    gha["GitHub Actions (3 Repos)"] -->|"OIDC · ECR · SSM"| aws
    gha -->|"배포 알림"| discord["Discord 팀 채널"]
    mon -->|"장애·복구 알림"| discord
```

- **네트워크 격리**: Public(ALB/NAT) · Private App(EC2 ASG/모니터링) · Isolated DB(RDS) 3계층으로 분리하고, 보안 그룹 체이닝과 SSM(SSH 22 제거)을 적용합니다.
- **관측 및 알림**: 앱 서버의 `Grafana Alloy`가 JSON 로그를 전용 모니터링 서버(`Prometheus` · `Grafana` · `Loki`)로 전송하며, 배포 결과와 서버 장애·복구 알림을 Discord로 자동 발송합니다.

---

## 주요 기능 도메인 (`korus-backend`)

| 영역 | 모듈 (`app/features/`) | 설명 |
| :--- | :--- | :--- |
| **규정 AI · 검색** | `regulations/`, `chat/`, `ai/rag/`, `ai/llm/` | 규정 절 분할, `pgvector` 기반 검색, 의뢰자 정보 마스킹 및 프롬프트 공격 방어 |
| **시험 · 성적서** | `reports/`, `files/`, `records/`, `documents/`, `ai/ocr/`, `ai/writer/` | CLOVA OCR 사진·손글씨 수치 추출, 사람 확인·확정 저장, 불확도 계산, 보고서·한글 문서 초안 작성 |
| **개정 · 승인** | `revisions/`, `approvals/`, `tasks/`, `scores/` | 규정 개정안 작성·검토·승인, 보고서 승인·반려, 기한·내 업무 조회 |
| **인증 · 관리** | `auth/`, `admin/` | 직위 기반 권한 제어, 관리자 콘솔, 감사 로그 및 운영 관리 |

---

## 협업 및 브랜치 전략

세 저장소 모두 일관된 PR·CI·자동 배포 흐름을 따릅니다.

```text
작업 브랜치 (feat/*, fix/*, docs/*, chore/*)
   └─▶ develop  (리뷰 1명 + CI 통과 후 Squash and merge)
          └─▶ main  (릴리스 PR · Create a merge commit → 자동 배포)

긴급 수정 (hotfix/*)
   └─▶ main  (CI 통과 후 Create a merge commit → 즉시 배포)
          └─▶ develop  (역반영 PR · Create a merge commit)
```

- 상세 컨벤션: [`korus-backend/CONTRIBUTING.md`](https://github.com/korus-org/korus-backend/blob/main/CONTRIBUTING.md) · [`korus-frontend/CONTRIBUTING.md`](https://github.com/korus-org/korus-frontend/blob/main/CONTRIBUTING.md) · [`korus-infra/CONTRIBUTING.md`](https://github.com/korus-org/korus-infra/blob/main/CONTRIBUTING.md)
- AI 코딩 에이전트 공통 규칙은 각 저장소 루트의 `AGENTS.md`에서 관리합니다.

---

## 로컬 빠른 시작

### Backend (`korus-backend`)
```bash
git clone https://github.com/korus-org/korus-backend.git && cd korus-backend
git switch develop
cp .env.example .env
uv sync
docker compose up -d
uv run alembic upgrade head
uv run fastapi dev
# Swagger UI: http://127.0.0.1:8000/docs
```

### Frontend (`korus-frontend`)
```bash
git clone https://github.com/korus-org/korus-frontend.git && cd korus-frontend
git switch develop
cp .env.example .env.local
npm install
npm run dev
# Dev Server: http://localhost:5173
```

### Infrastructure (`korus-infra`)
```bash
git clone https://github.com/korus-org/korus-infra.git && cd korus-infra
terraform fmt -check -recursive
terraform -chdir=shared validate
```
