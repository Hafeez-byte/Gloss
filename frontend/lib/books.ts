export type Book = {
  id: number;
  title: string;
  author: string | null;
  total_pages: number | null;
  total_paragraphs: number | null;
  status: string | null;
  cover_url: string | null;
  created_at: string;
  updated_at: string;
};

const apiBaseUrl = (process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000").replace(
  /\/$/,
  "",
);

export async function getBooks(): Promise<Book[]> {
  const response = await fetch(`${apiBaseUrl}/books`);
  if (!response.ok) {
    throw new Error("Unable to load your library.");
  }
  return response.json() as Promise<Book[]>;
}

export async function getBook(bookId: number): Promise<Book> {
  const response = await fetch(`${apiBaseUrl}/books/${bookId}`);
  if (!response.ok) {
    throw new Error("Unable to load the book.");
  }
  return response.json() as Promise<Book>;
}

export type ParagraphSummary = {
  id: number;
  paragraph_number: number;
  chapter: string | null;
  page_number: number | null;
  difficulty: string | null;
};

export async function getBookParagraphs(bookId: number): Promise<ParagraphSummary[]> {
  const response = await fetch(`${apiBaseUrl}/books/${bookId}/paragraphs`);
  if (!response.ok) {
    throw new Error("Unable to load book paragraphs.");
  }
  return response.json() as Promise<ParagraphSummary[]>;
}

export async function getBookParagraphByNumber(
  bookId: number,
  paragraphNumber: number,
): Promise<ParagraphDetail> {
  const response = await fetch(
    `${apiBaseUrl}/books/${bookId}/paragraphs/${paragraphNumber}`,
  );
  if (!response.ok) {
    throw new Error("Unable to load paragraph details.");
  }
  return response.json() as Promise<ParagraphDetail>;
}

export async function uploadBook(file: File): Promise<Book> {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${apiBaseUrl}/upload`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    const payload = (await response.json().catch(() => null)) as {
      detail?: string;
    } | null;
    throw new Error(payload?.detail ?? "Unable to import this book.");
  }

  return response.json() as Promise<Book>;
}

export function getCoverUrl(coverUrl: string | null): string | null {
  return coverUrl ? `${apiBaseUrl}${coverUrl}` : null;
}

export type CompilationStatus = {
  book_id: number;
  current_pass: number | null;
  current_paragraph: number | null;
  total_paragraphs: number | null;
  completed: boolean;
  failed: boolean;
  percentage: number;
};

export type ParagraphResponse = {
  id: number;
  book_id: number;
  chapter: string | null;
  paragraph_number: number;
  page_number: number | null;
  text: string;
  difficulty: string | null;
  difficulty_confidence: number | null;
};

export type WordMeaning = {
  word: string;
  dictionary_meaning: string;
  contextual_meaning: string;
  confidence: number;
};

export type BackgroundKnowledge = {
  title: string;
  what_it_is: string;
  why_it_matters: string;
  confidence: number;
};

export type Walkthrough = {
  content: string;
  role_in_book: string;
  confidence: number;
};

export type ParagraphDetail = {
  paragraph: ParagraphResponse;
  word_meanings: WordMeaning[];
  background_knowledge: BackgroundKnowledge[];
  walkthrough: Walkthrough | null;
  difficulty: string | null;
};

export async function compileBook(bookId: number): Promise<void> {
  const response = await fetch(`${apiBaseUrl}/compile/${bookId}`, {
    method: "POST",
  });
  if (!response.ok) {
    throw new Error("Unable to start compilation for this book.");
  }
}

export async function getCompilationStatus(bookId: number): Promise<CompilationStatus> {
  const response = await fetch(`${apiBaseUrl}/status/${bookId}`);
  if (!response.ok) {
    throw new Error("Unable to fetch compilation status.");
  }
  return response.json() as Promise<CompilationStatus>;
}

export async function deleteBook(bookId: number): Promise<void> {
  const response = await fetch(`${apiBaseUrl}/books/${bookId}`, {
    method: "DELETE",
  });
  if (!response.ok) {
    throw new Error("Unable to delete this book.");
  }
}

export async function getParagraph(paragraphId: number): Promise<ParagraphDetail> {
  const response = await fetch(`${apiBaseUrl}/paragraph/${paragraphId}`);
  if (!response.ok) {
    throw new Error("Unable to fetch paragraph annotations.");
  }
  return response.json() as Promise<ParagraphDetail>;
}
