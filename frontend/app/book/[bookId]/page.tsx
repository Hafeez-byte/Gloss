import { BookReader } from "@/components/reader/book-reader";

type BookPageProps = {
  params: Promise<{ bookId: string }>;
};

export default async function BookPage({ params }: BookPageProps) {
  const resolvedParams = await params;
  return <BookReader bookId={Number(resolvedParams.bookId)} />;
}
