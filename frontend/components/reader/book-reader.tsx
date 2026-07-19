"use client";

import Link from "next/link";
import { type ReactNode, useEffect, useState } from "react";

import {
  getBook,
  getBookParagraphs,
  getBookParagraphByNumber,
  compileBook,
  getCompilationStatus,
  type Book,
  type CompilationStatus,
  type ParagraphDetail,
  type ParagraphSummary,
} from "@/lib/books";

const difficultyStyles: Record<string, string> = {
  Easy: "bg-stone-100 text-stone-900",
  Moderate: "bg-blue-100 text-blue-900",
  Hard: "bg-amber-100 text-amber-900",
};

function escapeRegexValue(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function highlightParagraphText(
  text: string,
  wordMeanings: { word: string; dictionary_meaning: string; contextual_meaning: string }[],
) {
  if (!wordMeanings.length) {
    return [text];
  }

  const uniqueWords = Array.from(
    new Set(wordMeanings.map((item) => item.word.trim()).filter(Boolean)),
  ).sort((a, b) => b.length - a.length);

  if (!uniqueWords.length) {
    return [text];
  }

  const pattern = uniqueWords.map(escapeRegexValue).join("|");
  const regex = new RegExp(`(${pattern})`, "gi");
  const nodes: Array<string | ReactNode> = [];
  let lastIndex = 0;
  let match: RegExpExecArray | null;

  while ((match = regex.exec(text)) !== null) {
    const matchText = match[0];
    if (match.index > lastIndex) {
      nodes.push(text.slice(lastIndex, match.index));
    }

    const term = wordMeanings.find(
      (item) => item.word.toLowerCase() === matchText.toLowerCase(),
    );

    nodes.push(
      <span
        key={`${match.index}-${matchText}`}
        className="rounded-sm bg-[#f5f7fb] px-0.5 text-stone-900 underline decoration-stone-300 underline-offset-2"
        title={`${term?.dictionary_meaning ?? ""}\n${term?.contextual_meaning ?? ""}`}
      >
        {matchText}
      </span>,
    );

    lastIndex = match.index + matchText.length;
  }

  if (lastIndex < text.length) {
    nodes.push(text.slice(lastIndex));
  }

  return nodes.length ? nodes : [text];
}

function getDifficultyLabel(difficulty: string | null) {
  return difficulty ?? "Unknown";
}

function getDifficultyClass(difficulty: string | null) {
  return difficulty ? difficultyStyles[difficulty] ?? "bg-stone-100 text-stone-900" : "bg-stone-100 text-stone-900";
}

export function BookReader({ bookId }: { bookId: number }) {
  const [book, setBook] = useState<Book | null>(null);
  const [paragraphs, setParagraphs] = useState<ParagraphSummary[]>([]);
  const [selectedParagraphNumber, setSelectedParagraphNumber] = useState<number>(1);
  const [paragraphDetail, setParagraphDetail] = useState<ParagraphDetail | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isParagraphLoading, setIsParagraphLoading] = useState(false);
  const [isCompiling, setIsCompiling] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [compileError, setCompileError] = useState<string | null>(null);
  const [compilationStatus, setCompilationStatus] = useState<CompilationStatus | null>(null);

  const paragraphCount = paragraphs.length;
  const selectedParagraph = paragraphs.find(
    (paragraph) => paragraph.paragraph_number === selectedParagraphNumber,
  );

  useEffect(() => {
    let isMounted = true;

    async function loadBook() {
      setIsLoading(true);
      setErrorMessage(null);
      try {
        const [bookData, paragraphSummaries] = await Promise.all([
          getBook(bookId),
          getBookParagraphs(bookId),
        ]);

        if (!isMounted) {
          return;
        }

        setBook(bookData);
        setParagraphs(paragraphSummaries);
        setSelectedParagraphNumber(
          paragraphSummaries.length > 0 ? paragraphSummaries[0].paragraph_number : 1,
        );
      } catch (error) {
        setErrorMessage(error instanceof Error ? error.message : "Unable to load the book.");
      } finally {
        if (isMounted) {
          setIsLoading(false);
        }
      }
    }

    loadBook();
    return () => {
      isMounted = false;
    };
  }, [bookId]);

  useEffect(() => {
    if (!selectedParagraph) {
      return;
    }

    let isMounted = true;

    async function loadParagraph() {
      setIsParagraphLoading(true);
      try {
        const detail = await getBookParagraphByNumber(bookId, selectedParagraphNumber);
        if (isMounted) {
          setParagraphDetail(detail);
        }
      } catch (error) {
        if (isMounted) {
          setErrorMessage(
            error instanceof Error ? error.message : "Unable to load paragraph details.",
          );
        }
      } finally {
        if (isMounted) {
          setIsParagraphLoading(false);
        }
      }
    }

    loadParagraph();

    return () => {
      isMounted = false;
    };
  }, [bookId, selectedParagraph, selectedParagraphNumber]);

  useEffect(() => {
    if (book?.status !== "compiling") {
      return;
    }

    let isCancelled = false;

    async function pollStatus() {
      try {
        const status = await getCompilationStatus(bookId);
        if (isCancelled) {
          return;
        }
        setCompilationStatus(status);
        if (status.completed) {
          const updatedBook = await getBook(bookId);
          const updatedParagraphs = await getBookParagraphs(bookId);
          setBook(updatedBook);
          setParagraphs(updatedParagraphs);
          setSelectedParagraphNumber(
            updatedParagraphs.length > 0 ? updatedParagraphs[0].paragraph_number : 1,
          );
          return;
        }
      } catch (error) {
        console.error(error);
      }

      setTimeout(pollStatus, 3000);
    }

    pollStatus();

    return () => {
      isCancelled = true;
    };
  }, [book?.status, bookId]);

  async function handleCompile() {
    setCompileError(null);
    setIsCompiling(true);
    try {
      await compileBook(bookId);
      setBook((current) => (current ? { ...current, status: "compiling" } : current));
      setCompilationStatus({
        book_id: bookId,
        current_pass: null,
        current_paragraph: null,
        total_paragraphs: book?.total_paragraphs ?? null,
        completed: false,
        failed: false,
        percentage: 0,
      });
    } catch (error) {
      setCompileError(error instanceof Error ? error.message : "Unable to start compilation.");
    } finally {
      setIsCompiling(false);
    }
  }

  function handlePrevious() {
    if (selectedParagraphNumber > 1) {
      setSelectedParagraphNumber((current) => current - 1);
    }
  }

  function handleNext() {
    if (selectedParagraphNumber < paragraphCount) {
      setSelectedParagraphNumber((current) => current + 1);
    }
  }

  const paragraphText = paragraphDetail?.paragraph.text ?? "";
  const highlightedNodes = paragraphDetail
    ? highlightParagraphText(paragraphText, paragraphDetail.word_meanings)
    : [paragraphText];

  return (
    <main className="min-h-screen bg-[#FAF9F6] px-6 py-8 sm:px-10 lg:px-16">
      <div className="mx-auto max-w-5xl">
        <header className="mb-10 flex flex-col gap-6 border-b border-stone-200 pb-7 sm:flex-row sm:items-end sm:justify-between">
          <div>
            <p className="text-2xl text-stone-900">Gloss</p>
            <p className="mt-2 text-sm text-stone-600">
              {book?.title ?? "Loading book…"}
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-3">
            <Link
              href="/"
              className="rounded-sm border border-stone-300 bg-white px-3.5 py-2 text-sm text-stone-700 transition-colors hover:bg-stone-50"
            >
              Back to Library
            </Link>
            {(book?.status === "pending" || book?.status === "failed") && (
              <button
                type="button"
                onClick={handleCompile}
                disabled={isCompiling}
                className="rounded-sm bg-[#183b63] px-3.5 py-2 text-sm font-medium text-white transition-colors hover:bg-[#102d4d] disabled:cursor-not-allowed disabled:bg-stone-300"
              >
                {book?.status === "failed" ? "Resume Compilation" : "Compile Book"}
              </button>
            )}
          </div>
        </header>

        {errorMessage ? (
          <div className="rounded-sm border border-red-200 bg-red-50 p-4 text-sm text-red-800">
            {errorMessage}
          </div>
        ) : null}

        {isLoading ? (
          <div className="rounded-sm border border-stone-200 bg-white p-10 text-center text-stone-600">
            Loading book information…
          </div>
        ) : null}

        {!isLoading && book ? (
          <div className="space-y-8">
            {paragraphCount === 0 ? (
              <section className="rounded-sm border border-stone-200 bg-white p-8 shadow-sm">
                <p className="text-sm leading-7 text-stone-700">
                  This book has no extracted paragraphs yet. Start compilation to extract the text and generate annotations.
                </p>
              </section>
            ) : (
              <>
                <section className="rounded-sm border border-stone-200 bg-white p-8 shadow-sm">
                  <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
                    <div>
                      <p className="text-sm uppercase tracking-[0.2em] text-stone-500">Reader</p>
                      <h1 className="mt-2 text-3xl font-semibold text-stone-900">{book.title}</h1>
                      <p className="mt-2 text-sm text-stone-600">{book.author ?? "Author unavailable"}</p>
                    </div>
                    <div className="flex flex-wrap items-center gap-3">
                      <span className="rounded-full border border-stone-200 bg-stone-50 px-3 py-1 text-sm text-stone-700">
                        {selectedParagraphNumber} of {paragraphCount} paragraphs
                      </span>
                      <span
                        className={`rounded-full px-3 py-1 text-sm font-medium ${getDifficultyClass(
                          paragraphDetail?.paragraph.difficulty ?? null,
                        )}`}
                      >
                        {getDifficultyLabel(paragraphDetail?.paragraph.difficulty ?? null)}
                      </span>
                    </div>
                  </div>

                  {book.status === "compiling" && compilationStatus ? (
                    <div className="mt-6 rounded-sm border border-stone-200 bg-stone-50 p-4 text-sm text-stone-700">
                      <p className="font-medium text-stone-900">Compilation in progress</p>
                      <p className="mt-1">{compilationStatus.percentage}% complete</p>
                      {compilationStatus.current_pass ? (
                        <p className="mt-1 text-sm text-stone-600">Pass {compilationStatus.current_pass} of 4</p>
                      ) : null}
                    </div>
                  ) : null}

                  {compileError ? (
                    <div className="mt-6 rounded-sm border border-red-200 bg-red-50 p-4 text-sm text-red-800">
                      {compileError}
                    </div>
                  ) : null}
                </section>

                <section className="rounded-sm border border-stone-200 bg-white p-8 shadow-sm">
                  <div className="mb-6 flex flex-wrap items-center justify-between gap-4">
                    <div>
                      <p className="text-sm font-medium text-stone-500">Paragraph</p>
                      <p className="mt-1 text-lg text-stone-900">
                        {selectedParagraph?.chapter ?? "Untitled chapter"}
                      </p>
                    </div>
                    <div className="flex flex-wrap gap-3">
                      <button
                        type="button"
                        onClick={handlePrevious}
                        disabled={selectedParagraphNumber <= 1}
                        className="rounded-sm border border-stone-300 bg-white px-3.5 py-2 text-sm text-stone-700 transition-colors hover:bg-stone-50 disabled:cursor-not-allowed disabled:opacity-50"
                      >
                        Previous
                      </button>
                      <button
                        type="button"
                        onClick={handleNext}
                        disabled={selectedParagraphNumber >= paragraphCount}
                        className="rounded-sm border border-stone-300 bg-white px-3.5 py-2 text-sm text-stone-700 transition-colors hover:bg-stone-50 disabled:cursor-not-allowed disabled:opacity-50"
                      >
                        Next
                      </button>
                    </div>
                  </div>

                  <article className="prose prose-stone max-w-none text-lg leading-8 text-stone-900">
                    {isParagraphLoading ? (
                      <p className="text-stone-600">Loading paragraph…</p>
                    ) : (
                      <p>{highlightedNodes}</p>
                    )}
                  </article>
                </section>

                <section className="space-y-4">
                  <details className="rounded-sm border border-stone-200 bg-white p-6 shadow-sm">
                    <summary className="flex cursor-pointer items-center justify-between gap-4 text-sm font-semibold text-stone-900">
                      Background Knowledge
                    </summary>
                    <div className="mt-4 space-y-4">
                      {paragraphDetail?.background_knowledge?.length ? (
                        paragraphDetail.background_knowledge.map((item) => (
                          <div key={item.title} className="rounded-sm border border-stone-200 bg-stone-50 p-4">
                            <p className="text-sm font-semibold text-stone-900">{item.title}</p>
                            <p className="mt-2 text-sm text-stone-600">{item.what_it_is}</p>
                            <p className="mt-2 text-sm text-stone-600">{item.why_it_matters}</p>
                          </div>
                        ))
                      ) : (
                        <p className="text-sm text-stone-600">No background knowledge has been generated for this paragraph yet.</p>
                      )}
                    </div>
                  </details>

                  <details className="rounded-sm border border-stone-200 bg-white p-6 shadow-sm">
                    <summary className="flex cursor-pointer items-center justify-between gap-4 text-sm font-semibold text-stone-900">
                      Walkthrough
                    </summary>
                    <div className="mt-4 space-y-4">
                      {paragraphDetail?.walkthrough ? (
                        <>
                          <p className="text-sm leading-8 text-stone-700">{paragraphDetail.walkthrough.content}</p>
                          <p className="text-sm font-medium text-stone-600">Role in the Book: {paragraphDetail.walkthrough.role_in_book}</p>
                        </>
                      ) : (
                        <p className="text-sm text-stone-600">No walkthrough has been generated for this paragraph yet.</p>
                      )}
                    </div>
                  </details>
                </section>
              </>
            )}
          </div>
        ) : null}
      </div>
    </main>
  );
}
