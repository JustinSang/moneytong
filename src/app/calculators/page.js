import CalculatorHub from '../_components/CalculatorHub';

export const metadata = {
  title: '세금·생활금융 계산기 모음 — 급여·퇴직금·대출·세금 10개',
  description:
    '연봉 실수령액, 퇴직금, 대출 상환액, 예금 이자, 취득세·재산세·자동차세, 전기요금, DCC까지 머니통 계산기 10개를 한 곳에서 확인하세요.',
  alternates: { canonical: '/calculators' },
  openGraph: {
    title: '세금·생활금융 계산기 모음 — 머니통 계산기 10개',
    description:
      '급여·퇴직금·대출·예금·세금·전기요금·DCC 계산기를 한 곳에서 골라 바로 계산하세요.',
    url: 'https://moneytong.com/calculators',
    type: 'website',
  },
};

export default function CalculatorsPage() {
  return <CalculatorHub />;
}
