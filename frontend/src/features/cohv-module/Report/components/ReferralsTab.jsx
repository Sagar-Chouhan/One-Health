import React, { useState } from "react";
import RecordDetailsModal from "../../../../components/common/RecordDetailsModal.jsx";

export default function ReferralsTab({ referrals, onMarkDone }) {
  const [selectedRecord, setSelectedRecord] = useState(null);

  return (
    <section className="rep-tab-panel" aria-label="Referral tracking & follow-up">
      <div className="flex items-center justify-between mb-3">
        <h2 className="rep-section-title m-0">Referral tracking &amp; follow-up</h2>
      </div>

      <div className="card rep-table-card">
        <div className="rep-table-wrap">
          <table className="rep-table">
            <thead>
              <tr>
                <th>REFERRAL</th>
                <th>VOLUNTEER</th>
                <th>STREAM</th>
                <th>FACILITY</th>
                <th>EVENT → REFERRED</th>
                <th>VILLAGE</th>
                <th>ATTACHMENTS</th>
                <th>FOLLOW-UP</th>
              </tr>
            </thead>
            <tbody>
              {referrals && referrals.length > 0 ? (
                referrals.map((r) => {
                  const isAwaiting = r.status === "AWAITING FOLLOW-UP";
                  return (
                    <tr key={r.id || r.referral_code}>
                      <td className="rep-cell-code">{r.referral_code}</td>
                      <td className="rep-cell-vol">
                        <b>{r.volunteer_name}</b>
                      </td>
                      <td className="rep-cell-stream">{r.stream}</td>
                      <td className="rep-cell-facility">{r.facility}</td>
                      <td className="rep-cell-dates">
                        {r.event_date} → {r.referred_date}
                      </td>
                      <td className="rep-cell-village">{r.village}</td>
                      <td className="rep-cell-attachments">
                        {r.attachments && r.attachments.length > 0 ? (
                          <button
                            type="button"
                            onClick={() => setSelectedRecord(r)}
                            className="inline-flex items-center gap-1 px-2 py-1 rounded bg-slate-100 hover:bg-teal-50 hover:text-teal-800 text-[11px] font-semibold text-slate-700 transition-colors border border-slate-200 cursor-pointer"
                          >
                            <svg className="w-3.5 h-3.5 text-teal-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13" />
                            </svg>
                            {r.attachments.length} file{r.attachments.length > 1 ? "s" : ""}
                          </button>
                        ) : (
                          <span className="text-[11px] text-slate-400 italic">None</span>
                        )}
                      </td>
                      <td className="rep-cell-action">
                        <div className="rep-status-group">
                          <span
                            className={`rep-tag ${
                              isAwaiting ? "tag-awaiting" : "tag-followed"
                            }`}
                          >
                            {r.status}
                          </span>
                          {isAwaiting && (
                            <button
                              type="button"
                              className="rep-btn-mark-done"
                              onClick={() => onMarkDone(r)}
                            >
                              Mark done
                            </button>
                          )}
                        </div>
                      </td>
                    </tr>
                  );
                })
              ) : (
                <tr>
                  <td colSpan={8} className="rep-empty-cell">
                    No referral records found for this period.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>


      {selectedRecord && (
        <RecordDetailsModal
          record={selectedRecord}
          onClose={() => setSelectedRecord(null)}
        />
      )}
    </section>
  );
}
