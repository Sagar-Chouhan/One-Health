import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { getSession } from "../../lib/session.js";

function formatSize(bytes) {
  if (!bytes) return "";
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

const EMPTY_ATTACHMENTS = [];
const attachmentUrl = (att, variant = "orig") =>
  variant === "thumb" ? `/api/attachments/${att.attachment_id}?size=thumb` : `/api/attachments/${att.attachment_id}`;

// Bounded in-memory LRU caches keyed per auth token so switching accounts
// never leaks cached blobs and reopening records renders instantly.
const MAX_THUMB_CACHE = 60;
const MAX_FULL_CACHE = 20;
let cachedToken = null;
const thumbCache = new Map();
const fullCache = new Map();

function getAuthToken() {
  return getSession()?.token || localStorage.getItem("oh_token") || "";
}

function syncCacheOwner(token) {
  if (cachedToken === token) return;
  for (const url of thumbCache.values()) URL.revokeObjectURL(url);
  for (const url of fullCache.values()) URL.revokeObjectURL(url);
  thumbCache.clear();
  fullCache.clear();
  cachedToken = token;
}

function cacheGet(cache, key) {
  if (!cache.has(key)) return undefined;
  const val = cache.get(key);
  cache.delete(key);
  cache.set(key, val);
  return val;
}

function cacheSet(cache, max, key, blob) {
  const existing = cache.get(key);
  if (existing) URL.revokeObjectURL(existing);
  const url = URL.createObjectURL(blob);
  cache.set(key, url);
  if (cache.size > max) {
    const oldestKey = cache.keys().next().value;
    const oldestUrl = cache.get(oldestKey);
    cache.delete(oldestKey);
    if (oldestUrl) URL.revokeObjectURL(oldestUrl);
  }
  return url;
}

async function fetchAttachmentBlob(url, { signal, onProgress } = {}) {
  const token = getAuthToken();
  const headers = token ? { Authorization: `Bearer ${token}` } : {};
  const response = await fetch(url, { headers, signal });
  if (!response.ok) throw new Error("Could not access attachment.");

  const total = Number(response.headers.get("content-length")) || 0;
  if (!onProgress || !total || !response.body?.getReader) {
    return response.blob();
  }

  const reader = response.body.getReader();
  const chunks = [];
  let loaded = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks.push(value);
    loaded += value.byteLength;
    onProgress(Math.min(100, Math.round((loaded / total) * 100)));
  }
  return new Blob(chunks, { type: response.headers.get("content-type") || "application/octet-stream" });
}

