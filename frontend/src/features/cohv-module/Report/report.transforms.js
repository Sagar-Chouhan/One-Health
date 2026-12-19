function formatDate(value) {
  if (!value) return '—';
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return '—';
  return `${date.getDate()} ${['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][date.getMonth()]} ${date.getFullYear()}`;
}

export function normalizeReferrals(response) {
  const streams = { HUMAN: 'Human', ANIMAL: 'Animal', ENVIRONMENT: 'Environment', FOREST: 'Forest' };
  return (response?.data || []).map((row) => ({
    id: row.referral_id || row.referral_code,
    referral_id: row.referral_id,
    referral_code: row.referral_code,
    volunteer_name: row.volunteer_name || '—',
    stream: streams[row.referral_stream] || row.referral_stream || '—',
    facility: row.referral_facility_name || '—',
    event_date: formatDate(row.event_date),
    referred_date: formatDate(row.referral_date),
    village: row.village_name || '—',
    status: row.is_followed_up ? 'FOLLOWED UP' : 'AWAITING FOLLOW-UP',
    is_followed_up: Boolean(row.is_followed_up),
    attachments: row.attachments || [],
  }));
}

export function normalizeDataQualityItems(rows = []) {
  return rows.map((row) => ({
    id: `${row.record_type}-${row.record_id}`,
    record_type: row.record_type,
    record_id: row.record_id,
    event_code: row.record_code,
    event_type: row.type_label || row.record_type,
    issue: row.summary || 'Pending supervisor review',
    status: row.verification_status,
  }));
}
