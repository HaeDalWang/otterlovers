#!/bin/bash

echo "🦦 OtterLovers 프로젝트를 시작합니다..."

# .env 파일이 없으면 예제 파일을 복사
if [ ! -f .env ]; then
    echo "📝 .env 파일을 생성합니다..."
    cp .env.example .env
    echo "⚠️  .env 파일을 확인하고 필요한 설정을 수정해주세요."
fi

# Docker 컨테이너 빌드 및 실행
echo "🐳 Docker 컨테이너를 빌드하고 실행합니다..."
docker-compose up -d --build

# 잠시 대기 (데이터베이스 초기화 시간)
echo "⏳ 데이터베이스 초기화를 기다립니다..."
sleep 10

# 마이그레이션 실행
echo "🔄 데이터베이스 마이그레이션을 실행합니다..."
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate

# 샘플 데이터 생성
echo "📊 샘플 데이터를 생성합니다..."
docker-compose exec web python manage.py create_sample_data

# MinIO 버킷 생성
echo "🪣 MinIO 버킷을 생성합니다..."
docker-compose exec minio mc alias set myminio http://localhost:9000 minioadmin minioadmin
docker-compose exec minio mc mb myminio/otterlovers

echo "✅ OtterLovers 프로젝트가 성공적으로 시작되었습니다!"
echo ""
echo "🌐 웹 애플리케이션: http://localhost:8000"
echo "🔧 관리자 페이지: http://localhost:8000/admin"
echo "   - 사용자명: admin"
echo "   - 비밀번호: admin123"
echo "💾 MinIO 콘솔: http://localhost:9001"
echo "   - 사용자명: minioadmin"
echo "   - 비밀번호: minioadmin"
echo ""
echo "🛑 종료하려면: docker-compose down"