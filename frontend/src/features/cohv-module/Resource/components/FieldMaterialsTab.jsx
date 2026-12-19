import React, { useState } from "react";
import ResourceManagerPanel from "./ResourceManagerPanel.jsx";
import ManualPreviewModal from "./ManualPreviewModal.jsx";

export default function FieldMaterialsTab({
  resources,
  onAddResource,
  onDeleteResource,
  isAdmin = true,
}) {
  const [previewManual, setPreviewManual] = useState(null);

  return (
    <div className="block animate-fadeIn">
      {/* Hero with Tailwind matching prototype .train-hero */}
      <div className="bg-gradient-to-r from-[#1f2a44] to-[#26456e] text-white rounded-2xl p-5 md:p-6 mb-3.5 shadow-xs">
        <h2 className="text-lg md:text-xl font-extrabold text-white">
          User manuals
        </h2>
        <p className="text-xs md:text-sm text-white/90 mt-1.5 max-w-2xl leading-relaxed">
          Two manuals: one for the portal dashboard and one for the COHV mobile app. Each is a single PDF with step-by-step guidance and labeled screenshots for every screen.
        </p>
      </div>

      {/* Admin management strip & panel */}
      <ResourceManagerPanel
        resources={resources}
        onAddResource={onAddResource}
        onDeleteResource={onDeleteResource}
        isAdmin={isAdmin}
      />

      {/* Manual Cards with Tailwind */}
      {resources.map((item) => (
        <div
          key={item.id}
          className="grid grid-cols-1 md:grid-cols-[148px_1fr_auto] gap-5 bg-white border border-[#e2dad5] hover:border-slate-300 rounded-2xl p-5 md:p-6 mb-3.5 items-center shadow-xs hover:shadow-sm transition-all text-center md:text-left"
        >
          {/* Document Thumbnail */}
          <div className="w-[150px] h-[190px] rounded-xl bg-gradient-to-br from-[#fce9de] via-[#eee9f5] to-[#e0ecf6] border border-[#b85c78]/35 flex flex-col items-center justify-center text-[#1f2a44] font-extrabold text-xs tracking-wider shadow-sm mx-auto">
            {item.type === "mobile" ? (
              <svg
                className="w-11 h-11 mb-2.5 stroke-[#1f2a44]"
                viewBox="0 0 24 24"
                fill="none"
                strokeWidth="1.6"
                strokeLinecap="round"
                strokeLinejoin="round"
              >
                <rect x="6" y="2" width="12" height="20" rx="2.5" />
                <line x1="10.5" y1="18.5" x2="13.5" y2="18.5" />
              </svg>
            ) : (
              <svg
                className="w-11 h-11 mb-2.5 stroke-[#1f2a44]"
                viewBox="0 0 24 24"
                fill="none"
                strokeWidth="1.6"
                strokeLinecap="round"
                strokeLinejoin="round"
              >
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z" />
                <polyline points="14 2 14 8 20 8" />
                <line x1="9" y1="13" x2="15" y2="13" />
                <line x1="9" y1="17" x2="15" y2="17" />
              </svg>
            )}
            <span>PDF · v1.0</span>
            <span className="text-slate-900 text-[11px] uppercase mt-1">
              {item.type === "mobile" ? "Mobile Manual" : "Training Manual"}
            </span>
          </div>

          {/* Document Body */}
          <div>
            <h3 className="text-lg md:text-xl font-extrabold text-slate-900 mb-1">
              {item.title}
            </h3>
            {item.subtitle && (
              <div className="text-xs text-slate-500 mb-2 tracking-wide font-medium">
                {item.subtitle}
              </div>
            )}
            <p className="text-xs md:text-sm text-slate-700 leading-relaxed max-w-3xl">
              {item.desc}
            </p>
            {item.meta && (
              <div className="mt-3 flex gap-3.5 flex-wrap justify-center md:justify-start text-xs text-slate-500">
                {item.meta.map((m, idx) => (
                  <span key={idx}>
                    {m.label} · <b className="text-slate-800 font-bold">{m.value}</b>
                  </span>
                ))}
              </div>
            )}
          </div>

          {/* Action Buttons */}
          <div className="flex flex-col gap-2.5 min-w-[170px] w-full md:w-auto">
            <a
              href={item.url || "#"}
              download={item.downloadName || `${item.title.replace(/\s+/g, "-")}.pdf`}
              className="inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl text-xs font-bold text-white bg-[#1f2a44] hover:bg-[#a04d68] shadow-xs hover:shadow-md transition-all hover:-translate-y-0.5 no-underline cursor-pointer"
              onClick={(e) => {
                if (!item.url || item.url === "#" || item.url.startsWith("/assets/docs/")) {
                  e.preventDefault();
                  setPreviewManual(item);
                }
              }}
            >
              <svg
                xmlns="http://www.w3.org/2000/svg"
                className="w-4 h-4"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                strokeWidth="2.4"
                strokeLinecap="round"
                strokeLinejoin="round"
              >
                <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
                <polyline points="7 10 12 15 17 10" />
                <line x1="12" y1="15" x2="12" y2="3" />
              </svg>
              Download PDF
            </a>

            <button
              type="button"
              className="inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl text-xs font-bold text-[#1f2a44] bg-white border border-[#e2dad5] hover:border-[#1f2a44] hover:bg-slate-50 transition-all cursor-pointer"
              onClick={() => setPreviewManual(item)}
            >
              <svg
                xmlns="http://www.w3.org/2000/svg"
                className="w-4 h-4"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                strokeWidth="2.4"
                strokeLinecap="round"
                strokeLinejoin="round"
              >
                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8Z" />
                <circle cx="12" cy="12" r="3" />
              </svg>
              Preview in new tab
            </button>
          </div>
        </div>
      ))}

      {previewManual && (
        <ManualPreviewModal
          manual={previewManual}
          onClose={() => setPreviewManual(null)}
        />
      )}
    </div>
  );
}
