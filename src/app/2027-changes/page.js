import ChangesHub from './_components/ChangesHub';
import { PAGE_TITLE, PAGE_DESCRIPTION } from './_components/changesData';

export const metadata = {
  title: { absolute: `${PAGE_TITLE} | 머니통` },
  description: PAGE_DESCRIPTION,
  alternates: { canonical: '/2027-changes' },
  openGraph: {
    title: PAGE_TITLE,
    description: PAGE_DESCRIPTION,
    url: 'https://moneytong.com/2027-changes',
    type: 'website',
    siteName: '머니통',
    locale: 'ko_KR',
  },
};

export default function Changes2027Page() {
  return <ChangesHub />;
}
