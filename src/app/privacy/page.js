export const metadata = {
  title: '개인정보처리방침 초안 | 머니통',
  description: '운영자 제공 정보와 저장소 코드·공개 페이지에서 확인한 내용 및 게시 전 확인이 필요한 항목을 구분한 개인정보처리방침 초안.',
};

const externalLinkProps = { target: '_blank', rel: 'noopener noreferrer' };

export default function PrivacyPage() {
  return (
    <div className="post">
      <h1>개인정보처리방침</h1>
      <p className="post-meta">초안 · 최종 검토일: 2026-12-23</p>

      <div className="callout warn">
        <strong>게시 전 운영 사실 확인 필요</strong>
        <p>
          운영자명과 문의 주소를 제외한 수집 항목, 처리 목적, 보유기간, 서버·분석·광고 설정 등은 아직 확인되지 않았습니다.
          아래에 적은 확인 질문을 운영자가 답하고 실제 설정과 대조하기 전까지 이 문서는 완성된 개인정보처리방침이 아닙니다.
        </p>
      </div>

      <h3>1. 운영자 및 문의처</h3>
      <p>
        사이트 운영자명은 운영자 제공 정보에 따라 <strong>유니블솔루션</strong>으로 기재합니다. 공개 사이트의 푸터에도
        “Operated by Unible Solution”이라고 표시되어 있습니다. 이 표기가 사업자등록상 정확한 상호인지, 법인 여부와
        사업장 주소, 개인정보 보호책임자 성명·직책은 확인되지 않았습니다.
      </p>
      <p>
        공개 문의 이메일은 운영자 제공 정보에 따라 <a href="mailto:support@moneytong.com">support@moneytong.com</a>으로
        기재합니다. 공개 문의 페이지에도 같은 주소의 메일 링크가 있습니다. 메일함의 실제 수신 가능 여부, 관리 담당자,
        답변 및 문의 내용의 처리 방식은 확인되지 않았습니다.
      </p>

      <h3>2. 저장소 코드에서 확인한 사이트 기능</h3>
      <ul>
        <li>
          화면 테마 선택은 브라우저의 <code>localStorage</code>에서 <code>mt-theme</code> 값을 읽고, 라이트·다크 선택 시
          저장하거나 시스템 기본값 선택 시 제거합니다. 이 동작은 사이트 코드에서 확인되며, 해당 테마값을 쿠키로 저장하는
          코드는 확인되지 않았습니다.
        </li>
        <li>
          계산기 입력과 결과는 계산기 구성요소의 브라우저 메모리 상태에서 계산됩니다. 검토한 사이트 앱 코드에는 계산값을
          사이트 API로 제출하는 요청, 사용자 계정, 문의 폼이 확인되지 않았습니다. 이는 저장소에서 확인한 앱 기능에 관한
          설명이며, 호스팅·CDN의 접속 기록이나 외부 스크립트의 처리를 포함한 모든 처리가 없다는 뜻은 아닙니다.
        </li>
        <li>
          문의 링크는 <code>mailto:</code> 방식입니다. 이를 누르면 방문자의 기기에서 이메일 작성 기능을 열도록 되어 있으며,
          사이트 코드가 문의 내용을 자체 서버로 제출하는 동작은 확인되지 않았습니다. 실제 이메일 전송 후의 수집·보관·파기
          방식은 운영자의 확인이 필요합니다.
        </li>
      </ul>

      <h3>3. Google 광고 스크립트</h3>
      <p>
        저장소의 공통 레이아웃과 현재 공개 페이지 HTML에서 Google AdSense 스크립트 로더 및 게시자 식별자를 확인했습니다.
        공개 <a href="/ads.txt">ads.txt</a>에도 Google 광고 판매자 항목이 있습니다. 따라서 공개 페이지가 브라우저에서
        Google 광고 스크립트를 불러오도록 구성되어 있다는 점은 확인됩니다. 다만 광고 계정의 설정, 광고 단위와 실제 광고
        노출 여부, 개인 맞춤 광고 사용 여부, 허용된 다른 광고 공급업체 목록은 확인하지 않았습니다.
      </p>
      <p>
        Google은 Google 광고를 사용하는 파트너 사이트를 방문할 때 방문 페이지 URL과 IP 주소가 Google에 전송될 수 있고,
        Google이 쿠키를 설정하거나 이미 있는 쿠키를 읽을 수 있다고 안내합니다. Google 및 제3자 공급업체가 이전 방문 기록을
        바탕으로 광고를 게재할 수 있다는 내용과 개인 맞춤 광고 선택 방법은{' '}
        <a href="https://support.google.com/adsense/answer/1348695?hl=ko" {...externalLinkProps}>Google AdSense 필수 콘텐츠 안내</a>,{' '}
        <a href="https://policies.google.com/technologies/partner-sites?hl=ko" {...externalLinkProps}>Google 파트너 사이트 정보 이용 안내</a>를
        참고하세요. 이 사이트에서 개인 맞춤 광고가 실제 활성화되어 있는지와 적용되는 광고 파트너는 운영자가 확인해야 합니다.
      </p>
      <p>
        광고 선택은{' '}
        <a href="https://myadcenter.google.com/" {...externalLinkProps}>Google 내 광고 센터</a>에서 확인할 수 있고, Google이 아닌
        공급업체의 개인 맞춤 광고 선택지는{' '}
        <a href="https://www.aboutads.info/choices/" {...externalLinkProps}>DAA 소비자 선택 페이지</a>에서 확인할 수 있습니다.
        이용 가능한 선택지는 거주 지역과 광고 공급업체에 따라 달라질 수 있습니다.
      </p>

      <h3>4. Cloudflare 공개 페이지 스크립트와 전달 경로</h3>
      <p>
        확인 시점의 공개 페이지 응답에는 Cloudflare를 가리키는 서버 응답 헤더가 있었고, 공개 HTML에는
        <code>static.cloudflareinsights.com</code>의 beacon 스크립트가 포함되어 있었습니다. 따라서 페이지 전달 과정에서
        Cloudflare가 사용되고, 해당 스크립트를 브라우저가 불러오도록 공개 페이지가 구성된 사실은 확인됩니다. 이 관찰만으로
        원본 호스팅 업체, Cloudflare 계정에서 활성화된 기능, 실제 수집 항목·목적·보유기간·처리 지역을 확정할 수는 없습니다.
      </p>
      <p>
        관련 공개 안내: <a href="https://www.cloudflare.com/privacypolicy/" {...externalLinkProps}>Cloudflare 개인정보 보호정책</a>,{' '}
        <a href="https://developers.cloudflare.com/web-analytics/" {...externalLinkProps}>Cloudflare Web Analytics 문서</a>.
        운영자는 실제 사용 중인 Cloudflare 제품과 계정 설정을 확인해 이 사이트에 적용되는 처리 내용을 확정해야 합니다.
      </p>

      <h3>5. Google Analytics 코드 확인</h3>
      <p>
        저장소에는 배포 환경에 <code>NEXT_PUBLIC_GA_ID</code> 값이 있을 때만 Google Analytics 스크립트를 불러오는 조건부 코드가
        있습니다. 확인한 현재 공개 홈페이지·개인정보·문의 페이지 HTML에서는 Google Analytics 또는 Google Tag Manager 스크립트를
        찾지 못했습니다. 이 공개 페이지 점검은 해당 시점의 관찰이며, 배포 환경변수나 이후 변경 사항을 확인한 것은 아닙니다.
        운영자는 실제 운영 환경에서 이 변수가 설정되어 있는지 확인해야 합니다. 사용 중이면 측정 ID, 실제 수집 항목·목적,
        계정 설정, 보유기간과 이용자 선택 방법을 추가로 확인해야 합니다.
      </p>

      <h3>6. 브라우저 저장 및 쿠키</h3>
      <p>
        사이트 코드에서 확인된 자체 브라우저 저장 항목은 화면 테마값 <code>mt-theme</code>의 localStorage 사용입니다.
        저장소 코드에서 사이트 자체 쿠키를 설정하는 동작은 확인하지 못했습니다. 다만 Google 광고 스크립트와 Cloudflare 스크립트,
        실제 배포·보안 설정이 브라우저 저장소나 쿠키를 사용하는지는 외부 서비스와 운영 설정을 별도로 확인해야 하므로,
        여기에서 쿠키 사용이 전혀 없다고 단정하지 않습니다.
      </p>

      <h3>7. 게시 전에 운영자가 확인할 항목</h3>
      <ul>
        <li>유니블솔루션의 정확한 법적 상호·사업자 형태·주소와 개인정보 보호책임자 성명, 직책 및 연락처</li>
        <li>문의 이메일의 실제 수신·관리 담당자, 이메일을 통해 받는 정보의 종류와 이용 목적</li>
        <li>운영자가 직접 수집하는 개인정보 항목, 수집 경로·목적·법적 근거 및 이용자 권리 행사 절차</li>
        <li>문의 이메일 및 서비스 운영 기록의 보유기간, 삭제 시점·방법, 법령에 따른 보존 여부</li>
        <li>Cloudflare의 실제 제품·기능(전달/CDN, Insights beacon 등), 처리되는 정보, 보유기간, 수탁·제공 관계 및 국외 이전</li>
        <li>원본 호스팅 업체와 로그·오류 기록 등 운영 과정에서 생성되는 정보, 처리 목적·보유기간·저장 위치</li>
        <li>AdSense 계정의 광고 단위·개인 맞춤 설정·광고 파트너 목록, 광고 쿠키 선택 및 지역별 동의 관리 설정</li>
        <li>운영 환경의 <code>NEXT_PUBLIC_GA_ID</code> 설정 여부와 Analytics가 사용 중일 경우 실제 처리 내역</li>
        <li>Google·Cloudflare·메일·호스팅 등 공급업체별 역할, 위탁 또는 제3자 제공 여부와 국외 이전 세부 사항</li>
      </ul>
      <p>
        위 항목은 저장소 코드만으로 확인되지 않아 임의의 수집 내역이나 기간을 기재하지 않았습니다. 운영자가 실제 배포·계정·메일
        운영 사실을 확인한 뒤 답변을 반영해야 개인정보 처리 목적, 항목, 보유기간, 위탁·제공 및 국외 이전에 관한 고지를 완성할 수
        있습니다.
      </p>
    </div>
  );
}
