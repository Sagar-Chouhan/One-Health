const ISO_DATE_RE = /^(\d{4})-(\d{2})-(\d{2})(?:$|[T\s])/;
const ISO_EXACT_DATE_RE = /^(\d{4})-(\d{2})-(\d{2})$/;
const ISO_DATE_TIME_RE = /^(\d{4})-(\d{2})-(\d{2})([T\s])(\d{2}:\d{2})(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:?\d{2})?$/;

/**
 * Format an ISO date or timestamp string (YYYY-MM-DD...) as DD-MM-YYYY for display.
 * Uses pure string rearrangement to avoid timezone shifts.
 */
export function formatDateDMY(value, fallback = "—") {
  if (value === null || value === undefined || value === "" || value === "—") {
    return fallback;
  }
  const text = String(value).trim();
  const match = text.match(ISO_DATE_RE);
  if (!match) return text;
  const [, yyyy, mm, dd] = match;
  return `${dd}-${mm}-${yyyy}`;
}

/**
 * Format table cell values that are exact ISO dates (YYYY-MM-DD) or datetimes
 * (YYYY-MM-DD HH:MM) to DD-MM-YYYY while leaving all other text untouched.
 */
export function formatDateCell(value) {
  if (value === null || value === undefined || value === "") return value;
  const text = String(value).trim();
  const dateMatch = text.match(ISO_EXACT_DATE_RE);
  if (dateMatch) {
    const [, yyyy, mm, dd] = dateMatch;
    return `${dd}-${mm}-${yyyy}`;
  }
  const dtMatch = text.match(ISO_DATE_TIME_RE);
  if (dtMatch) {
    const [, yyyy, mm, dd, , hm] = dtMatch;
    return `${dd}-${mm}-${yyyy} ${hm}`;
  }
  return value;
}

/**
 * Format an ISO timestamp (e.g. TIMESTAMPTZ from API) in local browser time
 * as DD-MM-YYYY, HH:mm for display.
 */
export function formatDateTimeDMY(value, fallback = "—") {
  if (value === null || value === undefined || value === "" || value === "—") {
    return fallback;
  }
  const d = new Date(value);
  if (Number.isNaN(d.getTime())) return fallback;
  const dd = String(d.getDate()).padStart(2, "0");
  const mm = String(d.getMonth() + 1).padStart(2, "0");
  const yyyy = d.getFullYear();
  const hh = String(d.getHours()).padStart(2, "0");
  const min = String(d.getMinutes()).padStart(2, "0");
  return `${dd}-${mm}-${yyyy}, ${hh}:${min}`;
}
