"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { getCoverUrl, deleteBook, compileBook, getCompilationStatus, type Book } from "@/lib/books";

type BookCardProps = {
  book: Book;
  onDeleted: (bookId: number) => void;
  onStatusUpdated: (bookId: number, status: string) => void;
};

const statusLabels: Record<string, string> = {
  pending: "Pending compilation",
  compiling: "Compiling",
  completed: "Compiled",
  failed: "Compilation failed",
};

export function BookCard({ book, onDeleted, onStatusUpdated }: BookCardProps) {
  const [status, setStatus] = useState<string | null>(book.status);
  const [progressPercent, setProgressPercent] = useState<number>(0);
  const [currentPass, setCurrentPass] = useState<number | null>(null);
  const [isActionLoading, setIsActionLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const coverUrl = getCoverUrl(book.cover_url);
  const compilationStatusLabel = status ? (statusLabels[status] ?? status) : "Pending compilation";

  // If currently compiling, start polling status
  useEffect(() => {
    setStatus(book.status);
    if (book.status !== "compiling") return;

    let intervalId: NodeJS.Timeout;
    
    async function poll() {
      try {
        const progress = await getCompilationStatus(book.id);
        setProgressPercent(progress.percentage);
        setCurrentPass(progress.current_pass);
          
        if (progress.completed) {
          setStatus("completed");
          onStatusUpdated(book.id, "completed");
          clearInterval(intervalId);
        } else if (progress.failed) {
          setStatus("failed");
          onStatusUpdated(book.id, "failed");
          clearInterval(intervalId);
        }
      } catch (err) {
        // Suppress errors during transient background polling
        console.error("Polling error:", err);
      }
    }

    void poll();
    intervalId = setInterval(() => void poll(), 3000);

    return () => clearInterval(intervalId);
  }, [book.status, book.id]);

  async function handleCompile() {
    setIsActionLoading(true);
    setErrorMsg(null);
    try {
      await compileBook(book.id);
      setStatus("compiling");
      onStatusUpdated(book.id, "compiling");
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Could not start compilation.");
    } finally {
      setIsActionLoading(false);
    }
  }

  async function handleDelete() {
    if (!confirm(`Are you sure you want to delete "${book.title}"?`)) return;
    setIsActionLoading(true);
    setErrorMsg(null);
    try {
      await deleteBook(book.id);
      onDeleted(book.id);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Could not delete book.");
      setIsActionLoading(false);
    }
  }

  return (
    <article className="grid grid-cols-[5.5rem_1fr] gap-5 border-t border-stone-200 py-6 sm:grid-cols-[6.5rem_1fr]">
      <div className="flex aspect-[2/3] items-center justify-center overflow-hidden rounded-sm bg-stone-200 text-center text-xs leading-5 text-stone-500">
        {coverUrl ? (
          <img
            src={coverUrl}
            alt={`Cover of ${book.title}`}
            className="h-full w-full object-cover"
          />
        ) : (
          <span>No cover available</span>
        )}
      </div>

      <div className="flex min-w-0 flex-col justify-between">
        <div>
          <h2 className="text-xl leading-7 text-stone-900">{book.title}</h2>
          <p className="mt-1 text-sm text-stone-600">
            {book.author || "Author unavailable"}
          </p>
          <p className="mt-4 text-sm text-stone-500 flex items-center gap-2">
            <span>{compilationStatusLabel}</span>
            {book.total_pages ? <span>· {book.total_pages} pages</span> : ""}
          </p>
          
          {status === "compiling" && (
            <div className="mt-2 w-full max-w-xs">
              <div className="h-1.5 w-full bg-stone-200 rounded-sm overflow-hidden">
                <div
                  className="h-full bg-[#183b63] transition-all duration-300"
                  style={{ width: `${progressPercent}%` }}
                />
              </div>
              <span className="text-xs text-stone-500 mt-1 block">
                {progressPercent}% compiled
              </span>
              {currentPass ? (
                <span className="text-xs text-stone-500 block">
                  Pass {currentPass} of 4
                </span>
              ) : null}
            </div>
          )}
          
          {errorMsg && (
            <p className="mt-2 text-xs text-red-600 font-medium" role="alert">
              {errorMsg}
            </p>
          )}
        </div>

        <div className="mt-4 flex flex-wrap gap-3">
          {status === "completed" ? (
            <Link
              href={`/book/${book.id}`}
              className="rounded-sm bg-[#183b63] px-3.5 py-1.5 text-xs font-medium text-white transition-colors hover:bg-[#102d4d]"
            >
              Open Book
            </Link>
          ) : (
            <button
              type="button"
              onClick={handleCompile}
              disabled={status === "compiling" || isActionLoading}
              className="rounded-sm bg-stone-800 px-3.5 py-1.5 text-xs font-medium text-white transition-colors hover:bg-stone-700 disabled:cursor-not-allowed disabled:bg-stone-300 disabled:text-stone-500"
            >
              {status === "failed" ? "Resume Compilation" : "Compile"}
            </button>
          )}

          <button
            type="button"
            onClick={handleDelete}
            disabled={isActionLoading}
            className="rounded-sm border border-stone-300 px-3.5 py-1.5 text-xs font-medium text-stone-700 transition-colors hover:bg-stone-50 hover:text-red-700 disabled:cursor-not-allowed disabled:opacity-50"
          >
            Delete
          </button>
        </div>
      </div>
    </article>
  );
}
