from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.marketplace.models import Category
from apps.reviews.models import Aquarium

User = get_user_model()

class Command(BaseCommand):
    help = 'Create sample data for OtterLovers'

    def handle(self, *args, **options):
        # 관리자 계정 생성
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@otterlovers.com',
                password='admin123',
                favorite_otter_species='해달'
            )
            self.stdout.write(self.style.SUCCESS('관리자 계정이 생성되었습니다.'))

        # 마켓플레이스 카테고리 생성
        categories = [
            {'name': '인형/피규어', 'description': '수달 인형, 피규어, 장난감'},
            {'name': '의류/액세서리', 'description': '수달 티셔츠, 가방, 액세서리'},
            {'name': '문구/생활용품', 'description': '수달 노트, 컵, 생활용품'},
            {'name': '도서/미디어', 'description': '수달 관련 책, DVD, 음반'},
            {'name': '기타', 'description': '기타 수달 관련 상품'},
        ]

        for cat_data in categories:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            if created:
                self.stdout.write(f'카테고리 "{category.name}" 생성됨')

        # 수족관 샘플 데이터
        aquariums = [
            {
                'name': '코엑스 아쿠아리움',
                'location': '서울',
                'address': '서울특별시 강남구 영동대로 513',
                'has_otters': True,
                'otter_species': '아시아 작은발톱수달',
                'admission_fee': '성인 29,000원',
                'description': '도심 속 대형 수족관으로 다양한 수달을 만날 수 있습니다.'
            },
            {
                'name': '롯데월드 아쿠아리움',
                'location': '서울',
                'address': '서울특별시 송파구 올림픽로 300',
                'has_otters': True,
                'otter_species': '유라시아수달, 아시아 작은발톱수달',
                'admission_fee': '성인 27,000원',
                'description': '국내 최대 규모의 실내 수족관입니다.'
            },
            {
                'name': '부산 아쿠아리움',
                'location': '부산',
                'address': '부산광역시 해운대구 해운대해변로 266',
                'has_otters': True,
                'otter_species': '해달',
                'admission_fee': '성인 25,000원',
                'description': '해운대 해변가에 위치한 아름다운 수족관입니다.'
            }
        ]

        for aq_data in aquariums:
            aquarium, created = Aquarium.objects.get_or_create(
                name=aq_data['name'],
                defaults=aq_data
            )
            if created:
                self.stdout.write(f'수족관 "{aquarium.name}" 생성됨')

        self.stdout.write(self.style.SUCCESS('샘플 데이터 생성이 완료되었습니다!'))