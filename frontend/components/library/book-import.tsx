"use client";

import { useRef, useState } from "react";

import { uploadBook, type Book } from "@/lib/books";

type BookImportProps = {
  onImported: (book: Book) => void;
};

export function BookImport({ onImported }: BookImportProps) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [isUploading, setIsUploading] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  async function handleFileSelection(
    event: React.ChangeEvent<HTMLInputElement>,
  ) {
    const [file] = Array.from(event.target.files ?? []);
    event.target.value = "";
    if (!file) return;

    setIsUploading(true);
    setErrorMessage(null);
    try {
      const book = await uploadBook(file);
      onImported(book);
    } catch (error) {
      setErrorMessage(
        error instanceof Error ? error.message : "Unable to import this book.",
      );
    } finally {
      setIsUploading(false);
    }
  }

  return (
    <div className="flex flex-col items-start gap-2 sm:items-end">
      <input
        ref={inputRef}
        type="file"
        accept="application/pdf,.pdf"
        className="sr-only"
        onChange={handleFileSelection}
      />
      <button
        type="button"
        className="rounded-sm bg-[#183b63] px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-[#102d4d] disabled:cursor-not-allowed disabled:bg-stone-400"
        onClick={() => inputRef.current?.click()}
        disabled={isUploading}
      >
        {isUploading ? "Importing…" : "Import Book"}
      </button>
      {errorMessage ? (
        <p className="max-w-60 text-sm text-red-700" role="alert">
          {errorMessage}
        </p>
      ) : null}
    </div>
  );
}
