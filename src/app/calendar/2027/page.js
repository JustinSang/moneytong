import Calendar2027 from '../../_components/Calendar2027';

export const metadata = {
  title: '2027년 세금·신고·금융 달력: 월별 마감일 한눈에',
  description:
    '2027년 1~12월 세금 신고·납부일과 제도 시행일을 월별로 정리한 달력. 1월 15일 연말정산 간소화 개통(예정), 1월 16일~2월 1일 자동차세 연납, 5월 22일 5세대 실손 전환 마감, 12월 31일 연금저축·IRP 마감까지 근거 글과 함께 확인하세요.',
  alternates: { canonical: '/calendar/2027' },
  openGraph: {
    title: '2027년 세금·신고·금융 달력: 월별 마감일 한눈에',
    description:
      '2027년 한 해 세금 신고·납부일과 제도 시행일을 월별로 모은 달력. 확정·예정·추진 상태를 구분해 표시했습니다.',
    url: 'https://moneytong.com/calendar/2027',
    type: 'website',
    siteName: '머니통',
    locale: 'ko_KR',
  },
};

export default function Calendar2027Page() {
  return <Calendar2027 />;
}