function LazyPhotoCard({
  att,
  compact,
  requireTeamAccess,
  mediaUrl,
  failed,
  progress,
  onVisible,
  onRetry,
  onOpen,
  onImageError,
}) {
  const ref = useRef(null);
  const [imgLoaded, setImgLoaded] = useState(false);

  useEffect(() => {
    setImgLoaded(false);
  }, [mediaUrl]);

  useEffect(() => {
    if (!requireTeamAccess || mediaUrl || failed) return;
    if (compact || typeof IntersectionObserver === "undefined") {
      onVisible(att);
      return;
    }
    const el = ref.current;
    if (!el) return;
    const observer = new IntersectionObserver(
      (entries) => {
        if (entries.some((entry) => entry.isIntersecting)) {
          observer.disconnect();
          onVisible(att);
        }
      },
      { rootMargin: "120px" }
    );
    observer.observe(el);
    return () => observer.disconnect();
  }, [att, compact, failed, mediaUrl, onVisible, requireTeamAccess]);

  const loading = !failed && !mediaUrl;
  const canOpen = Boolean(mediaUrl && !failed);

  return (
    <div
      ref={ref}
      onClick={() => { if (canOpen) onOpen(att); }}
      className={
        compact
          ? `group relative w-16 h-16 rounded-lg overflow-hidden border border-slate-200 bg-slate-100 ${canOpen ? "cursor-pointer hover:shadow-md" : "cursor-default"}`
          : `group flex flex-col rounded-xl overflow-hidden border border-slate-200 bg-white ${canOpen ? "cursor-pointer hover:border-slate-300 hover:shadow-md" : "cursor-default"} transition-all`
      }
    >
      <div className={compact ? "relative w-full h-full bg-slate-100" : "relative aspect-square w-full bg-slate-100 overflow-hidden"}>
        {(loading || (mediaUrl && !failed && !imgLoaded)) && (
          <div className="absolute inset-0 bg-slate-200 animate-pulse flex flex-col items-center justify-center gap-1.5 px-2">
            <span className="w-5 h-5 rounded-full border-2 border-slate-300 border-t-[#0f766e] animate-spin" aria-hidden="true" />
            {!compact && progress > 0 && progress < 100 && (
              <div className="w-full max-w-[70%] h-1 rounded-full bg-slate-300 overflow-hidden">
                <div className="h-full bg-[#0f766e] transition-all duration-150" style={{ width: `${progress}%` }} />
              </div>
            )}
          </div>
        )}
        {failed && (
          <div className="w-full h-full bg-slate-50 flex flex-col items-center justify-center gap-1.5 p-2 text-center text-slate-400">
            <svg className="w-6 h-6 text-slate-300" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.75} d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
            </svg>
            {!compact && (
              <>
                <span className="text-[10px] font-semibold text-slate-500">Unavailable</span>
                {requireTeamAccess && (
                  <button
                    type="button"
                    onClick={(e) => { e.stopPropagation(); onRetry(att); }}
                    className="px-2 py-0.5 rounded bg-white border border-slate-300 text-[10px] font-semibold text-slate-700 hover:bg-slate-100 cursor-pointer"
                  >
                    Retry
                  </button>
                )}
              </>
            )}
          </div>
        )}
        {mediaUrl && !failed && (
          <>
            <img
              src={mediaUrl}
              alt={att.file_name}
              className={`w-full h-full object-cover transition-opacity duration-200 ${imgLoaded ? "opacity-100" : "opacity-0"}`}
              loading="lazy"
              decoding="async"
              onLoad={() => setImgLoaded(true)}
              onError={() => onImageError(att)}
            />
            <div className="absolute inset-0 bg-slate-950/35 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
              <svg className="w-5 h-5 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0zM10 7v6m3-3H7" />
              </svg>
            </div>
          </>
        )}
      </div>
      {!compact && (
        <div className="px-2.5 py-2 border-t border-slate-100 bg-white">
          <span className="block text-[11px] font-medium text-slate-700 truncate" title={att.file_name}>
            {att.file_name}
          </span>
          {att.size_bytes > 0 && (
            <span className="block text-[10px] text-slate-400 mt-0.5">{formatSize(att.size_bytes)}</span>
          )}
        </div>
      )}
    </div>
  );
}

