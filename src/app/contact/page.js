export const metadata = {
  title: { absolute: '서비스 소개 및 문의하기 | 머니통 (MoneyTong)' },
  description:
    '머니통 운영 주체와 콘텐츠 범위, 문의·오류 신고 방법을 안내합니다. 이메일 support@moneytong.com으로 제보해 주시면 확인 후 정정합니다.',
  alternates: { canonical: '/contact' },
};

export default function ContactPage() {
  return (
    <div className="post">
      <h1>서비스 소개 및 문의하기</h1>
      <p className="post-meta">최종 수정일: 2026-12-24</p>

      <h3>머니통 소개</h3>
      <p>
        머니통은 금융, 세금, 연금, 복지 등 생활 속 제도와 돈에 관한 정보 및 관련 계산 도구를 제공하는 웹사이트입니다.
        페이지에 표시된 내용은 일반적인 참고 정보이며, 제도와 기준은 바뀔 수 있습니다. 실제 신청이나 판단 전에는
        해당 공공기관의 최신 안내를 확인해 주세요.
      </p>
      <p>
        사이트 이용에 관한 안내는 <a href="/terms">이용약관</a>을, 개인정보 관련 안내는{' '}
        <a href="/privacy">개인정보처리방침</a>을 참고해 주세요.
      </p>
      <p>
        운영 주체와 콘텐츠 범위는 <a href="/about">머니통 소개</a>, 작성·검증 기준은{' '}
        <a href="/editorial-policy">편집 원칙</a>, 오류 신고 절차와 정정 사례는{' '}
        <a href="/corrections">정정 안내</a>에서 확인할 수 있습니다.
      </p>

      <h3>문의 및 정정 요청</h3>
      <p>
        머니통은 유니블솔루션이 운영합니다. 서비스 이용, 기사 내용의 오류 신고와 정정 요청, 개인정보 관련 문의는 아래
        이메일로 보내 주세요.
      </p>
      <p>
        <a href="mailto:support@moneytong.com">support@moneytong.com</a>
      </p>
      <p>
        접수된 내용은 확인 후 답변드립니다. 이메일을 보내실 때 주민등록번호, 계좌번호, 비밀번호처럼 민감한 개인정보는
        포함하지 않는 편이 안전합니다.
      </p>
    </div>
  );
}
