"use client";

import { useEffect, useState } from "react";

import { getBooks, type Book } from "@/lib/books";

import { BookCard } from "./book-card";
import { BookImport } from "./book-import";

export function Library() {
  const [books, setBooks] = useState<Book[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  useEffect(() => {
    void loadBooks();
  }, []);

  async function loadBooks() {
    setIsLoading(true);
    setErrorMessage(null);
    try {
      setBooks(await getBooks());
    } catch (error) {
      setErrorMessage(
        error instanceof Error ? error.message : "Unable to load your library.",
      );
    } finally {
      setIsLoading(false);
    }
  }

  function addImportedBook(book: Book) {
    setBooks((currentBooks) => [book, ...currentBooks]);
  }

  function handleBookDeleted(bookId: number) {
    setBooks((currentBooks) => currentBooks.filter((b) => b.id !== bookId));
  }

  function handleBookStatusUpdated(bookId: number, nextStatus: string) {
    setBooks((currentBooks) =>
      currentBooks.map((b) => (b.id === bookId ? { ...b, status: nextStatus } : b)),
    );
  }

  return (
    <main className="min-h-screen px-6 py-8 sm:px-10 lg:px-16">
      <div className="mx-auto max-w-5xl">
        <header className="flex items-start justify-between gap-6 border-b border-stone-200 pb-7">
          <div>
            <p className="text-2xl text-stone-900">Gloss</p>
            <p className="mt-2 text-sm text-stone-600">
              Understand difficult books without replacing them.
            </p>
          </div>
          <div className="flex items-end gap-5">
            <BookImport onImported={addImportedBook} />
            <span className="pb-2 text-sm text-stone-500">Settings</span>
          </div>
        </header>

        <section className="pt-12" aria-labelledby="books-heading">
          <h1 id="books-heading" className="text-3xl text-stone-900">
            Books
          </h1>

          {isLoading ? (
            <p className="mt-8 text-stone-600">Loading library…</p>
          ) : null}

          {errorMessage ? (
            <div className="mt-8 flex items-center gap-4" role="alert">
              <p className="text-stone-700">{errorMessage}</p>
              <button
                type="button"
                className="text-sm font-medium text-[#183b63] underline underline-offset-4"
                onClick={() => void loadBooks()}
              >
                Retry
              </button>
            </div>
          ) : null}

          {!isLoading && !errorMessage && books.length === 0 ? (
            <p className="mt-8 max-w-md text-lg leading-8 text-stone-600">
              Import a PDF to begin your library.
            </p>
          ) : null}

          <div className="mt-6">
            {books.map((book) => (
              <BookCard
                key={book.id}
                book={book}
                onDeleted={handleBookDeleted}
                onStatusUpdated={handleBookStatusUpdated}
              />
            ))}
          </div>
        </section>
      </div>
    </main>
  );
}
