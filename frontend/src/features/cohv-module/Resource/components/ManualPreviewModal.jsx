import React, { useState } from "react";

export default function ManualPreviewModal({ manual, onClose }) {
  const [currentPage, setCurrentPage] = useState(1);
  const totalPages = manual?.meta?.find((m) => m.label === "Length")?.value?.includes("28")
    ? 28
    : 16;

  if (!manual) return null;

  return (
    <div
      className="fixed inset-0 bg-slate-950/65 backdrop-blur-xs z-50 flex items-center justify-center p-4 animate-fadeIn"
      onClick={onClose}
    >
      <div
        className="bg-white rounded-2xl w-full max-w-3xl max-h-[90vh] overflow-y-auto shadow-2xl flex flex-col"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <div className="p-4.5 md:p-6 border-b border-[#e2dad5] flex items-center justify-between">
          <div>
            <h3 className="text-base md:text-lg font-extrabold text-slate-900 m-0">
              {manual.title}
            </h3>
            <span className="text-xs text-slate-500 font-medium">
              {manual.subtitle}
            </span>
          </div>
          <button
            type="button"
            className="bg-transparent border-0 text-slate-400 hover:text-slate-900 text-2xl leading-none cursor-pointer p-1"
            onClick={onClose}
            aria-label="Close Preview"
          >
            ×
          </button>
        </div>

        {/* Document Simulation */}
        <div className="p-4.5 md:p-6 flex flex-col">
          <div className="bg-slate-100 border border-[#e2dad5] rounded-xl p-5 md:p-8 min-h-[380px] flex flex-col items-center justify-center">
            <div className="bg-white rounded-lg shadow-md w-full max-w-lg p-6 md:p-8 text-left border border-slate-200">
              <span className="text-[10px] font-extrabold tracking-wider uppercase text-[#b85c78] block">
                Government of India · One Health Mission
              </span>
              <h2 className="text-lg md:text-xl font-extrabold text-[#1f2a44] mt-1 mb-1">
                {manual.title}
              </h2>
              <p className="text-xs text-slate-500 mb-3">
                Version 1.0 · Integrated Disease Surveillance &amp; Field Operations
              </p>

              <hr className="border-[#efe9e5] my-3" />

              <h4 className="text-sm font-bold text-slate-900 mt-2">
                {currentPage === 1
                  ? "Module Overview & Architecture"
                  : currentPage === 2
                  ? "Standard Operating Procedures"
                  : `Chapter ${currentPage}: Field Verification & Protocol`}
              </h4>

              <p className="text-xs md:text-sm text-slate-600 leading-relaxed mt-2">
                {currentPage === 1
                  ? manual.desc
                  : "This module outlines mandatory data capture guidelines, cross-pillar alert escalation workflows, geo-tagging validation, and offline synchronisation protocols."}
              </p>

              <div className="mt-4">
                <b className="text-xs font-bold text-slate-800">Document Outline:</b>
                <ol className="list-decimal pl-5 text-xs text-slate-600 mt-1 space-y-1">
                  <li>System Introduction &amp; Role-Based Access Control</li>
                  <li>Live Surveillance Tabs (Human, Animal, Environmental, Lab)</li>
                  <li>Early Warning Triggers &amp; Cross-Pillar Spillover Alerts</li>
                  <li>Offline Data Sync &amp; Geo-Tagging Standards</li>
                  <li>Reporting, Verification, and Administrative Approvals</li>
                </ol>
              </div>

              <div className="mt-5 flex items-center justify-between text-[11px] text-slate-400 border-t border-[#efe9e5] pt-3">
                <span>Confidential · Internal Portal Manual</span>
                <span>
                  Page {currentPage} of {totalPages}
                </span>
              </div>
            </div>
          </div>
        </div>

        {/* Footer controls */}
        <div className="p-4 md:p-5 border-t border-[#e2dad5] flex justify-between items-center bg-slate-50 rounded-b-2xl flex-wrap gap-3">
          <div className="flex gap-2 items-center">
            <button
              type="button"
              className="px-3.5 py-1.5 rounded-lg border border-[#e2dad5] text-xs font-bold text-slate-700 bg-white hover:bg-slate-50 disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
              disabled={currentPage <= 1}
              onClick={() => setCurrentPage((p) => Math.max(1, p - 1))}
            >
              Previous
            </button>
            <span className="text-xs text-slate-600 font-medium">
              {currentPage} / {totalPages}
            </span>
            <button
              type="button"
              className="px-3.5 py-1.5 rounded-lg border border-[#e2dad5] text-xs font-bold text-slate-700 bg-white hover:bg-slate-50 disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
              disabled={currentPage >= totalPages}
              onClick={() => setCurrentPage((p) => Math.min(totalPages, p + 1))}
            >
              Next
            </button>
          </div>

          <div className="flex gap-2">
            <button
              type="button"
              className="px-4 py-1.5 rounded-lg border border-[#e2dad5] text-xs font-bold text-slate-700 bg-white hover:bg-slate-50 cursor-pointer"
              onClick={onClose}
            >
              Close
            </button>
            <a
              href={manual.url || "#"}
              download={manual.downloadName || "One-Health-Manual.pdf"}
              className="px-4.5 py-1.5 rounded-lg bg-[#b85c78] hover:bg-[#a04d68] text-white text-xs font-bold cursor-pointer border-0 shadow-xs no-underline inline-flex items-center"
              onClick={(e) => {
                if (!manual.url || manual.url.startsWith("/assets/docs/")) {
                  e.preventDefault();
                  window.print();
                }
              }}
            >
              Download PDF
            </a>
          </div>
        </div>
      </div>
    </div>
  );
}
