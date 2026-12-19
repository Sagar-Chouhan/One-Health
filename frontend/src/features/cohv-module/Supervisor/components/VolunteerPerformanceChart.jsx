import React, {
  useEffect,
  useImperativeHandle,
  useRef,
  useState,
  useMemo,
  useCallback,
} from "react";
import { echarts } from "../../../../lib/charts.js";
import { Icon } from "../../../../lib/icons.jsx";

/**
 * 6 Chart Categories with corresponding distinct color palette matching reference UI
 * Stacking Order:
 * - attended (innermost, closest to Y-axis)
 * - imparted
 * - awareness
 * - samples
 * - referrals
 * - events (outermost, rightmost segment)
 */
export const CHART_CATEGORIES = [
  {
    key: "attended",
    dataKey: "Trainings Attended",
    label: "Trainings attended",
    color: "#D8AD44", // Warm gold / amber
    bgColor: "#FAF4E4",
    stackOrder: 1,
  },
  {
    key: "imparted",
    dataKey: "Trainings Imparted",
    label: "Trainings imparted",
    color: "#8B7EB6", // Soft purple
    bgColor: "#F3F1F8",
    stackOrder: 2,
  },
  {
    key: "awareness",
    dataKey: "Awareness",
    label: "Awareness",
    color: "#C78368", // Warm terracotta / peach
    bgColor: "#FBF3EF",
    stackOrder: 3,
  },
  {
    key: "samples",
    dataKey: "Sample Support",
    label: "Sample support",
    color: "#6FA189", // Sage green
    bgColor: "#EEF5F1",
    stackOrder: 4,
  },
  {
    key: "referrals",
    dataKey: "Referrals",
    label: "Referrals",
    color: "#B85C78", // Rose / mauve
    bgColor: "#F7EEF2",
    stackOrder: 5,
  },
  {
    key: "events",
    dataKey: "Events",
    label: "Events",
    color: "#5C8FBE", // Soft steel blue
    bgColor: "#E9F1F8",
    stackOrder: 6,
  },
];

// Display order for the bottom interactive legend
export const LEGEND_ITEMS = [
  { key: "events", label: "Events", color: "#5C8FBE" },
  { key: "referrals", label: "Referrals", color: "#B85C78" },
  { key: "samples", label: "Sample support", color: "#6FA189" },
  { key: "awareness", label: "Awareness", color: "#C78368" },
  { key: "imparted", label: "Trainings imparted", color: "#8B7EC4" },
  { key: "attended", label: "Trainings attended", color: "#D8AD44" },
];

/**
 * Robust Data Transformation Function:
 * Transforms raw API volunteer responses into chart-ready stacked records.
 *
 * Safe handling:
 * - null, undefined, or missing values default to 0
 * - Works with nested .activity, .metrics, or flat properties
 * - Filters by volunteer, designation, district, and search query
 * - Sorts descending by total active score
 *
 * @param {Array} rawVolunteers - Array of volunteer objects from API
 * @param {Object} options - Filter & configuration options
 * @returns {Array} Formatted array with name, category keys, raw numbers, and total
 */
