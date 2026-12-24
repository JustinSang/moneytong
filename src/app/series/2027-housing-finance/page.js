import SeriesHub from '../../_components/SeriesHub';

export const metadata = {
  title: '2027년 주거·대출 가이드 — 주택·대출·청약·재산세 총정리',
  description:
    '2027년 1월 전세대출 보증 제한과 주택연금+안심신탁, 7월 주택 재산세, 9월 청약통장 전환까지. 주택·대출·청약·재산세 글과 계산기를 한 곳에서 확인하세요.',
  alternates: { canonical: '/series/2027-housing-finance' },
  openGraph: {
    title: '2027년 주거·대출 가이드 — 주택·대출·청약·재산세 총정리',
    description:
      '2027년 주택·대출·청약·재산세 일정과 계산기를 신청·만기·전환 순서로 정리한 머니통 시리즈 허브입니다.',
    url: 'https://moneytong.com/series/2027-housing-finance',
    type: 'website',
  },
};

export default function HousingFinanceSeriesPage() {
  return <SeriesHub seriesId="2027-housing-finance" />;
}
