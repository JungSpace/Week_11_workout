# 1. 베이스 이미지 선택 (파이썬 3.10 버전 사용)
FROM python:3.11

# 2. 작업 디렉토리 설정 (컨테이너 내부의 /app 폴더)
WORKDIR /app

# 3. 필요한 파일 복사
# (먼저 requirements.txt만 복사해서 라이브러리를 설치합니다 - 효율성)
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 4. 나머지 프로젝트 파일 전체 복사
# (app.py, data.json, templates/ 폴더 등이 모두 /app/ 안으로 복사됨)
COPY . .

# 5. 컨테이너가 실행할 기본 명령어 설정
# (py app.py를 실행했던 것과 동일)
CMD ["python", "app.py"]