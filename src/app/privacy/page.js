export const metadata = {
  title: { absolute: '개인정보처리방침 | 머니통' },
  description:
    '머니통 개인정보처리방침. 개인정보 처리 목적, 처리·보유 기간, 제3자 제공과 처리 위탁, 쿠키·광고 및 거부 방법, 정보주체의 권리와 문의처를 안내합니다.',
};
const externalLinkProps = { target: '_blank', rel: 'noopener noreferrer' };
export default function PrivacyPage() {
  return (
    <div className="post">
      <h1>개인정보처리방침</h1>
      <p className="post-meta">시행일: 2026-12-24 · 최종 수정일: 2026-12-30</p>
      <p>
        유니블솔루션(이하 &apos;운영자&apos;)은 머니통(moneytong.com, 이하 &apos;사이트&apos;)을 운영하면서
        「개인정보 보호법」 등 관계 법령에 따라 이용자의 개인정보를 보호하고, 처리하는 정보와 그 목적을 알리기 위해
        이 개인정보처리방침을 공개합니다. 사이트는 회원가입과 로그인 없이 이용할 수 있습니다.
      </p>

      <h3>1. 개인정보의 처리 목적</h3>
      <p>
        운영자는 다음의 목적을 위해 개인정보를 처리합니다. 처리한 개인정보는 아래 목적 이외의 용도로 이용하지 않으며,
        목적이 바뀌는 경우에는 필요한 절차를 거쳐 다시 알립니다.
      </p>
      <ul>
        <li>
          <strong>사이트 운영 및 정보 제공</strong>: 금융·세금·연금·복지 정보와 계산 도구 등 사이트 콘텐츠를 제공하고
          정확성을 점검·개선합니다.
        </li>
        <li>
          <strong>문의 접수 및 응대</strong>: 이메일로 접수한 문의, 오류 신고, 정정 요청을 확인하고 답변합니다.
        </li>
        <li>
          <strong>서비스 안정성 확보 및 보안</strong>: 접속 기록을 바탕으로 장애·오류를 확인하고 비정상적인 접근이나
          악용을 방지합니다.
        </li>
        <li>
          <strong>광고 서비스</strong>: Google AdSense를 통해 광고를 제공할 수 있습니다. Google은 광고 제공과 측정에
          필요한 정보를 자체 정책에 따라 처리할 수 있습니다.
        </li>
      </ul>

      <h3>2. 처리하는 개인정보 항목 및 수집 방법</h3>
      <ul>
        <li>
          <strong>이메일 문의</strong>: 이용자가 문의 이메일을 보내는 경우 이메일 주소, 이용자가 기재한 이름과 문의
          내용, 첨부파일 등의 정보가 전달될 수 있습니다. 사이트에는 회원가입·로그인·댓글·문의 입력 폼이 없습니다.
        </li>
        <li>
          <strong>계산기 입력값</strong>: 각종 계산기에 입력한 금액·기간·수치 등은 이용자의 브라우저 안에서 계산에만
          사용됩니다. 사이트의 계산기 코드는 입력값을 자체 서버에 전송하거나 저장하지 않습니다.
        </li>
        <li>
          <strong>접속 과정에서 자동으로 생성되는 정보</strong>: 사이트에 접속하면 IP 주소, 접속 시각, 요청한 페이지
          주소와 브라우저 정보 등이 호스팅·전송 사업자인 Cloudflare를 통해 서비스 운영과 보안 목적으로 처리될 수
          있습니다.
        </li>
        <li>
          <strong>광고 과정에서 처리되는 정보</strong>: 사이트는 광고 게재 여부와 관계없이 Google AdSense 계정 소유
          확인을 위한 메타 태그와 ads.txt를 두고 있습니다. 광고를 게재하는 경우 Google AdSense 광고 스크립트가 로드되어
          Google이 쿠키와 광고 식별자, IP 주소, 방문 페이지 주소, 기기·브라우저 정보 등을 처리할 수 있습니다. 자세한
          내용과 거부 방법은 9항에서 안내합니다.
        </li>
      </ul>

      <h3>3. 개인정보의 처리 및 보유 기간</h3>
      <p>
        운영자는 수집 목적이 달성될 때까지 개인정보를 처리·보유하며, 목적이 달성되면 지체 없이 파기합니다. 관계 법령에
        따라 보존이 필요한 경우에는 해당 법령이 정한 기간 동안 보관합니다.
      </p>
      <ul>
        <li>
          <strong>이메일 문의</strong>: 문의 확인과 답변 등 처리 목적이 달성될 때까지 보관하고, 목적이 달성되면
          파기합니다. 분쟁 대응이나 법령상 의무 이행을 위해 필요한 경우에는 그에 필요한 기간 동안 보관할 수 있습니다.
        </li>
        <li>
          <strong>접속 기록</strong>: 서비스 운영·보안·장애 대응 목적이 달성될 때까지 및 관계 법령에 따른 보존기간
          동안 보관합니다. Cloudflare가 처리하는 정보의 보유 기간은 Cloudflare의 정책과 설정에 따릅니다.
        </li>
        <li>
          <strong>광고 쿠키와 광고 식별자</strong>: Google의 정책에 따릅니다. 이용자는 9항의 방법으로 광고 설정과
          쿠키 사용을 관리할 수 있습니다.
        </li>
      </ul>

      <h3>4. 개인정보의 제3자 제공</h3>
      <p>사이트가 광고 서비스를 이용하는 경우 다음과 같이 정보가 제3자에게 전송될 수 있습니다.</p>
      <ul>
        <li>
          사이트가 Google AdSense 광고를 게재하는 경우, Google AdSense 광고 스크립트를 통해 IP 주소, 방문 페이지
          주소, 쿠키와 광고 식별자, 기기·브라우저 정보 등이 Google에 전송될 수 있습니다. Google은 이 정보를 광고
          게재와 측정, 맞춤 광고에 이용할 수 있습니다.
        </li>
      </ul>
      <p>
        그 밖에 개인정보를 제3자에게 제공하는 경우에는 정보주체의 동의를 받거나 법령에 근거가 있는 경우 등 필요한
        절차를 따릅니다. Google의 정보 처리와 보유에 관한 내용은{' '}
        <a href="https://policies.google.com/privacy?hl=ko" {...externalLinkProps}>Google 개인정보처리방침</a>에서 확인할 수 있습니다.
      </p>

      <h3>5. 개인정보 처리의 위탁</h3>
      <p>
        운영자는 사이트의 호스팅과 전송·보안 업무를 Cloudflare, Inc.에 위탁하고 있습니다. 위탁 업무는 다음과 같습니다.
      </p>
      <ul>
        <li>
          <strong>수탁자</strong>: Cloudflare, Inc.
        </li>
        <li>
          <strong>위탁 업무</strong>: 사이트 호스팅(Cloudflare Pages)과 콘텐츠 전송, 서비스 운영 및 보안
        </li>
        <li>
          <strong>처리될 수 있는 정보</strong>: IP 주소, 접속 시각, 요청한 페이지 주소, 브라우저 정보 등
        </li>
      </ul>
      <p>
        운영자는 위탁 업무를 수행하는 과정에서 개인정보가 안전하게 처리되도록 필요한 사항을 정하고 관리합니다. 위탁 업무의
        내용이나 수탁자가 바뀌는 경우에는 이 방침을 통해 공개합니다. Google의 광고 관련 정보 처리는 4항과 9항에서 안내합니다.
      </p>
      <p>사이트는 이용자의 브라우저와 HTTPS를 통해 통신합니다.</p>

      <h3>6. 개인정보의 국외 이전</h3>
      <p>
        Cloudflare와 Google의 서비스 이용 과정에서 접속 및 광고 관련 정보가 국외에서 처리될 수 있습니다. 각 사업자의
        개인정보 처리에 관한 안내는{' '}
        <a href="https://www.cloudflare.com/privacypolicy/" {...externalLinkProps}>Cloudflare 개인정보 보호정책</a>,{' '}
        <a href="https://policies.google.com/privacy?hl=ko" {...externalLinkProps}>Google 개인정보처리방침</a>에서 확인할 수
        있습니다.
      </p>

      <h3>7. 개인정보의 파기 절차 및 방법</h3>
      <p>운영자는 파기 사유가 발생하면 지체 없이 해당 개인정보를 파기합니다.</p>
      <ul>
        <li>
          <strong>파기 절차</strong>: 보유 기간이 지나거나 처리 목적이 달성된 정보는 파기 대상으로 확인한 뒤 파기합니다.
          관계 법령에 따라 일정 기간 보관해야 하는 정보는 다른 정보와 분리해 그 기간 동안만 보관한 후 파기합니다.
        </li>
        <li><strong>파기 방법</strong>: 전자적 파일은 복구하기 어렵도록 삭제하고, 종이 문서는 분쇄하거나 소각합니다.</li>
        <li>위탁 사업자가 보유한 정보는 해당 사업자의 절차와 정책에 따라 파기됩니다.</li>
      </ul>

      <h3>8. 정보주체의 권리·의무 및 행사 방법</h3>
      <p>
        이용자는 언제든지 자신의 개인정보에 대해 열람, 정정·삭제, 처리 정지를 요구할 수 있고, 개인정보 처리에 동의한
        경우 그 동의를 철회할 수 있습니다.
      </p>
      <ul>
        <li>
          <strong>행사 방법</strong>: 아래 10항의 문의 이메일로 요청하면 운영자가 본인 여부를 확인한 뒤 지체 없이
          조치합니다. 법령에 처리 기간이 정해진 경우에는 그 기간 안에 처리합니다. 본인이나 정당한 대리인(위임장 등
          확인 자료 제출)을 통해 행사할 수 있습니다.
        </li>
        <li>
          <strong>쿠키와 광고 식별자</strong>: 9항의 방법으로 이용자가 직접 설정을 변경하거나 사용을 거부할 수 있습니다.
        </li>
        <li>권리를 행사했다는 이유로 서비스 이용에서 불이익을 받지 않습니다.</li>
        <li>
          이용자는 자신의 개인정보가 최신 상태로 유지되도록 관리해 주시고, 문의 이메일에 주민등록번호·계좌번호·비밀번호
          등 민감한 정보는 적지 않는 것이 좋습니다.
        </li>
      </ul>

      <h3>9. 쿠키 및 광고, 거부 방법</h3>
      <p>
        <strong>사이트 자체 쿠키</strong>: 운영자는 사이트 코드에서 쿠키를 직접 설정하지 않습니다. 화면 테마(라이트·다크)
        선택은 이용자의 브라우저 저장소(localStorage)에 <code>mt-theme</code> 값으로만 저장되며 서버로 전송되지 않습니다.
      </p>
      <p>
        <strong>Google을 포함한 제3자 광고 사업자의 쿠키</strong>: 사이트는 Google AdSense 계정 소유 확인을 위해 메타
        태그와 ads.txt(게시자 ID ca-pub-6015296958669413)를 두고 있으며, 광고를 게재하는 경우 Google AdSense 광고
        스크립트(pagead2.googlesyndication.com)가 로드됩니다. Google은 광고를 게재하면서 쿠키를 저장하거나 이미 저장된
        쿠키를 읽을 수 있고, 광고 식별자를 사용할 수 있습니다. Google 및 다른 제3자 광고 사업자는 이용자의 머니통 또는
        다른 웹사이트 방문 기록을 바탕으로 맞춤 광고를 게재하기 위해 쿠키를 사용할 수 있습니다. 광고 제공 과정에서 방문
        페이지 주소와 IP 주소 등이 Google에 전송될 수 있습니다. Google의 처리 내용은{' '}
        <a href="https://policies.google.com/technologies/partner-sites?hl=ko" {...externalLinkProps}>
          Google 파트너 사이트 정보 이용 안내
        </a>
        와{' '}
        <a href="https://policies.google.com/privacy?hl=ko" {...externalLinkProps}>Google 개인정보처리방침</a>에서 확인할 수
        있으며, 외부 광고 사업자에 관한 안내는{' '}
        <a href="https://support.google.com/admanager/answer/94149?hl=ko" {...externalLinkProps}>Google의 외부 광고 업체 안내</a>를
        참고하세요.
      </p>
      <p>이용자는 다음 방법으로 맞춤 광고와 쿠키 사용을 거부하거나 선택을 바꿀 수 있습니다.</p>
      <ul>
        <li>
          <strong>Google 광고 설정</strong>:{' '}
          <a href="https://myadcenter.google.com/" {...externalLinkProps}>Google 내 광고 센터</a>에서 개인 맞춤 광고를
          사용 중지하거나 광고 설정을 변경할 수 있습니다.
        </li>
        <li>
          <strong>Google이 아닌 광고 사업자</strong>:{' '}
          <a href="https://www.aboutads.info/choices/" {...externalLinkProps}>DAA 소비자 선택 페이지</a>에서 제3자 광고
          사업자의 맞춤 광고 선택을 변경할 수 있습니다.
        </li>
        <li>
          <strong>브라우저 설정</strong>: 사용 중인 브라우저의 설정에서 쿠키를 차단하거나 이미 저장된 쿠키를 삭제할 수
          있습니다. 쿠키를 차단하면 광고가 이용자의 관심사와 무관하게 표시될 수 있습니다.
        </li>
      </ul>
      <p>
        이용 가능한 선택지는 거주 지역과 광고 사업자에 따라 다를 수 있습니다. 쿠키를 삭제하거나 차단하는 것과 별도로
        광고 설정에서도 개인 맞춤 광고 사용 여부를 관리할 수 있습니다.
      </p>

      <h3>10. 개인정보 보호책임자 및 문의처</h3>
      <p>개인정보 처리에 관한 문의, 불만 및 권리 행사는 아래 연락처로 접수할 수 있습니다.</p>
      <ul>
        <li>
          <strong>운영자</strong>: 유니블솔루션
        </li>
        <li>
          <strong>개인정보 보호 담당부서</strong>: 유니블솔루션
        </li>
        <li>
          <strong>문의 이메일</strong>: <a href="mailto:support@moneytong.com">support@moneytong.com</a>
        </li>
      </ul>
      <p>
        개인정보 처리와 관련한 문의, 불만, 정정 요청은 위 이메일로 보내 주시면 운영자가 확인 후 답변합니다. 사이트의{' '}
        <a href="/contact">문의 페이지</a>에서도 같은 주소를 안내하고 있습니다.
      </p>

      <h3>11. 권익침해 구제 방법</h3>
      <p>개인정보 처리로 인해 권리나 이익을 침해받은 경우 아래 기관에 상담이나 구제를 신청할 수 있습니다.</p>
      <ul>
        <li>
          개인정보분쟁조정위원회: 1833-6972,{' '}
          <a href="https://www.kopico.go.kr" {...externalLinkProps}>kopico.go.kr</a>
        </li>
        <li>
          개인정보침해신고센터: 118,{' '}
          <a href="https://privacy.kisa.or.kr" {...externalLinkProps}>privacy.kisa.or.kr</a>
        </li>
        <li>
          대검찰청: 1301, <a href="https://www.spo.go.kr" {...externalLinkProps}>spo.go.kr</a>
        </li>
        <li>
          경찰청: 182, <a href="https://ecrm.police.go.kr" {...externalLinkProps}>ecrm.police.go.kr</a>
        </li>
      </ul>

      <h3>12. 개인정보처리방침의 변경</h3>
      <p>
        이 개인정보처리방침은 2026-12-24부터 시행합니다. 법령이나 서비스 내용이 바뀌어 방침을 추가·삭제·수정하는
        경우에는 변경 내용과 시행일을 사이트를 통해 공개하며, 중요한 변경은 시행 전에 안내합니다.
      </p>
    </div>
  );
}
