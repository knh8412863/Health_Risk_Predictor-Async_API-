# 🏥 AI Health Risk Predictor

사용자의 건강 정보를 입력받아 **OpenAI LLM(GPT)** 기반으로 당뇨 및 고혈압 발병 위험도를 예측해주는 AI 헬스케어 백엔드 서비스

## 📌 프로젝트 개요
이 프로젝트는 사용자의 생체 지표(나이, 키, 몸무게, 흡연 여부 등)를 바탕으로 개인화된 건강 위험도를 분석합니다. **FastAPI**와 **비동기 SQLAlchemy**를 사용하여 고성능 API를 구축하였으며, **JWT** 기반의 보안 인증을 포함하고 있음

## 🛠 기술 스택
- **Framework**: FastAPI (Asynchronous)
- **Database**: SQLite (Async Engine with aiosqlite)
- **ORM**: SQLAlchemy 2.0 (MappedColumn Style)
- **AI Engine**: OpenAI Async API (gpt-5-mini)
- **Auth**: JWT (JSON Web Token), Bcrypt (Password Hashing)
- **Validation**: Pydantic v2 (Settings, Request/Response Schema)

## 📂 프로젝트 구조
```text
RISK_PREDICT
├── auth/               # JWT 토큰 생성 및 비밀번호 해싱/검증
├── database/           # 비동기 DB 세션 설정 및 ORM Base 정의
├── prediction/         # LLM 연동 로직 및 위험도 예측 도메인
│   ├── llm.py          # OpenAI API 호출 및 프롬프트 엔지니어링
│   ├── models.py       # 예측 결과 저장 테이블
│   └── router.py       # 예측 관련 API 엔드포인트
├── user/               # 사용자 인증 및 건강 프로필 도메인
│   ├── models.py       # User, HealthProfile 테이블 정의
│   ├── request.py      # Pydantic 입력 스키마
│   ├── response.py     # Pydantic 출력 스키마
│   └── router.py       # 회원가입, 로그인, 프로필 관리 API
├── .env                # API 키 등 환경 변수 관리
├── config.py           # Pydantic Settings 클래스
├── main.py             # FastAPI 앱 진입점
└── README.md
```

## 🚀 주요 기능

### 1. 사용자 인증 및 보안 (Authentication)
* **회원가입/로그인**: `bcrypt`를 이용해 비밀번호를 안전하게 해싱(Hashing)하여 저장합니다.
* **JWT 인증**: `HTTPBearer` 방식을 사용하여 인증된 사용자만 프로필 생성 및 위험도 예측 API에 접근할 수 있도록 보안을 강화했습니다.

### 2. 건강 프로필 관리 (Health Profile)
* 사용자의 **나이, 키, 몸무게, 흡연 여부, 주당 운동 횟수** 등 핵심 생체 지표를 입력받아 저장
* **1:1 매핑**: 사용자당 하나의 프로필만 가질 수 있도록 데이터베이스 제약 조건을 적용하여 데이터 정합성을 유지

### 3. AI 기반 발병 위험도 예측 (Inference)
* **OpenAI 비동기 연동**: `AsyncOpenAI` 클라이언트를 사용하여 LLM 호출 시 서버의 블로킹을 방지하고 응답 속도를 최적화
* **Structured Outputs**: OpenAI의 최신 기능을 활용하여 AI 응답을 `Pydantic` 모델로 즉시 파싱함으로써, 타입 안정성이 보장된 데이터를 클라이언트에 반환
* **결과 영속화**: 예측된 당뇨 및 고혈압 확률을 사용한 모델 버전과 함께 DB에 저장하여, 추후 건강 상태 변화를 추적할 수 있는 히스토리 기능을 제공

---

## ⚙️ 실행 방법

### 1. 환경 변수 설정
프로젝트 루트 디렉토리에 `.env` 파일을 생성하고 필요한 키를 입력합니다.
```env
OPENAI_API_KEY="your_openai_api_key_here"
JWT_SECRET="your_jwt_secret_key"
```

### 2. 의존성 설치
```bash
pip install fastapi[standard] sqlalchemy aiosqlite pydantic-settings pyjwt bcrypt openai
```

### 3. 서버 실행
FastAPI의 개발 서버 구동
```bash
fastapi dev
```
서버 실행 후 브라우저에서 `http://127.0.0.1:8000/docs`에 접속하면 Swagger UI를 통해 모든 API를 시각적으로 확인하고 직접 테스트해 볼 수 있음

---

## 💡 주요 학습 포인트

* **비동기 풀스택 파이프라인**: `FastAPI`, `Async SQLAlchemy`, `AsyncOpenAI`를 연동하여 데이터 요청부터 AI 추론까지 전 과정을 비동기(`async/await`)로 처리하는 고성능 아키텍처 구현
* **도메인 기반 설계**: 인증(`auth`), 사용자 관리(`user`), AI 예측(`prediction`) 로직을 독립된 모듈로 분리해, 코드의 가독성과 재사용성을 높임
* **보안 및 정합성**: `bcrypt`를 통한 비밀번호 암호화, `JWT`를 활용한 상태가 없는 인증 방식, 그리고 `Pydantic`을 이용한 엄격한 데이터 검증 적용
* **AI 데이터 구조화**: OpenAI의 최신 기능을 활용하여 비정형 텍스트 응답이 아닌, 규격화된 `JSON` 형태의 확률 데이터를 도출하고 이를 DB에 영속화하는 실무적인 AI 연동 기법을 익힘