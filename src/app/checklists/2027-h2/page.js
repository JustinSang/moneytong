import ChecklistH2 from '../../_components/ChecklistH2';

export const metadata = {
  title: '2027년 하반기(8~12월) 세금·금융 체크리스트 — 인쇄용 1~2장',
  description:
    '2027년 8~12월 세금·금융 일정을 월별로 묶은 인쇄용 체크리스트. 성실신고 분납·법인세 중간예납, 9월 재산세 후반기, 10월 2기 부가세 예정고지·국감 워치리스트, 11월 연말정산 미리보기·ISA 만기, 12월 31일 연금저축·IRP 납입과 13월의 월급까지 준비물 체크박스와 함께 확인하세요.',
  alternates: { canonical: '/checklists/2027-h2' },
  openGraph: {
    title: '2027년 하반기(8~12월) 세금·금융 체크리스트 — 머니통',
    description:
      '8월 성실신고 분납부터 12월 13월의 월급까지, 2027년 하반기 세금 일정과 준비물을 인쇄용 1~2장으로 정리했습니다.',
    url: 'https://moneytong.com/checklists/2027-h2',
    type: 'website',
  },
};

export default function Checklists2027H2Page() {
  return <ChecklistH2 />;
}
