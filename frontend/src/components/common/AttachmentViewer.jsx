import React, { useEffect, useState } from "react";
import { getSession } from "../../lib/session.js";

function formatSize(bytes) {
  if (!bytes) return "";
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

const EMPTY_ATTACHMENTS = [];
const attachmentUrl = (att) => `/api/attachments/${att.attachment_id}`;

async function fetchAttachment(url, signal) {
  const token = getSession()?.token || localStorage.getItem("oh_token");
  const headers = token ? { Authorization: `Bearer ${token}` } : {};
  const response = await fetch(url, { headers, signal });
  if (!response.ok) throw new Error("Could not access attachment.");
  return response.blob();
}

export default function AttachmentViewer({
  attachments = EMPTY_ATTACHMENTS,
  title = "Attachments",
  compact = false,
  requireTeamAccess = false,
}) {
  const [selectedImage, setSelectedImage] = useState(null);
  const [selectedVideo, setSelectedVideo] = useState(null);
  const [imageUrls, setImageUrls] = useState({});
  const [videoUrl, setVideoUrl] = useState(null);
  const [accessError, setAccessError] = useState(false);

  useEffect(() => {
    if (!requireTeamAccess || !attachments?.length) return;
    const controller = new AbortController();
    const urls = [];
    for (const attachment of attachments) {
      if (attachment.file_kind !== "IMAGE") continue;
      fetchAttachment(attachmentUrl(attachment), controller.signal).then((blob) => {
        if (controller.signal.aborted) return;
        const url = URL.createObjectURL(blob);
        urls.push(url);
        setImageUrls((current) => ({ ...current, [attachment.attachment_id]: url }));
      }).catch(() => {
        if (!controller.signal.aborted) setAccessError(true);
      });
    }
    return () => {
      controller.abort();
      urls.forEach((url) => URL.revokeObjectURL(url));
    };
  }, [attachments, requireTeamAccess]);

  useEffect(() => {
    if (!requireTeamAccess || !selectedVideo) return;
    const controller = new AbortController();
    let url;
    fetchAttachment(attachmentUrl(selectedVideo), controller.signal).then((blob) => {
      if (controller.signal.aborted) return;
      url = URL.createObjectURL(blob);
      setVideoUrl({ attachmentId: selectedVideo.attachment_id, url });
    }).catch(() => {
      if (!controller.signal.aborted) setAccessError(true);
    });
    return () => {
      controller.abort();
      if (url) URL.revokeObjectURL(url);
    };
  }, [selectedVideo, requireTeamAccess]);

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

  const photos = attachments.filter((a) => a.file_kind === "IMAGE");
  const videos = attachments.filter((a) => a.file_kind === "VIDEO");
  const documents = attachments.filter((a) => a.file_kind === "DOCUMENT");

  const getMediaUrl = (att) => {
    if (!requireTeamAccess) return att.url || att.file_url || attachmentUrl(att);
    if (att.file_kind === "IMAGE") return imageUrls[att.attachment_id];
    if (videoUrl?.attachmentId === att.attachment_id) return videoUrl.url;
    return undefined;
  };

  const handleDownload = async (att) => {
    try {
      const blob = await fetchAttachment(requireTeamAccess ? attachmentUrl(att) : getMediaUrl(att));
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = att.file_name || `attachment-${att.attachment_id}`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch {
      if (requireTeamAccess) setAccessError(true);
      else window.open(getMediaUrl(att), "_blank");
    }
  };

  return (
    <div className="flex flex-col gap-2.5 w-full">
      {accessError && <p role="alert">Unable to load an attachment.</p>}
      {!compact && (
        <div className="flex items-center justify-between border-b border-slate-200 pb-1.5">
          <span className="text-xs font-bold text-slate-800 uppercase tracking-wide flex items-center gap-1.5">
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

      {/* Photos Grid */}
      {photos.length > 0 && (
        <div className="flex flex-wrap gap-2">
          {photos.map((att) => (
            <div
              key={att.attachment_id}
              onClick={() => setSelectedImage(att)}
              className="group relative w-16 h-16 md:w-20 md:h-20 rounded-lg overflow-hidden border border-slate-200 bg-slate-100 cursor-pointer shadow-xs hover:shadow-md transition-all hover:scale-105"
            >
              <img
                src={getMediaUrl(att)}
                alt={att.file_name}
                className="w-full h-full object-cover"
                loading="lazy"
                onError={(e) => {
                  e.target.style.display = "none";
                  e.target.parentElement.classList.add("flex", "items-center", "justify-center", "text-[10px]", "text-slate-400");
                  e.target.parentElement.innerText = "Photo";
                }}
              />
              <div className="absolute inset-0 bg-black/30 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
                <svg className="w-5 h-5 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0zM10 7v6m3-3H7" />
                </svg>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Videos List */}
      {videos.length > 0 && (
        <div className="flex flex-col gap-1.5">
          {videos.map((att) => (
            <div
              key={att.attachment_id}
              onClick={() => setSelectedVideo(att)}
              className="flex items-center justify-between p-2 rounded-lg bg-purple-50/60 border border-purple-200/80 hover:bg-purple-50 cursor-pointer transition-colors text-xs"
            >
              <div className="flex items-center gap-2 truncate">
                <span className="p-1 rounded bg-purple-600 text-white font-bold text-[9px] uppercase tracking-wide">
                  Play
                </span>
                <span className="font-semibold text-purple-900 truncate" title={att.file_name}>
                  {att.file_name}
                </span>
                {att.size_bytes && (
                  <span className="text-purple-600/70 text-[11px]">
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
        <div className="flex flex-col gap-1.5">
          {documents.map((att) => (
            <div
              key={att.attachment_id}
              onClick={() => handleDownload(att)}
              className="flex items-center justify-between p-2 rounded-lg bg-emerald-50/60 border border-emerald-200/80 hover:bg-emerald-50 cursor-pointer transition-colors text-xs"
            >
              <div className="flex items-center gap-2 truncate">
                <span className="p-1 rounded bg-emerald-600 text-white font-bold text-[9px] uppercase tracking-wide">
                  DOC
                </span>
                <span className="font-semibold text-emerald-950 truncate" title={att.file_name}>
                  {att.file_name}
                </span>
                {att.size_bytes && (
                  <span className="text-emerald-700/70 text-[11px]">
                    ({formatSize(att.size_bytes)})
                  </span>
                )}
              </div>
              <span className="text-emerald-700 font-bold text-xs hover:underline flex items-center gap-1">
                Download
                <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                </svg>
              </span>
            </div>
          ))}
        </div>
      )}

      {/* Lightbox Modal for Photo Preview */}
      {selectedImage && (
        <div
          className="fixed inset-0 z-50 bg-black/80 backdrop-blur-xs flex items-center justify-center p-4 animate-fadeIn"
          onClick={() => setSelectedImage(null)}
        >
          <div
            className="relative max-w-4xl max-h-[90vh] bg-slate-900 rounded-2xl overflow-hidden shadow-2xl flex flex-col"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between p-3 bg-slate-950 text-white text-xs">
              <span className="font-semibold truncate max-w-md">{selectedImage.file_name}</span>
              <div className="flex items-center gap-3">
                <button
                  type="button"
                  onClick={() => handleDownload(selectedImage)}
                  className="text-slate-300 hover:text-white font-semibold underline text-xs"
                >
                  Download
                </button>
                <button
                  type="button"
                  onClick={() => setSelectedImage(null)}
                  className="text-white hover:text-red-400 font-bold text-lg leading-none"
                >
                  ✕
                </button>
              </div>
            </div>
            <div className="p-2 flex items-center justify-center bg-black">
              <img
                src={getMediaUrl(selectedImage)}
                alt={selectedImage.file_name}
                className="max-h-[80vh] w-auto object-contain rounded"
              />
            </div>
          </div>
        </div>
      )}

      {/* Video Player Modal */}
      {selectedVideo && (
        <div
          className="fixed inset-0 z-50 bg-black/85 backdrop-blur-xs flex items-center justify-center p-4 animate-fadeIn"
          onClick={() => setSelectedVideo(null)}
        >
          <div
            className="relative max-w-3xl w-full bg-slate-950 rounded-2xl overflow-hidden shadow-2xl flex flex-col"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between p-3 bg-slate-900 text-white text-xs">
              <span className="font-semibold truncate max-w-md">{selectedVideo.file_name}</span>
              <button
                type="button"
                onClick={() => setSelectedVideo(null)}
                className="text-white hover:text-red-400 font-bold text-lg leading-none"
              >
                ✕
              </button>
            </div>
            <div className="p-2 bg-black flex items-center justify-center">
              <video
                controls
                autoPlay
                className="w-full max-h-[75vh] rounded"
                src={getMediaUrl(selectedVideo)}
              >
                Your browser does not support HTML5 video.
              </video>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
