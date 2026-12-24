import WidgetsContent from '../_components/WidgetsContent';

export const metadata = {
  title: '무료 계산기 위젯 — 블로그·카페에 붙이는 방법',
  description:
    '연봉 실수령액·퇴직금·대출·이자·취득세·재산세·자동차세·전기요금·전기차 충전·해외결제 수수료 계산기를 iframe 코드 한 줄로 내 블로그·카페에 붙이세요. 무료, 가입 없음, 입력값은 브라우저에서만 계산됩니다.',
  alternates: { canonical: '/widgets' },
  openGraph: {
    title: '무료 계산기 위젯 — 블로그·카페에 붙이는 방법',
    description:
      '머니통 계산기 11개를 iframe 코드 한 줄로 붙여 쓰는 방법. 무료, 가입 없음, 입력값은 브라우저에서만 계산.',
    url: 'https://moneytong.com/widgets',
    type: 'website',
    siteName: '머니통',
    locale: 'ko_KR',
  },
};

export default function WidgetsPage() {
  return <WidgetsContent />;
}
