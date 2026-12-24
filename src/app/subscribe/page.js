import SubscribeContent from '../_components/SubscribeContent';

export const metadata = {
  title: '머니통 새 글 받아보는 방법 — RSS·이메일 알림·즐겨찾기',
  description:
    '머니통 새 글을 받아보는 세 가지 방법을 안내합니다. RSS 주소 한 줄로 자동 구독, 이메일 알림 신청 메일, 즐겨찾기와 인쇄용 체크리스트까지. 이메일 주소를 적는 구독 폼은 운영하지 않습니다.',
  alternates: { canonical: '/subscribe' },
  openGraph: {
    title: '머니통 새 글 받아보는 방법 — RSS·이메일 알림·즐겨찾기',
    description:
      'RSS 주소 한 줄로 새 글을 자동으로 받아보고, 이메일 알림은 신청 메일로 받아보세요.',
    url: 'https://moneytong.com/subscribe',
    type: 'website',
    siteName: '머니통',
    locale: 'ko_KR',
  },
};

export default function SubscribePage() {
  return <SubscribeContent />;
}
