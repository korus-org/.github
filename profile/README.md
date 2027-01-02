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
- **아키텍처 원칙**: 프론트엔드·백엔드·인프라·쿠버네티스 배포 선언을 4개 저장소로 분리하고, GitHub OIDC와 AWS 관리형 리소스(ECR · S3 · SSM)를 통해 느슨하게 결합합니다.

---

## 저장소 구성

| 저장소 | 역할 | 주요 기술 스택 | 배포 / 도메인 |
| :--- | :--- | :--- | :--- |
| [**`korus-frontend`**](https://github.com/korus-org/korus-frontend) | 웹 애플리케이션 UI | React 19, TypeScript 7, Vite 8, Tailwind CSS v4, React Router v8, TanStack Query v5, Axios, Vitest, `oxlint` | Vercel CDN<br>`https://www.korusrag.me` |
| [**`korus-backend`**](https://github.com/korus-org/korus-backend) | REST API · RAG · OCR · 관측 번들 | Python 3.13, FastAPI, `uv`, SQLAlchemy, Alembic, PostgreSQL 16 + `pgvector`, CLOVA OCR, `structlog`, Ruff, pytest | AWS EC2 ASG + RDS<br>`https://api.korusrag.me` |
| [**`korus-infra`**](https://github.com/korus-org/korus-infra) | 클라우드 인프라 IaC · 보안 · 배포 자동화 | Terraform (`>= 1.10`), AWS (VPC · ALB · ASG · RDS · S3 · ECR · SSM · Route 53/ACM), GitHub OIDC, TFLint, Trivy IaC | 4단계 State (`bootstrap` / `shared` / `dev` / `demo`)<br>`https://monitor.korusrag.me` |
| [**`korus-gitops`**](https://github.com/korus-org/korus-gitops) *(준비 중)* | 백엔드의 쿠버네티스 배포 선언 | Helm, ArgoCD *(연동 예정)*, k3s *(적용 예정)* | 아직 배포에 사용하지 않음 |

---

## 기술 스택

| 분야 | 기술 |
| :--- | :--- |
| **프론트엔드** | ![React 19](https://img.shields.io/badge/React%2019-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![TypeScript 7](https://img.shields.io/badge/TypeScript%207-3178C6?style=flat-square&logo=typescript&logoColor=white) ![Vite 8](https://img.shields.io/badge/Vite%208-646CFF?style=flat-square&logo=vite&logoColor=white) ![Tailwind CSS 4](https://img.shields.io/badge/Tailwind%20CSS%204-0EA5E9?style=flat-square&logo=tailwindcss&logoColor=white) ![React Router 8](https://img.shields.io/badge/React%20Router%208-CA4245?style=flat-square&logo=reactrouter&logoColor=white) ![TanStack Query 5](https://img.shields.io/badge/TanStack%20Query%205-FF4154?style=flat-square&logo=reactquery&logoColor=white) ![Axios](https://img.shields.io/badge/Axios-5A29E4?style=flat-square&logo=axios&logoColor=white) ![Node.js 24](https://img.shields.io/badge/Node.js%2024-5FA04E?style=flat-square&logo=nodedotjs&logoColor=white) ![npm](https://img.shields.io/badge/npm-CB3837?style=flat-square&logo=npm&logoColor=white) |
| **프론트엔드 품질** | ![Vitest](https://img.shields.io/badge/Vitest-6E9F18?style=flat-square&logo=vitest&logoColor=white) ![Testing Library](https://img.shields.io/badge/Testing%20Library-E33332?style=flat-square&logo=testinglibrary&logoColor=white) ![Oxlint](https://img.shields.io/badge/Oxlint-0F766E?style=flat-square&logo=oxc&logoColor=white) ![Prettier](https://img.shields.io/badge/Prettier-1A2B34?style=flat-square&logo=prettier&logoColor=white) |
| **백엔드** | ![Python 3.13](https://img.shields.io/badge/Python%203.13-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Uvicorn](https://img.shields.io/badge/Uvicorn-499848?style=flat-square&logo=gunicorn&logoColor=white) ![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white) ![SQLAlchemy 2](https://img.shields.io/badge/SQLAlchemy%202-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white) ![Alembic](https://img.shields.io/badge/Alembic-6B7280?style=flat-square) ![Psycopg 3](https://img.shields.io/badge/Psycopg%203-336791?style=flat-square&logo=postgresql&logoColor=white) ![HTTPX](https://img.shields.io/badge/HTTPX-2563EB?style=flat-square) ![Boto3](https://img.shields.io/badge/Boto3-E7820A?style=flat-square) ![structlog](https://img.shields.io/badge/structlog-B45309?style=flat-square) ![NAVER CLOVA OCR](https://img.shields.io/badge/NAVER%20CLOVA%20OCR-03C75A?style=flat-square&logo=naver&logoColor=white) |
| **백엔드 품질** | ![uv](https://img.shields.io/badge/uv-DE5FE9?style=flat-square&logo=uv&logoColor=white) ![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white) ![Ruff](https://img.shields.io/badge/Ruff-30173D?style=flat-square&logo=ruff&logoColor=white) |
| **AI API** *(연동 예정)* | ![Claude API](https://img.shields.io/badge/Claude%20API-D97757?style=flat-square&logo=claude&logoColor=white) ![OpenAI API (ChatGPT)](https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/badge-openai.svg) |
| **로컬 LLM** *(추가 예정)* | ![Qwen 계열](https://img.shields.io/badge/Qwen%20계열-615CED?style=flat-square&logo=qwen&logoColor=white) ![Ollama (후보)](https://img.shields.io/badge/Ollama%20%28%ED%9B%84%EB%B3%B4%29-000000?style=flat-square&logo=ollama&logoColor=white) ![ALB mTLS](https://img.shields.io/badge/ALB%20mTLS-8C4FFF?style=flat-square) |
| **데이터베이스** | ![PostgreSQL 16](https://img.shields.io/badge/PostgreSQL%2016-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![pgvector](https://img.shields.io/badge/pgvector-336791?style=flat-square&logo=postgresql&logoColor=white) |
| **인프라** | ![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Docker Compose](https://img.shields.io/badge/Docker%20Compose-2496ED?style=flat-square&logo=docker&logoColor=white) ![Vercel](https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white) |
| **모니터링** | ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white) ![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white) ![Loki](https://img.shields.io/badge/Loki-F2A900?style=flat-square&logo=grafana&logoColor=white) ![Alloy](https://img.shields.io/badge/Alloy-FD6F00?style=flat-square&logo=grafana&logoColor=white) ![postgres_exporter](https://img.shields.io/badge/postgres__exporter-E6522C?style=flat-square&logo=prometheus&logoColor=white) |
| **CI/CD · 보안** | ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) ![GitHub OIDC](https://img.shields.io/badge/GitHub%20OIDC-181717?style=flat-square&logo=github&logoColor=white) ![TFLint](https://img.shields.io/badge/TFLint-5C4EE5?style=flat-square&logo=terraform&logoColor=white) ![Trivy](https://img.shields.io/badge/Trivy-1904DA?style=flat-square&logo=trivy&logoColor=white) ![ShellCheck](https://img.shields.io/badge/ShellCheck-4EAA25?style=flat-square&logo=shell&logoColor=white) |
| **현장 장치** *(추가 예정)* | ![라즈베리 파이 온습도 측정](https://img.shields.io/badge/Raspberry%20Pi%20%EC%98%A8%EC%8A%B5%EB%8F%84%20%EC%B8%A1%EC%A0%95-A22846?style=flat-square&logo=raspberrypi&logoColor=white) |
| **협업 · 작업 추적** | ![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white) ![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white) ![Discord](https://img.shields.io/badge/Discord-5865F2?style=flat-square&logo=discord&logoColor=white) |

**AWS 서비스** (Terraform 코드 기준)

<table>
  <tr>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-vpc.svg" width="44" height="44" alt=""><br>VPC</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-ec2.svg" width="44" height="44" alt=""><br>EC2</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-auto-scaling.svg" width="44" height="44" alt=""><br>Auto Scaling</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-elb.svg" width="44" height="44" alt=""><br>ALB</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-rds.svg" width="44" height="44" alt=""><br>RDS</td>
  </tr>
  <tr>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-s3.svg" width="44" height="44" alt=""><br>S3</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-ecr.svg" width="44" height="44" alt=""><br>ECR</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-route53.svg" width="44" height="44" alt=""><br>Route 53</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-acm.svg" width="44" height="44" alt=""><br>ACM</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-iam.svg" width="44" height="44" alt=""><br>IAM</td>
  </tr>
  <tr>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-ssm.svg" width="44" height="44" alt=""><br>Systems Manager</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-secrets-manager.svg" width="44" height="44" alt=""><br>Secrets Manager</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-cloudwatch.svg" width="44" height="44" alt=""><br>CloudWatch</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-sns.svg" width="44" height="44" alt=""><br>SNS</td>
    <td align="center" width="150"><img src="https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/icons/aws-budgets.svg" width="44" height="44" alt=""><br>Budgets</td>
  </tr>
</table>

---

## 전체 시스템 아키텍처

### 서비스 아키텍처

[![KORUS 서비스 아키텍처: VPC 안의 퍼블릭, 프라이빗, 격리 DB 서브넷과 외부 서비스 연결](https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/architecture.png)](https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/architecture.png)

이미지를 누르면 크게 볼 수 있습니다.

- **현재 상태**: 프론트엔드 시연 화면은 운영 중입니다. AWS 서버 환경은 Terraform 코드까지 작성했고 아직 배포하지 않았습니다.
- **예정 기능(점선)**: 프론트엔드와 백엔드 API 연동, RAG에 쓸 Claude API와 OpenAI(ChatGPT) API 연동, 라즈베리 파이를 이용한 현장 온습도 측정, 로컬 LLM PC
- **로컬 LLM PC(예정)**: 클라우드 밖 PC에서 Qwen 계열 모델(모델 미정)을 실행해 일부 API에만 쓰는 선택 기능입니다. 서빙 도구 후보는 Ollama입니다. PC의 워커가 ALB에 mTLS로 먼저 접속해 작업을 받아 가므로 PC에 인바운드 포트를 열지 않습니다.
- **네트워크 격리**: Public(ALB/NAT) · Private App(EC2 ASG/모니터링) · Isolated DB(RDS) 3계층으로 분리하고, 보안 그룹 체이닝과 SSM(SSH 22 제거)을 적용합니다.
- **관측 및 알림**: 앱 서버의 `Grafana Alloy`가 JSON 로그를 전용 모니터링 서버(`Prometheus` · `Grafana` · `Loki`)로 전송하며, 서버 장애·복구 알림을 Discord로 자동 발송합니다.

### 개발 · 배포 · 협업 흐름

[![KORUS 개발 · 배포 · 협업 흐름: 세 저장소에서 GitHub Actions를 거쳐 Vercel, AWS, Discord, Notion으로 이어지는 연결](https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/dev-workflow.png)](https://raw.githubusercontent.com/korus-org/.github/main/profile/assets/dev-workflow.png)

- **프론트엔드 배포**: Vercel Git 연동으로 배포하고 결과를 Discord로 알립니다.
- **백엔드 · 인프라 배포**: GitHub OIDC로 AWS에 로그인해 배포하는 워크플로가 있습니다. AWS 설정 전이라 지금은 건너뜁니다(점선).
- **협업 · 작업 추적**: 프론트엔드·백엔드·인프라 저장소의 이슈와 PR은 Notion 작업 현황에, 백엔드 API 명세는 `develop`에 반영될 때 Notion API 명세에 자동으로 동기화합니다.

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

프론트엔드·백엔드·인프라 저장소는 일관된 PR·CI·자동 배포 흐름을 따릅니다.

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
