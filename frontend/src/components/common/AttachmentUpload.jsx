import React, { useState, useRef } from "react";

const LIMITS = {
  IMAGE: { maxBytes: 5 * 1024 * 1024, maxMb: 5, label: "Images", accept: "image/jpeg,image/png,image/webp" },
  VIDEO: { maxBytes: 25 * 1024 * 1024, maxMb: 25, label: "Videos", accept: "video/mp4,video/webm" },
  DOCUMENT: { maxBytes: 10 * 1024 * 1024, maxMb: 10, label: "Documents", accept: "application/pdf,.doc,.docx" },
};

function formatSize(bytes) {
  if (!bytes) return "0 B";
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

export default function AttachmentUpload({
  photos = [],
  videos = [],
  documents = [],
  onChange,
  disabled = false,
  allowMultiple = true,
}) {
  const [errorMsg, setErrorMsg] = useState("");
  const photoInputRef = useRef(null);
  const videoInputRef = useRef(null);
  const docInputRef = useRef(null);

  const handleFiles = (type, fileList) => {
    setErrorMsg("");
    const limit = LIMITS[type];
    const newFiles = Array.from(fileList || []);
    const valid = [];

    for (const f of newFiles) {
      if (f.size > limit.maxBytes) {
        setErrorMsg(`"${f.name}" exceeds the maximum ${limit.label} size of ${limit.maxMb} MB.`);
        return;
      }
      valid.push(f);
    }

    if (type === "IMAGE") {
      const updated = allowMultiple ? [...photos, ...valid] : valid.slice(0, 1);
      onChange?.({ photos: updated, videos, documents });
    } else if (type === "VIDEO") {
      const updated = allowMultiple ? [...videos, ...valid] : valid.slice(0, 1);
      onChange?.({ photos, videos: updated, documents });
    } else if (type === "DOCUMENT") {
      const updated = allowMultiple ? [...documents, ...valid] : valid.slice(0, 1);
      onChange?.({ photos, videos, documents: updated });
    }
  };

  const removePhoto = (idx) => {
    const updated = photos.filter((_, i) => i !== idx);
    onChange?.({ photos: updated, videos, documents });
  };

  const removeVideo = (idx) => {
    const updated = videos.filter((_, i) => i !== idx);
    onChange?.({ photos, videos: updated, documents });
  };

  const removeDoc = (idx) => {
    const updated = documents.filter((_, i) => i !== idx);
    onChange?.({ photos, videos, documents: updated });
  };

  const totalCount = photos.length + videos.length + documents.length;

  return (
    <div className="flex flex-col gap-3 w-full bg-slate-50 border border-slate-200 rounded-xl p-3.5 transition-all">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <svg className="w-4 h-4 text-[#0f766e]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13" />
          </svg>
          <span className="text-xs font-bold text-slate-800 uppercase tracking-wide">
            Optional Attachments {totalCount > 0 && `(${totalCount})`}
          </span>
        </div>
        <span className="text-[11px] text-slate-500 font-medium">
          Photos (≤5MB) · Videos (≤25MB) · Docs (≤10MB)
        </span>
      </div>

      {errorMsg && (
        <div className="p-2.5 rounded-lg bg-red-50 border border-red-200 text-xs text-red-700 font-semibold flex items-center justify-between">
          <span>{errorMsg}</span>
          <button
            type="button"
            onClick={() => setErrorMsg("")}
            className="text-red-500 hover:text-red-800 font-bold ml-2"
          >
            ×
          </button>
        </div>
      )}

      {/* Upload button triggers */}
      <div className="flex flex-wrap items-center gap-2">
        <input
          ref={photoInputRef}
          type="file"
          accept={LIMITS.IMAGE.accept}
          multiple={allowMultiple}
          className="hidden"
          disabled={disabled}
          onChange={(e) => {
            handleFiles("IMAGE", e.target.files);
            e.target.value = "";
          }}
        />
        <button
          type="button"
          disabled={disabled}
          onClick={() => photoInputRef.current?.click()}
          className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-white hover:bg-slate-100 border border-slate-300 text-slate-700 rounded-lg text-xs font-semibold shadow-xs transition-colors cursor-pointer disabled:opacity-50"
        >
          <svg className="w-3.5 h-3.5 text-blue-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
          </svg>
          Add Photos
        </button>

        <input
          ref={videoInputRef}
          type="file"
          accept={LIMITS.VIDEO.accept}
          multiple={allowMultiple}
          className="hidden"
          disabled={disabled}
          onChange={(e) => {
            handleFiles("VIDEO", e.target.files);
            e.target.value = "";
          }}
        />
        <button
          type="button"
          disabled={disabled}
          onClick={() => videoInputRef.current?.click()}
          className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-white hover:bg-slate-100 border border-slate-300 text-slate-700 rounded-lg text-xs font-semibold shadow-xs transition-colors cursor-pointer disabled:opacity-50"
        >
          <svg className="w-3.5 h-3.5 text-purple-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
          </svg>
          Add Video
        </button>

        <input
          ref={docInputRef}
          type="file"
          accept={LIMITS.DOCUMENT.accept}
          multiple={allowMultiple}
          className="hidden"
          disabled={disabled}
          onChange={(e) => {
            handleFiles("DOCUMENT", e.target.files);
            e.target.value = "";
          }}
        />
        <button
          type="button"
          disabled={disabled}
          onClick={() => docInputRef.current?.click()}
          className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-white hover:bg-slate-100 border border-slate-300 text-slate-700 rounded-lg text-xs font-semibold shadow-xs transition-colors cursor-pointer disabled:opacity-50"
        >
          <svg className="w-3.5 h-3.5 text-emerald-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
          </svg>
          Add Document
        </button>
      </div>

      {/* Selected Photos Previews */}
      {photos.length > 0 && (
        <div className="flex flex-col gap-1.5 mt-1">
          <span className="text-[11px] font-bold text-slate-600 uppercase">
            Photos ({photos.length})
          </span>
          <div className="flex flex-wrap gap-2.5">
            {photos.map((file, idx) => {
              const url = URL.createObjectURL(file);
              return (
                <div
                  key={`p-${idx}-${file.name}`}
                  className="relative group w-20 h-20 rounded-lg overflow-hidden border border-slate-300 bg-white shadow-xs"
                >
                  <img
                    src={url}
                    alt={file.name}
                    className="w-full h-full object-cover"
                    onLoad={() => URL.revokeObjectURL(url)}
                  />
                  <div className="absolute inset-0 bg-black/40 opacity-0 group-hover:opacity-100 transition-opacity flex flex-col justify-between p-1">
                    <span className="text-[9px] text-white font-medium truncate">
                      {formatSize(file.size)}
                    </span>
                    <button
                      type="button"
                      disabled={disabled}
                      onClick={() => removePhoto(idx)}
                      className="self-end bg-red-600 hover:bg-red-700 text-white rounded-full p-1 leading-none text-xs"
                      title="Remove photo"
                    >
                      ✕
                    </button>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}

      {/* Selected Videos */}
      {videos.length > 0 && (
        <div className="flex flex-col gap-1.5 mt-1">
          <span className="text-[11px] font-bold text-slate-600 uppercase">
            Videos ({videos.length})
          </span>
          <div className="flex flex-col gap-2">
            {videos.map((file, idx) => (
              <div
                key={`v-${idx}-${file.name}`}
                className="flex items-center justify-between p-2 rounded-lg bg-white border border-slate-200 text-xs"
              >
                <div className="flex items-center gap-2 truncate">
                  <span className="p-1.5 rounded-md bg-purple-50 text-purple-600 font-bold text-[10px]">
                    VIDEO
                  </span>
                  <span className="font-medium text-slate-800 truncate" title={file.name}>
                    {file.name}
                  </span>
                  <span className="text-slate-400 text-[11px]">({formatSize(file.size)})</span>
                </div>
                <button
                  type="button"
                  disabled={disabled}
                  onClick={() => removeVideo(idx)}
                  className="text-red-500 hover:text-red-700 p-1 font-bold text-sm"
                  title="Remove video"
                >
                  ✕
                </button>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Selected Documents */}
      {documents.length > 0 && (
        <div className="flex flex-col gap-1.5 mt-1">
          <span className="text-[11px] font-bold text-slate-600 uppercase">
            Documents ({documents.length})
          </span>
          <div className="flex flex-col gap-2">
            {documents.map((file, idx) => (
              <div
                key={`d-${idx}-${file.name}`}
                className="flex items-center justify-between p-2 rounded-lg bg-white border border-slate-200 text-xs"
              >
                <div className="flex items-center gap-2 truncate">
                  <span className="p-1.5 rounded-md bg-emerald-50 text-emerald-600 font-bold text-[10px]">
                    DOC
                  </span>
                  <span className="font-medium text-slate-800 truncate" title={file.name}>
                    {file.name}
                  </span>
                  <span className="text-slate-400 text-[11px]">({formatSize(file.size)})</span>
                </div>
                <button
                  type="button"
                  disabled={disabled}
                  onClick={() => removeDoc(idx)}
                  className="text-red-500 hover:text-red-700 p-1 font-bold text-sm"
                  title="Remove document"
                >
                  ✕
                </button>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
