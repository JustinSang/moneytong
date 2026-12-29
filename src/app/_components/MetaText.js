// 메타 문장의 가운뎃점 나열을 간격 있는 조각으로 바꾼다.
export default function MetaText({ text }) {
  if (!text) return null;
  const parts = String(text).split(' · ').filter(Boolean);
  if (parts.length === 1) return parts[0];
  return (
    <span className="meta-parts">
      {parts.map((part, i) => <span className="meta-part" key={i}>{i > 0 ? ' ' : ''}{part}</span>)}
    </span>
  );
}
