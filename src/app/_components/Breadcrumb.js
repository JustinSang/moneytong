import Link from 'next/link';

// 화면용 브레드크럼. items의 마지막 항목이 현재 페이지다.
// 같은 순서·이름으로 각 페이지의 BreadcrumbList JSON-LD를 만든다.
// 모바일에서 긴 글 제목이 넘치지 않도록 flex-wrap + 줄바꿈 안전 CSS를 쓴다(globals.css .breadcrumb).
export default function Breadcrumb({ items = [], className = '' }) {
  if (!items.length) return null;
  return (
    <nav className={`breadcrumb${className ? ` ${className}` : ''}`} aria-label="현재 위치">
      <ol className="breadcrumb-list">
        {items.map((item, index) => {
          const last = index === items.length - 1;
          return (
            <li key={`${item.name}-${index}`} className="breadcrumb-item">
              {!last && item.href ? (
                <Link href={item.href}>{item.name}</Link>
              ) : (
                <span aria-current={last ? 'page' : undefined}>{item.name}</span>
              )}
              {!last && <span className="breadcrumb-sep" aria-hidden="true">/</span>}
            </li>
          );
        })}
      </ol>
    </nav>
  );
}

// 화면 브레드크럼과 같은 내용으로 BreadcrumbList JSON-LD를 만든다.
// items: [{ name, href? }] — href가 있으면 절대 URL item으로 넣는다.
export function breadcrumbSchema(items = []) {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items.map((item, index) => ({
      '@type': 'ListItem',
      position: index + 1,
      name: item.name,
      ...(item.href ? { item: item.href.startsWith('http') ? item.href : `https://moneytong.com${item.href === '/' ? '' : item.href}` } : {}),
    })),
  };
}