export function mapVolunteersToChartData(rawVolunteers = [], options = {}) {
  if (!Array.isArray(rawVolunteers)) return [];

  const {
    selectedVolunteerId = "all",
    selectedDesignation = "all",
    selectedDistrict = "all",
    searchQuery = "",
    shownMetrics = null,
  } = options;

  const safeNum = (val) => {
    const num = Number(val);
    return Number.isFinite(num) && num >= 0 ? num : 0;
  };

  // 1. Safe extraction and normalization
  let records = rawVolunteers
    .map((vol) => {
      if (!vol) return null;

      const id = String(vol.id || vol.volunteer_id || vol.uuid || "").trim();
      const name = String(vol.name || vol.volunteer_name || vol.fullName || "Volunteer").trim();
      const designation = String(vol.designation || vol.role || "").trim();
      const district = String(vol.district || vol.district_name || "").trim();
      const village = String(vol.village || vol.panchayat || "").trim();

      // Safely access metrics regardless of API nesting schema
      const act = vol.activity || vol.metrics || vol.stats || vol;

      const events = safeNum(act.events ?? act.Events ?? act.total_events);
      const referrals = safeNum(act.referrals ?? act.Referrals ?? act.referral_count);
      const samples = safeNum(act.samples ?? act.Samples ?? act.sample_support ?? act["Sample Support"]);
      const awareness = safeNum(act.awareness ?? act.Awareness ?? act.awareness_activities);
      const imparted = safeNum(act.imparted ?? act.trainings_imparted ?? act["Trainings Imparted"]);
      const attended = safeNum(act.attended ?? act.trainings_attended ?? act["Trainings Attended"]);

      // Calculate total based on active metrics filter
      const total =
        (shownMetrics ? (shownMetrics.events !== false ? events : 0) : events) +
        (shownMetrics ? (shownMetrics.referrals !== false ? referrals : 0) : referrals) +
        (shownMetrics ? (shownMetrics.samples !== false ? samples : 0) : samples) +
        (shownMetrics ? (shownMetrics.awareness !== false ? awareness : 0) : awareness) +
        (shownMetrics ? (shownMetrics.imparted !== false ? imparted : 0) : imparted) +
        (shownMetrics ? (shownMetrics.attended !== false ? attended : 0) : attended);

      return {
        id,
        name,
        designation,
        district,
        village,
        Events: events,
        Referrals: referrals,
        "Sample Support": samples,
        Awareness: awareness,
        "Trainings Imparted": imparted,
        "Trainings Attended": attended,
        // Short-key map for easy programmatic access
        raw: {
          events,
          referrals,
          samples,
          awareness,
          imparted,
          attended,
        },
        total,
      };
    })
    .filter(Boolean);

  // 2. Filter by selected volunteer (support single ID, comma-separated, or array)
  if (selectedVolunteerId && selectedVolunteerId !== "all") {
    const selectedSet = Array.isArray(selectedVolunteerId)
      ? new Set(selectedVolunteerId.map(String))
      : new Set([String(selectedVolunteerId)]);

    records = records.filter(
      (v) => selectedSet.has(v.id) || selectedSet.has(v.name)
    );
  }

  // 3. Filter by designation
  if (selectedDesignation && selectedDesignation !== "all") {
    records = records.filter(
      (v) => v.designation.toLowerCase() === selectedDesignation.toLowerCase()
    );
  }

  // 4. Filter by district
  if (selectedDistrict && selectedDistrict !== "all") {
    records = records.filter(
      (v) => v.district.toLowerCase() === selectedDistrict.toLowerCase()
    );
  }

  // 5. Search query filter
  if (searchQuery && searchQuery.trim()) {
    const q = searchQuery.trim().toLowerCase();
    records = records.filter(
      (v) =>
        v.name.toLowerCase().includes(q) ||
        v.designation.toLowerCase().includes(q) ||
        v.village.toLowerCase().includes(q)
    );
  }

  // 6. Sort descending by total active score
  records.sort((a, b) => b.total - a.total);

  return records;
}

