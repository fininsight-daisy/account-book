# 프로젝트 실행 명령어 
- uv 기반 환경 세팅 
    1. 가상환경 생성: `uv venv --python 3.13.18`
    2. 가상환경 활성화: `source .venv/bin/activate
    3. 파이썬 버전 확인
    4. 필요 패키지 설치: `uv pip install fastapi uvicorn`
        - uv venv로 만든 가상환경에는 pip가 기본으로 들어있지 않음 
        - 설치된 uv 파이썬 버전은 `uv python list --only-installed`로 확인 가능
- uv 기반 서버 실행: `uv run uvicorn app:app --reload`
- 의존성 관리
    1. toml파일 생성: `uv init`
        - pyproject.toml파일 생성됨 
    2. `uv add fastapi uviron`명령어로 패키지 설치 