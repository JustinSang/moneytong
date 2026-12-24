import SeriesHub from '../../_components/SeriesHub';

export const metadata = {
  title: '2027년 돈 관리 가이드 — 세금·급여·건강보험·연금 총정리',
  description:
    '2027년 1월 연말정산·자동차세 연납부터 4월 건강보험 정산, 5월 종합소득세·카드포인트 전환까지. 세금·급여·건강보험·연금·생활금융 글을 달력 순서로 한 곳에서 확인하세요.',
  alternates: { canonical: '/series/2027-money-guide' },
  openGraph: {
    title: '2027년 돈 관리 가이드 — 세금·급여·건강보험·연금 총정리',
    description:
      '2027년 세금·급여·건강보험·연금 일정과 계산기를 달력 순서로 정리한 머니통 시리즈 허브입니다.',
    url: 'https://moneytong.com/series/2027-money-guide',
    type: 'website',
  },
};

export default function MoneyGuideSeriesPage() {
  return <SeriesHub seriesId="2027-money-guide" />;
}