function escapeTooltip(value) {
  return String(value ?? "").replace(/[&<>"']/g, (character) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[character]);
}

const VolunteerPerformanceChart = React.forwardRef(function VolunteerPerformanceChart(
  {
    volunteers = [],
    shownMetrics = {
      events: true,
      referrals: true,
      samples: true,
      awareness: true,
      imparted: true,
      attended: true,
    },
    onToggleMetric,
    selectedVolunteer = "all",
    onSelectVolunteer,
    selectedDesignation = "all",
    selectedDistrict = "all",
    isLoading = false,
    error = null,
    onRetry = null,
    entityLabel = "Volunteer",
    detectOutliers = true,
  },
  ref
) {
  const chartEl = useRef(null);
  const chartInstance = useRef(null);

  // Option to hide extreme test/outlier account completely from chart
  const [hideOutlier, setHideOutlier] = useState(false);

  // Internal filter state (falls back gracefully if not controlled from parent)
  const [internalVolunteerId, setInternalVolunteerId] = useState("all");
  const activeVolunteerId = onSelectVolunteer ? selectedVolunteer : internalVolunteerId;

  const handleVolunteerChange = (id) => {
    if (onSelectVolunteer) {
      onSelectVolunteer(id);
    } else {
      setInternalVolunteerId(id);
    }
  };

  // Expose exportImage method for parent toolbar / screenshot download
  useImperativeHandle(ref, () => ({
    exportImage: (filename = "volunteer-performance-chart.png") => {
      if (!chartInstance.current) return;
      const url = chartInstance.current.getDataURL({
        type: "png",
        pixelRatio: 2,
        backgroundColor: "#ffffff",
      });
      const link = document.createElement("a");
      link.href = url;
      link.download = filename;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    },
    getChartInstance: () => chartInstance.current,
  }));

  // Map API data dynamically into expected chart structure
  const rawChartData = useMemo(() => {
    return mapVolunteersToChartData(volunteers, {
      selectedVolunteerId: activeVolunteerId,
      selectedDesignation,
      selectedDistrict,
      shownMetrics,
    });
  }, [volunteers, activeVolunteerId, selectedDesignation, selectedDistrict, shownMetrics]);

  // Detect extreme outlier (e.g. Madhav Test = 291 while second highest = 15)
  const outlierInfo = useMemo(() => {
    if (!detectOutliers || !rawChartData || rawChartData.length < 2) return null;
    const sorted = [...rawChartData].sort((a, b) => b.total - a.total);
    const top = sorted[0]?.total || 0;
    const second = sorted[1]?.total || 0;
    if (top >= 25 && top >= second * 2) {
      // Suggest a clean scale cap just above the second highest
      const target = Math.max(10, Math.ceil(second * 1.35));
      const cleanMax = target <= 15 ? Math.ceil(target / 3) * 3 : Math.ceil(target / 5) * 5;
      return {
        outlierName: sorted[0].name,
        topTotal: top,
        secondTotal: second,
        suggestedMax: cleanMax,
      };
    }
    return null;
  }, [rawChartData, detectOutliers]);

  // Chart data with optional outlier suppression
  const chartData = useMemo(() => {
    if (hideOutlier && outlierInfo) {
      return rawChartData.filter((d) => d.name !== outlierInfo.outlierName);
    }
    return rawChartData;
  }, [rawChartData, hideOutlier, outlierInfo]);

  // Unique designations for filter options
  const availableDesignations = useMemo(() => {
    const set = new Set();
    (volunteers || []).forEach((v) => {
      if (v?.designation) set.add(v.designation);
    });
    return Array.from(set);
  }, [volunteers]);

  // Active categories based on shownMetrics toggle
  const activeCategories = useMemo(() => {
    return CHART_CATEGORIES.filter((cat) => shownMetrics[cat.key] !== false);
  }, [shownMetrics]);

  // Categories (Y-Axis names)
  const categories = useMemo(() => chartData.map((d) => d.name), [chartData]);

  // Dynamic X-Axis max and step calculation adapted cleanly with auto-balanced scale
  const { xMax, xInterval } = useMemo(() => {
    if (outlierInfo && !hideOutlier) {
      const top = outlierInfo.suggestedMax;
      let interval = 5;
      if (top <= 10) interval = 2;
      else if (top <= 15) interval = 3;
      else if (top <= 30) interval = 5;
      else interval = 10;
      return { xMax: top, xInterval: interval };
    }

    const highestTotal = chartData.reduce((max, d) => Math.max(max, d.total), 0);
    const highest = Math.max(0, Number(highestTotal) || 0);

    if (highest <= 0) return { xMax: 4, xInterval: 1 };
    if (highest <= 3) return { xMax: 4, xInterval: 1 };
    if (highest <= 5) return { xMax: 5, xInterval: 1 };
    if (highest <= 8) return { xMax: 8, xInterval: 2 };
    if (highest <= 10) return { xMax: 10, xInterval: 2 };
    if (highest <= 15) return { xMax: 15, xInterval: 3 };
    if (highest <= 20) return { xMax: 20, xInterval: 4 };
    if (highest <= 30) return { xMax: Math.ceil(highest / 5) * 5, xInterval: 5 };
    if (highest <= 50) {
      const top = Math.ceil(highest / 10) * 10;
      return { xMax: top, xInterval: top <= 30 ? 5 : 10 };
    }
    if (highest <= 100) {
      const top = Math.ceil(highest / 20) * 20;
      return { xMax: top, xInterval: 20 };
    }
    const top = Math.ceil(highest / 50) * 50;
    return { xMax: top, xInterval: Math.max(10, Math.ceil(top / 5)) };
  }, [chartData, outlierInfo, hideOutlier]);

  // Compact responsive height matching the map (max 420px) with vertical scroll
  const canvasHeight = useMemo(() => {
    if (chartData.length <= 1) return "200px";
    if (chartData.length <= 3) return "260px";
    if (chartData.length <= 5) return "320px";
    return "420px";
  }, [chartData.length]);

  // Render & update ECharts canvas
  useEffect(() => {
    if (!chartEl.current || isLoading || error || chartData.length === 0) {
      if (chartInstance.current) {
        chartInstance.current.dispose();
        chartInstance.current = null;
      }
      return;
    }

    if (!chartInstance.current) {
      chartInstance.current = echarts.init(chartEl.current, null, {
        renderer: "canvas",
      });
    }

    const chart = chartInstance.current;

    const isScrollable = chartData.length > 7;
    const visibleCount = 7;

    // Construct stacked series with layout='vertical' (horizontal bars)
    const series = activeCategories.map((cat) => {
      const dataValues = chartData.map((row) => {
        const rawVal = row.raw[cat.key] || 0;
        if (outlierInfo && !hideOutlier && row.total > xMax) {
          // Outlier visually caps at 100% width while keeping exact proportions
          return row.total > 0 ? Math.round((rawVal / row.total) * xMax * 100) / 100 : 0;
        }
        return rawVal;
      });

      return {
        name: cat.label,
        type: "bar",
        stack: "total", // Same stackId so all categories stack horizontally
        barWidth:
          chartData.length === 1
            ? 32
            : chartData.length <= 4
            ? 24
            : 18,
        itemStyle: {
          color: cat.color,
          borderRadius: 0,
        },
        // IMPORTANT: No inside labels to prevent overlapping text in small segments
        label: {
          show: false,
        },
        emphasis: {
          focus: "series",
          itemStyle: {
            shadowBlur: 4,
            shadowColor: "rgba(0,0,0,0.2)",
          },
        },
        data: dataValues,
      };
    });

    // Append invisible total summary series to display the grand total number at the end of each bar
    series.push({
      name: "Total",
      type: "bar",
      stack: "total",
      data: chartData.map(() => 0),
      tooltip: { show: false },
      label: {
        show: true,
        position: "right",
        distance: 8,
        formatter: (params) => {
          const row = chartData[params.dataIndex];
          if (!row) return "";
          if (outlierInfo && !hideOutlier && row.total > xMax) {
            return `${row.total} (⚡ Outlier)`;
          }
          return row.total > 0 ? `${row.total}` : "0";
        },
        color: "#0f172a",
        fontWeight: 700,
        fontSize: 11,
        fontFamily: "'Inter', sans-serif",
      },
    });

    const option = {
      animationDuration: 350,
      backgroundColor: "#ffffff",
      tooltip: {
        trigger: "axis",
        axisPointer: {
          type: "shadow",
          shadowStyle: {
            color: "rgba(100, 116, 139, 0.08)",
          },
        },
        confine: true,
        position: function (point, params, dom, rect, size) {
          const [x, y] = point;
          const [viewWidth, viewHeight] = size.viewSize;
          const [boxWidth, boxHeight] = size.contentSize;
          let posX = x + 16;
          if (posX + boxWidth > viewWidth - 12) {
            posX = x - boxWidth - 16;
          }
          let posY = y - boxHeight / 2;
          if (posY < 8) posY = 8;
          if (posY + boxHeight > viewHeight - 8) {
            posY = viewHeight - boxHeight - 8;
          }
          return [posX, posY];
        },
        backgroundColor: "#ffffff",
        borderColor: "#cbd5e1",
        borderWidth: 1,
        padding: [10, 14],
        extraCssText:
          "box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.15), 0 8px 10px -6px rgba(15, 23, 42, 0.1); border-radius: 8px; font-family: 'Inter', sans-serif; min-width: 220px; z-index: 1000;",
        formatter: (params) => {
          if (!params || !params.length) return "";
          const dataIndex = params[0].dataIndex;
          const row = chartData[dataIndex];
          if (!row) return "";

          // The tooltip ALWAYS displays the exact raw counts from row.raw
          const activeRows = activeCategories
            .map((cat) => ({
              label: cat.label,
              color: cat.color,
              val: row.raw[cat.key] || 0,
            }))
            .filter((item) => item.val > 0);

          return `
            <div style="font-size: 13px; font-weight: 700; color: #0f172a; margin-bottom: 2px;">
              ${escapeTooltip(row.name)}
            </div>
            <div style="font-size: 11px; color: #64748b; margin-bottom: 8px; border-bottom: 1px solid #f1f5f9; padding-bottom: 5px; display: flex; justify-content: space-between; align-items: center;">
              <span>${escapeTooltip(row.designation || entityLabel)}</span>
              <span style="font-size: 11px; font-weight: 700; background: #f8fafc; border: 1px solid #e2e8f0; color: #0f172a; padding: 1px 6px; border-radius: 4px;">Total: ${row.total}</span>
            </div>
            <div style="display: flex; flex-direction: column; gap: 4px;">
              ${
                activeRows.length > 0
                  ? activeRows
                      .map(
                        (item) => `
                <div style="display: flex; align-items: center; justify-content: space-between; gap: 14px; font-size: 11.5px; color: #334155;">
                  <div style="display: flex; align-items: center; gap: 6px;">
                    <span style="display: inline-block; width: 8px; height: 8px; border-radius: 50%; background-color: ${item.color};"></span>
                    <span>${item.label}</span>
                  </div>
                  <strong style="font-weight: 700; color: #0f172a;">${item.val}</strong>
                </div>`
                      )
                      .join("")
                  : '<span style="font-size: 11px; color: #94a3b8; font-style: italic;">No activities recorded</span>'
              }
            </div>
          `;
        },
      },
      grid: {
        top: 15,
        bottom: 35,
        left: 135, // Sufficient width for names
        right: outlierInfo && !hideOutlier ? 100 : (isScrollable ? 55 : 45),
        containLabel: false,
      },
      // Vertical scroll configuration: smooth mouse wheel & sleek slider
      dataZoom: isScrollable
        ? [
            {
              type: "inside",
              yAxisIndex: 0,
              zoomOnMouseWheel: false,
              moveOnMouseWheel: true,
              moveOnMouseMove: true,
              startValue: 0,
              endValue: visibleCount - 1,
            },
            {
              type: "slider",
              yAxisIndex: 0,
              width: 7,
              right: 6,
              top: 15,
              bottom: 35,
              startValue: 0,
              endValue: visibleCount - 1,
              fillerColor: "rgba(100, 116, 139, 0.45)",
              borderColor: "transparent",
              backgroundColor: "#f1f5f9",
              borderRadius: 4,
              handleSize: "0%",
              showDataShadow: false,
              showDetail: false,
              brushSelect: false,
            },
          ]
        : [],
      xAxis: {
        type: "value",
        name: "Total Activities",
        nameLocation: "middle",
        nameGap: 24,
        nameTextStyle: {
          color: "#64748b",
          fontSize: 10.5,
          fontWeight: 600,
          fontFamily: "Inter, sans-serif",
        },
        min: 0,
        max: Math.ceil(xMax * 1.06),
        interval: xInterval,
        minInterval: 1,
        splitLine: {
          show: true,
          lineStyle: {
            color: "#f1f5f9",
            width: 1,
          },
        },
        axisLine: {
          show: false,
        },
        axisTick: {
          show: true,
          lineStyle: { color: "#94a3b8" },
        },
        axisLabel: {
          color: "#475569",
          fontSize: 11,
          fontFamily: "Inter, sans-serif",
          hideOverlap: true,
          formatter: (val) => Math.round(val),
        },
      },
      yAxis: {
        type: "category",
        inverse: true, // Top category is busiest volunteer
        data: categories,
        axisLine: {
          show: true,
          lineStyle: { color: "#334155", width: 1.5 },
        },
        axisTick: {
          show: false,
        },
        axisLabel: {
          interval: 0,
          color: "#334155",
          fontSize: 12,
          fontWeight: 500,
          fontFamily: "Inter, sans-serif",
          margin: 12,
          overflow: "truncate",
          width: 115,
          formatter: (value) => value,
        },
      },
      series,
    };

    chart.setOption(option, true);
    chart.resize();

    let resizeObserver = null;
    if (chartEl.current && window.ResizeObserver) {
      resizeObserver = new ResizeObserver(() => {
        if (chartInstance.current) {
          chartInstance.current.resize();
        }
      });
      resizeObserver.observe(chartEl.current);
    }

    const handleResize = () => chart && chart.resize();
    window.addEventListener("resize", handleResize);

    return () => {
      if (resizeObserver) resizeObserver.disconnect();
      window.removeEventListener("resize", handleResize);
    };
  }, [chartData, categories, activeCategories, shownMetrics, xMax, xInterval, canvasHeight, isLoading, error, outlierInfo, hideOutlier, entityLabel]);

  // Clean up instance on unmount
  useEffect(() => {
    return () => {
      if (chartInstance.current) {
        chartInstance.current.dispose();
        chartInstance.current = null;
      }
    };
  }, []);

  return (
    <div
      className="sup-chart-card bg-white rounded-2xl border border-slate-200/80 shadow-xs p-5 flex flex-col justify-between transition-all"
      role="region"
      aria-label={`${entityLabel} performance chart`}
    >
      {/* Header: Title, Outlier Notification, and Volunteer Selection Dropdown */}
      <div className="sup-chart-header flex flex-wrap items-center justify-between gap-3 mb-2">
        <div className="flex flex-wrap items-center gap-2">
          <span className="ch-ttl text-sm font-bold text-slate-800">
            {entityLabel} Activity Breakdown
          </span>
          <span className="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-slate-100 text-slate-600">
            {chartData.length} {entityLabel.toLowerCase()}{chartData.length === 1 ? "" : "s"}
          </span>
          {chartData.length > 7 && (
            <span className="text-[10px] font-medium text-slate-400">
              · Scroll to see all
            </span>
          )}

          {/* Outlier Alert with quick toggle to hide/show test accounts */}
          {outlierInfo && (
            <span className="inline-flex items-center gap-1.5 text-xs bg-amber-50 text-amber-900 border border-amber-200 px-2.5 py-0.5 rounded-md ml-1">
              <span className="font-medium">
                ⚡ <b>{outlierInfo.outlierName}</b> ({outlierInfo.topTotal}) is an outlier
              </span>
              <button
                type="button"
                className="font-bold text-amber-700 underline hover:text-amber-950 cursor-pointer border-0 bg-transparent p-0"
                onClick={() => setHideOutlier((prev) => !prev)}
                title={hideOutlier ? "Show outlier in chart" : "Hide outlier from chart"}
              >
                {hideOutlier ? "Show" : "Hide"}
              </button>
            </span>
          )}
        </div>

        {/* Dynamic Volunteer Selection Dropdown */}
        <div className="flex items-center gap-2">
          <select
            className="text-xs border border-slate-200 rounded-md px-2.5 py-1.5 bg-white text-slate-700 font-medium focus:outline-none focus:ring-1 focus:ring-slate-400 cursor-pointer shadow-xs hover:border-slate-300 transition-colors"
            value={activeVolunteerId}
            onChange={(e) => handleVolunteerChange(e.target.value)}
            aria-label={`Select ${entityLabel.toLowerCase()}`}
          >
            <option value="all">All {entityLabel.toLowerCase()}s ({(volunteers || []).length})</option>
            {(volunteers || []).map((v) => (
              <option key={v.id || v.name} value={v.id || v.name}>
                {v.name}
              </option>
            ))}
          </select>

          {activeVolunteerId !== "all" && (
            <button
              type="button"
              className="text-xs text-rose-600 hover:text-rose-800 font-semibold px-2 py-1 rounded bg-rose-50 hover:bg-rose-100 transition-colors cursor-pointer border-0"
              onClick={() => handleVolunteerChange("all")}
              title={`Show all ${entityLabel.toLowerCase()}s`}
            >
              Reset
            </button>
          )}
        </div>
      </div>

      {/* ECharts owns this node's children. Keep React's status views in separate nodes. */}
      <div className="flex flex-col flex-none">
        <div
          ref={chartEl}
          className="sup-chart-canvas w-full flex-none"
          style={{
            display: isLoading || error || chartData.length === 0 ? "none" : undefined,
            height: canvasHeight,
            minHeight: canvasHeight,
          }}
        />
      {isLoading ? (
        <div className="flex flex-col items-center justify-center p-8 text-center min-h-[300px]">
          <div className="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#5C8FBE] animate-spin mb-3" />
          <p className="text-xs text-slate-600 font-medium">Loading {entityLabel.toLowerCase()} activity breakdown…</p>
        </div>
      ) : error ? (
        <div className="flex flex-col items-center justify-center p-8 text-center min-h-[300px]">
          <div className="w-10 h-10 rounded-full bg-red-50 text-red-600 flex items-center justify-center mb-2">
            <Icon name="alert" className="w-5 h-5" />
          </div>
          <p className="text-xs text-red-700 font-semibold mb-3">{error}</p>
          {onRetry && (
            <button
              type="button"
              className="text-xs px-3 py-1.5 rounded-md bg-red-600 hover:bg-red-700 text-white font-medium transition-colors cursor-pointer border-0"
              onClick={onRetry}
            >
              Retry
            </button>
          )}
        </div>
      ) : chartData.length === 0 ? (
        <div className="flex flex-col items-center justify-center p-8 text-center min-h-[300px]">
          <div className="w-12 h-12 rounded-full bg-slate-100 text-slate-400 flex items-center justify-center mb-3">
            <Icon name="info" className="w-6 h-6" />
          </div>
          <h4 className="text-sm font-bold text-slate-800 mb-1">No Activity Data Found</h4>
          <p className="text-xs text-slate-500 max-w-xs mb-3">
            No {entityLabel.toLowerCase()} records match the selected filter criteria.
          </p>
          <button
            type="button"
            className="text-xs px-3 py-1.5 rounded-md bg-slate-900 text-white font-semibold hover:bg-slate-800 transition-colors cursor-pointer border-0 shadow-xs"
            onClick={() => handleVolunteerChange("all")}
          >
            Show all {entityLabel.toLowerCase()}s
          </button>
        </div>
      ) : null}
      </div>

      {/* Legend matching reference UI with circular color dots */}
      <div
        className="flex flex-wrap items-center justify-center gap-x-5 gap-y-2 pt-3 border-t border-slate-100 mt-auto"
        role="group"
        aria-label="Chart series legend"
      >
        {LEGEND_ITEMS.map((item) => {
          const isOn = shownMetrics[item.key] !== false;
          return (
            <button
              type="button"
              key={item.key}
              className={`inline-flex items-center gap-2 text-xs font-medium cursor-pointer transition-all border-0 bg-transparent p-0 ${
                isOn ? "text-slate-700 hover:text-slate-900" : "text-slate-400 opacity-50 line-through"
              }`}
              onClick={() => onToggleMetric && onToggleMetric(item.key)}
              title={isOn ? `Click to hide ${item.label}` : `Click to show ${item.label}`}
            >
              <span
                className="w-2.5 h-2.5 rounded-full shrink-0 transition-transform"
                style={{
                  backgroundColor: isOn ? item.color : "#cbd5e1",
                  boxShadow: isOn ? `0 1px 3px ${item.color}40` : "none",
                }}
                aria-hidden="true"
              />
              <span>{item.label}</span>
            </button>
          );
        })}
      </div>
    </div>
  );
});

export default React.memo(VolunteerPerformanceChart);