export default function AttachmentViewer({
  attachments = EMPTY_ATTACHMENTS,
  title = "Attachments",
  compact = false,
  requireTeamAccess = false,
}) {
  const [selectedImage, setSelectedImage] = useState(null);
  const [selectedVideo, setSelectedVideo] = useState(null);
  const [thumbUrls, setThumbUrls] = useState({});
  const [fullImageUrl, setFullImageUrl] = useState(null);
  const [fullLoading, setFullLoading] = useState(false);
  const [fullProgress, setFullProgress] = useState(0);
  const [progressById, setProgressById] = useState({});
  const [failedIds, setFailedIds] = useState({});
  const [videoUrl, setVideoUrl] = useState(null);
  const [videoError, setVideoError] = useState(false);

  const inFlightRef = useRef(new Map());

  const photos = useMemo(
    () => (attachments || EMPTY_ATTACHMENTS).filter((a) => a.file_kind === "IMAGE"),
    [attachments]
  );
  const videos = useMemo(
    () => (attachments || EMPTY_ATTACHMENTS).filter((a) => a.file_kind === "VIDEO"),
    [attachments]
  );
  const documents = useMemo(
    () => (attachments || EMPTY_ATTACHMENTS).filter((a) => a.file_kind === "DOCUMENT"),
    [attachments]
  );

  // Stable key prevents detail.attachments (new array ref) from aborting/restarting downloads.
  const photoIdsKey = useMemo(
    () => photos.map((a) => a.attachment_id).join(","),
    [photos]
  );

  useEffect(() => {
    const inFlight = inFlightRef.current;
    for (const controller of inFlight.values()) controller.abort();
    inFlight.clear();
    setFailedIds({});
    setProgressById({});

    if (!requireTeamAccess) {
      setThumbUrls({});
      return;
    }

    const token = getAuthToken();
    syncCacheOwner(token);

    const hydrated = {};
    for (const idStr of photoIdsKey.split(",").filter(Boolean)) {
      const id = Number(idStr);
      const cached = cacheGet(thumbCache, id);
      if (cached) hydrated[id] = cached;
    }
    setThumbUrls(hydrated);

    return () => {
      for (const controller of inFlight.values()) controller.abort();
      inFlight.clear();
    };
  }, [photoIdsKey, requireTeamAccess]);

  const loadThumbnail = useCallback((att) => {
    if (!requireTeamAccess) return;
    const id = att.attachment_id;
    const token = getAuthToken();
    syncCacheOwner(token);

    const cached = cacheGet(thumbCache, id);
    if (cached) {
      setThumbUrls((current) => (current[id] === cached ? current : { ...current, [id]: cached }));
      setFailedIds((current) => {
        if (!current[id]) return current;
        const next = { ...current };
        delete next[id];
        return next;
      });
      return;
    }

    if (inFlightRef.current.has(id)) return;
    const controller = new AbortController();
    inFlightRef.current.set(id, controller);

    setFailedIds((current) => {
      if (!current[id]) return current;
      const next = { ...current };
      delete next[id];
      return next;
    });
    setProgressById((current) => ({ ...current, [id]: 0 }));

    fetchAttachmentBlob(attachmentUrl(att, "thumb"), {
      signal: controller.signal,
      onProgress: (pct) => {
        if (!controller.signal.aborted) {
          setProgressById((current) => ({ ...current, [id]: pct }));
        }
      },
    })
      .then((blob) => {
        if (controller.signal.aborted) return;
        const url = cacheSet(thumbCache, MAX_THUMB_CACHE, id, blob);
        setThumbUrls((current) => ({ ...current, [id]: url }));
        setProgressById((current) => ({ ...current, [id]: 100 }));
      })
      .catch(() => {
        if (!controller.signal.aborted) {
          setFailedIds((current) => ({ ...current, [id]: true }));
        }
      })
      .finally(() => {
        if (inFlightRef.current.get(id) === controller) {
          inFlightRef.current.delete(id);
        }
      });
  }, [requireTeamAccess]);

  // Thumbnail-first lightbox: show thumbnail immediately, then upgrade to full-res.
  useEffect(() => {
    setFullProgress(0);
    if (!selectedImage || !requireTeamAccess) {
      setFullImageUrl(null);
      setFullLoading(false);
      return;
    }

    const id = selectedImage.attachment_id;
    const token = getAuthToken();
    syncCacheOwner(token);

    const cached = cacheGet(fullCache, id);
    if (cached) {
      setFullImageUrl({ id, url: cached });
      setFullLoading(false);
      return;
    }

    setFullImageUrl(null);
    setFullLoading(true);
    const controller = new AbortController();

    fetchAttachmentBlob(attachmentUrl(selectedImage, "orig"), {
      signal: controller.signal,
      onProgress: (pct) => {
        if (!controller.signal.aborted) setFullProgress(pct);
      },
    })
      .then((blob) => {
        if (controller.signal.aborted) return;
        const url = cacheSet(fullCache, MAX_FULL_CACHE, id, blob);
        setFullImageUrl({ id, url });
      })
      .catch(() => {
        // Keep displaying the thumbnail cleanly if full-res fetch fails.
      })
      .finally(() => {
        if (!controller.signal.aborted) setFullLoading(false);
      });

    return () => controller.abort();
  }, [selectedImage, requireTeamAccess]);

  useEffect(() => {
    setVideoUrl(null);
    setVideoError(false);
    if (!requireTeamAccess || !selectedVideo) return;
    const controller = new AbortController();
    let url;
    fetchAttachmentBlob(attachmentUrl(selectedVideo, "orig"), { signal: controller.signal })
      .then((blob) => {
        if (controller.signal.aborted) return;
        url = URL.createObjectURL(blob);
        setVideoUrl({ attachmentId: selectedVideo.attachment_id, url });
      })
      .catch(() => {
        if (!controller.signal.aborted) setVideoError(true);
      });
    return () => {
      controller.abort();
      if (url) URL.revokeObjectURL(url);
    };
  }, [selectedVideo, requireTeamAccess]);

  useEffect(() => {
    if (!selectedImage && !selectedVideo) return;
    const onKeyDown = (event) => {
      if (event.key === "Escape") {
        event.stopPropagation();
        setSelectedImage(null);
        setSelectedVideo(null);
      }
    };
    window.addEventListener("keydown", onKeyDown, true);
    return () => window.removeEventListener("keydown", onKeyDown, true);
  }, [selectedImage, selectedVideo]);

  if (!attachments || attachments.length === 0) {
    if (compact) return null;
    return (
      <div className="text-xs text-slate-400 italic py-2 flex items-center gap-1.5">
        <svg className="w-3.5 h-3.5 text-slate-300" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13" />
        </svg>
        No attachments
      </div>
    );
  }

  const getThumbUrl = (att) => {
    if (!requireTeamAccess) return att.url || att.file_url || attachmentUrl(att, "orig");
    return thumbUrls[att.attachment_id];
  };

  const getLightboxUrl = (att) => {
    if (!requireTeamAccess) return att.url || att.file_url || attachmentUrl(att, "orig");
    if (fullImageUrl?.id === att.attachment_id) return fullImageUrl.url;
    return thumbUrls[att.attachment_id];
  };

  const getVideoSrc = (att) => {
    if (!requireTeamAccess) return att.url || att.file_url || attachmentUrl(att, "orig");
    return videoUrl?.attachmentId === att.attachment_id ? videoUrl.url : undefined;
  };

  const handleDownload = async (att) => {
    try {
      const target = requireTeamAccess ? attachmentUrl(att, "orig") : (att.url || att.file_url || attachmentUrl(att, "orig"));
      const blob = await fetchAttachmentBlob(target);
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = att.file_name || `attachment-${att.attachment_id}`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch {
      if (requireTeamAccess) {
        setFailedIds((current) => ({ ...current, [att.attachment_id]: true }));
      } else {
        window.open(att.url || att.file_url || attachmentUrl(att, "orig"), "_blank");
      }
    }
  };

  const anyFailed = Object.keys(failedIds).length > 0;

  return (
    <div className="flex flex-col gap-3 w-full">
      {!compact && (
        <div className="flex items-center justify-between border-b border-slate-200 pb-2">
          <span className="text-[11px] font-bold text-slate-700 uppercase tracking-wider flex items-center gap-1.5">
            <svg className="w-4 h-4 text-[#0f766e]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13" />
            </svg>
            {title} ({attachments.length})
          </span>
          <div className="flex items-center gap-1.5 text-[11px] font-semibold text-slate-500">
            {photos.length > 0 && <span>{photos.length} photo{photos.length > 1 ? "s" : ""}</span>}
            {photos.length > 0 && (videos.length > 0 || documents.length > 0) && <span>·</span>}
            {videos.length > 0 && <span>{videos.length} video{videos.length > 1 ? "s" : ""}</span>}
            {videos.length > 0 && documents.length > 0 && <span>·</span>}
            {documents.length > 0 && <span>{documents.length} doc{documents.length > 1 ? "s" : ""}</span>}
          </div>
        </div>
      )}

      {anyFailed && !compact && (
        <div className="flex items-center gap-2 rounded-lg border border-amber-200 bg-amber-50 px-3 py-2 text-xs text-amber-800" role="alert">
          <svg className="w-4 h-4 shrink-0 text-amber-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01M5.07 19h13.86a2 2 0 001.73-3L13.73 4a2 2 0 00-3.46 0L3.34 16a2 2 0 001.73 3z" />
          </svg>
          <span>Some attachment files could not be loaded from storage.</span>
        </div>
      )}

      {/* Photos Grid */}
      {photos.length > 0 && (
        <div className={compact ? "flex flex-wrap gap-2" : "grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3"}>
          {photos.map((att) => (
            <LazyPhotoCard
              key={att.attachment_id}
              att={att}
              compact={compact}
              requireTeamAccess={requireTeamAccess}
              mediaUrl={getThumbUrl(att)}
              failed={Boolean(failedIds[att.attachment_id])}
              progress={progressById[att.attachment_id] || 0}
              onVisible={loadThumbnail}
              onRetry={loadThumbnail}
              onOpen={setSelectedImage}
              onImageError={(failedAtt) =>
                setFailedIds((current) => ({ ...current, [failedAtt.attachment_id]: true }))
              }
            />
          ))}
        </div>
      )}

      {/* Videos List */}
      {videos.length > 0 && (
        <div className="flex flex-col gap-2">
          {videos.map((att) => (
            <div
              key={att.attachment_id}
              onClick={() => setSelectedVideo(att)}
              className="flex items-center justify-between px-3 py-2.5 rounded-xl bg-purple-50/70 border border-purple-200 hover:bg-purple-50 cursor-pointer transition-colors text-xs"
            >
              <div className="flex items-center gap-2.5 truncate">
                <span className="px-1.5 py-0.5 rounded bg-purple-600 text-white font-bold text-[9px] uppercase tracking-wide shrink-0">
                  Play
                </span>
                <span className="font-semibold text-purple-900 truncate" title={att.file_name}>
                  {att.file_name}
                </span>
                {att.size_bytes && (
                  <span className="text-purple-600/80 text-[11px] shrink-0">
                    ({formatSize(att.size_bytes)})
                  </span>
                )}
              </div>
              <svg className="w-4 h-4 text-purple-600 shrink-0" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" clipRule="evenodd" />
              </svg>
            </div>
          ))}
        </div>
      )}

      {/* Documents List */}
      {documents.length > 0 && (
        <div className="flex flex-col gap-2">
          {documents.map((att) => (
            <div
              key={att.attachment_id}
              onClick={() => handleDownload(att)}
              className="flex items-center justify-between px-3 py-2.5 rounded-xl bg-emerald-50/70 border border-emerald-200 hover:bg-emerald-50 cursor-pointer transition-colors text-xs"
            >
              <div className="flex items-center gap-2.5 truncate">
                <span className="px-1.5 py-0.5 rounded bg-emerald-600 text-white font-bold text-[9px] uppercase tracking-wide shrink-0">
                  DOC
                </span>
                <span className="font-semibold text-emerald-950 truncate" title={att.file_name}>
                  {att.file_name}
                </span>
                {att.size_bytes && (
                  <span className="text-emerald-700/80 text-[11px] shrink-0">
                    ({formatSize(att.size_bytes)})
                  </span>
                )}
              </div>
              <span className="text-emerald-700 font-bold text-xs hover:underline flex items-center gap-1 shrink-0">
                Download
                <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                </svg>
              </span>
            </div>
          ))}
        </div>
      )}

      {/* Lightbox Modal for Photo Preview (thumbnail immediately, upgrades to full-res) */}
      {selectedImage && (
        <div
          className="fixed inset-0 z-[60] bg-black/80 backdrop-blur-sm flex items-center justify-center p-4"
          onClick={() => setSelectedImage(null)}
        >
          <div
            className="relative max-w-4xl w-full max-h-[90vh] bg-slate-900 rounded-2xl overflow-hidden shadow-2xl flex flex-col"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="shrink-0 flex items-center justify-between px-4 py-3 bg-slate-950 text-white text-xs gap-4">
              <div className="flex items-center gap-2 min-w-0">
                <span className="font-semibold truncate">{selectedImage.file_name}</span>
                {selectedImage.size_bytes > 0 && (
                  <span className="text-slate-400 shrink-0">({formatSize(selectedImage.size_bytes)})</span>
                )}
              </div>
              <div className="flex items-center gap-3 shrink-0">
                <button
                  type="button"
                  onClick={() => handleDownload(selectedImage)}
                  className="text-slate-300 hover:text-white font-semibold underline text-xs cursor-pointer"
                >
                  Download
                </button>
                <button
                  type="button"
                  onClick={() => setSelectedImage(null)}
                  className="text-white hover:text-red-400 font-bold text-lg leading-none cursor-pointer"
                  aria-label="Close preview"
                >
                  ✕
                </button>
              </div>
            </div>
            <div className="relative flex-1 p-3 flex items-center justify-center bg-black overflow-auto min-h-[240px]">
              {getLightboxUrl(selectedImage) ? (
                <img
                  src={getLightboxUrl(selectedImage)}
                  alt={selectedImage.file_name}
                  className="max-h-[78vh] w-auto object-contain rounded transition-opacity duration-200"
                />
              ) : (
                <span className="w-7 h-7 rounded-full border-2 border-slate-600 border-t-white animate-spin" aria-label="Loading image" />
              )}
              {fullLoading && (
                <div className="absolute bottom-4 left-1/2 -translate-x-1/2 flex items-center gap-2 rounded-full bg-slate-900/85 border border-white/15 px-3.5 py-1.5 text-[11px] font-medium text-white shadow-lg">
                  <span className="w-3.5 h-3.5 rounded-full border-2 border-white/30 border-t-white animate-spin" aria-hidden="true" />
                  <span>
                    Loading full resolution{fullProgress > 0 && fullProgress < 100 ? ` (${fullProgress}%)` : "…"}
                  </span>
                </div>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Video Player Modal */}
      {selectedVideo && (
        <div
          className="fixed inset-0 z-[60] bg-black/85 backdrop-blur-sm flex items-center justify-center p-4"
          onClick={() => setSelectedVideo(null)}
        >
          <div
            className="relative max-w-3xl w-full bg-slate-950 rounded-2xl overflow-hidden shadow-2xl flex flex-col"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="shrink-0 flex items-center justify-between px-4 py-3 bg-slate-900 text-white text-xs gap-4">
              <span className="font-semibold truncate">{selectedVideo.file_name}</span>
              <button
                type="button"
                onClick={() => setSelectedVideo(null)}
                className="text-white hover:text-red-400 font-bold text-lg leading-none cursor-pointer"
                aria-label="Close video"
              >
                ✕
              </button>
            </div>
            <div className="p-3 bg-black flex items-center justify-center min-h-[200px]">
              {videoError ? (
                <p className="text-sm text-slate-300 m-0">Unable to load this video from storage.</p>
              ) : getVideoSrc(selectedVideo) ? (
                <video
                  controls
                  autoPlay
                  className="w-full max-h-[75vh] rounded"
                  src={getVideoSrc(selectedVideo)}
                >
                  Your browser does not support HTML5 video.
                </video>
              ) : (
                <span className="text-xs text-slate-400">Loading video…</span>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
