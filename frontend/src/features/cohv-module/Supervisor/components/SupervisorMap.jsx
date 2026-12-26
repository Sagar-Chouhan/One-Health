import React, { useState, useMemo, useRef, useCallback, useEffect } from "react";
import { createPortal } from "react-dom";
import { getStateMap, getNationalMap, nationalTeamGroups, groupTeamLocations } from "@/features/cohv-module/Supervisor/data/supervisorGeography.js";
import { METRICS } from "@/features/cohv-module/Supervisor/service.js";

const CANVAS_WIDTH = 900;
const EMPTY_VOLUNTEERS = [];

// Heatmap Color Scale (Terracotta / Orange intensity)
const HEAT_COLORS = {
  zero: "#ffffff",
  low: "#ffedd5",       // 1 - 25% of max
  medLow: "#fed7aa",    // 25 - 50% of max
  medHigh: "#fb923c",   // 50 - 75% of max
  high: "#ea580c",      // 75 - 90% of max
  peak: "#c2410c"       // 90 - 100% of max
};

function getHeatmapColor(value, maxValue) {
  if (!value || value <= 0) return HEAT_COLORS.zero;
  if (!maxValue || maxValue <= 0) return HEAT_COLORS.peak;
  const ratio = value / maxValue;
  if (ratio >= 0.85) return HEAT_COLORS.peak;
  if (ratio >= 0.60) return HEAT_COLORS.high;
  if (ratio >= 0.35) return HEAT_COLORS.medHigh;
  if (ratio >= 0.15) return HEAT_COLORS.medLow;
  return HEAT_COLORS.low;
}

// Utility to extract [lng, lat] coordinate pairs from GeoJSON Polygon / MultiPolygon
function extractCoordinates(geomType, coords) {
  const points = [];
  if (!coords) return points;
  if (geomType === "Polygon") {
    coords.forEach((ring) => {
      ring.forEach((pt) => {
        if (Array.isArray(pt) && pt.length >= 2) {
          points.push([Number(pt[0]), Number(pt[1])]);
        }
      });
    });
  } else if (geomType === "MultiPolygon") {
    coords.forEach((poly) => {
      poly.forEach((ring) => {
        ring.forEach((pt) => {
          if (Array.isArray(pt) && pt.length >= 2) {
            points.push([Number(pt[0]), Number(pt[1])]);
          }
        });
      });
    });
  }
  return points;
}

function getDistrictCenter({ geometry, center }) {
  if (center || !geometry) return center;
  const rings = geometry.type === "Polygon"
    ? [geometry.coordinates[0]]
    : geometry.coordinates.map(([outer]) => outer);
  const ring = rings.reduce((largest, current) => current.length > largest.length ? current : largest, []);
  if (!ring.length) return null;
  const [longitude, latitude] = ring.reduce(([lng, lat], point) => [lng + point[0], lat + point[1]], [0, 0]);
  return [longitude / ring.length, latitude / ring.length];
}

/**
 * Loading Skeleton State for Map
 */
function SupervisorMapSkeleton({ height = 480 }) {
  return (
    <div
      className="supervisor-map-container"
      style={{
        position: "relative",
        background: "#ffffff",
        border: "1px solid #e2e8f0",
        borderRadius: "14px",
        overflow: "hidden",
        boxShadow: "0 4px 18px rgba(0, 0, 0, 0.04)",
        minHeight: "360px",
        height: typeof height === "number" ? `${height}px` : height,
        display: "flex",
        flexDirection: "column"
      }}
    >
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          padding: "12px 16px",
          borderBottom: "1px solid #f1f5f9",
          background: "#fafafa"
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
          <div style={{ width: "120px", height: "18px", borderRadius: "4px", background: "#e2e8f0" }} />
          <div style={{ width: "140px", height: "18px", borderRadius: "10px", background: "#f1f5f9" }} />
        </div>
        <div style={{ width: "160px", height: "26px", borderRadius: "6px", background: "#f1f5f9" }} />
      </div>

      <div
        style={{
          flex: 1,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          background: "#fcfcfd"
        }}
      >
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            gap: "12px",
            color: "#94a3b8"
          }}
        >
          <div
            style={{
              width: "40px",
              height: "40px",
              borderRadius: "50%",
              border: "3px solid #fed7aa",
              borderTopColor: "#ea580c",
              animation: "spin 0.8s linear infinite"
            }}
          />
          <span style={{ fontSize: "12px", fontWeight: 600 }}>Loading geographic data...</span>
        </div>
      </div>
    </div>
  );
}

/**
 * Empty / Unavailable State for Map
 */
function SupervisorMapEmptyState({ area, onRetry }) {
  return (
    <div
      className="supervisor-map-container"
      style={{
        position: "relative",
        background: "#ffffff",
        border: "1px solid #e2e8f0",
        borderRadius: "14px",
        padding: "40px 20px",
        textAlign: "center",
        boxShadow: "0 4px 18px rgba(0, 0, 0, 0.04)",
        minHeight: "360px",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        gap: "12px"
      }}
    >
      <div
        style={{
          width: "56px",
          height: "56px",
          borderRadius: "50%",
          background: "#fff7ed",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          color: "#ea580c",
          fontSize: "24px"
        }}
      >
        🗺️
      </div>
      <h3 style={{ margin: 0, fontSize: "16px", fontWeight: 700, color: "#0f172a" }}>
        No Geographic Boundaries Found
      </h3>
      <p style={{ margin: 0, fontSize: "12px", color: "#64748b", maxWidth: "340px" }}>
        Geographic data for {area || "this team"} is currently unavailable.
      </p>
      {onRetry && (
        <button
          type="button"
          onClick={onRetry}
          style={{
            marginTop: "6px",
            padding: "6px 14px",
            background: "#0f172a",
            color: "#ffffff",
            borderRadius: "6px",
            border: "none",
            fontSize: "12px",
            fontWeight: 600,
            cursor: "pointer"
          }}
        >
          Refresh
        </button>
      )}
    </div>
  );
}

export default function SupervisorMap({
  profile,
  volunteers = EMPTY_VOLUNTEERS,
  geoData = null,
  isLoading = false,
  onRetry = null
}) {
  const containerRef = useRef(null);
  const animFrameRef = useRef(null);

  const [heatMetric, setHeatMetric] = useState("records");
  const [selectedStateId, setSelectedStateId] = useState(null);
  const [selectedDistrictId, setSelectedDistrictId] = useState("");

  // Selection, Hover & Pop-up Modal State
  const [hoveredRegion, setHoveredRegion] = useState(null);
  const [tooltipPos, setTooltipPos] = useState({ x: 0, y: 0 });
  const [selectedRegion, setSelectedRegion] = useState(null);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [modalSearch, setModalSearch] = useState("");
  const [modalPage, setModalPage] = useState(0);
  const MODAL_PAGE_SIZE = 5;

  // Zoom & Pan
  const [zoom, setZoom] = useState(1);
  const [pan, setPan] = useState({ x: 0, y: 0 });
  const [isDragging, setIsDragging] = useState(false);
  const dragStartRef = useRef({ x: 0, y: 0 });

  const states = useMemo(() => groupTeamLocations(profile, volunteers, METRICS), [profile, volunteers]);
  const nationalView = profile?.national && !selectedStateId;
  const nationalState = useMemo(() => ({ id: "", name: "All states / UTs", districts: nationalTeamGroups(states) }), [states]);
  const activeState = nationalView ? nationalState : states.get(selectedStateId) || states.values().next().value;
  const districtGroups = activeState?.districts;
  const activeDistrict = districtGroups?.get(selectedDistrictId);
  const { stateOutline, districts } = useMemo(
    () => nationalView ? getNationalMap(geoData) : getStateMap(geoData, activeState, activeDistrict?.id),
    [geoData, activeState, activeDistrict?.id, nationalView],
  );

  // -------------------------------------------------------------
  // 4. PREVENT BROWSER PAGE ZOOM & SCROLL ON MAP WHEEL
  // -------------------------------------------------------------
  useEffect(() => {
    const el = containerRef.current;
    if (!el) return;

    const handleNativeWheel = (e) => {
      e.preventDefault();
      e.stopPropagation();

      const factor = e.deltaY < 0 ? 1.15 : 0.87;
      setZoom((prev) => Math.min(Math.max(prev * factor, 0.75), 4));
    };

    el.addEventListener("wheel", handleNativeWheel, { passive: false });

    return () => {
      el.removeEventListener("wheel", handleNativeWheel);
    };
  }, []);

  // Close modal on Escape key
  useEffect(() => {
    const handleKeyDown = (e) => {
      if (e.key === "Escape" && isModalOpen) {
        setIsModalOpen(false);
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [isModalOpen]);

  // Lock body scroll when modal is open so background never scrolls
  useEffect(() => {
    if (isModalOpen) {
      const orig = document.body.style.overflow;
      document.body.style.overflow = "hidden";
      return () => {
        document.body.style.overflow = orig;
      };
    }
  }, [isModalOpen]);

  const visibleGroups = activeDistrict ? [activeDistrict] : [...(districtGroups?.values() || [])];
  const totalVolunteersCount = visibleGroups.reduce((count, group) => count + group.volunteers.length, 0);
  const totalRecords = visibleGroups.reduce((count, group) => count + group.records, 0);
  const maxDistrictRecords = Math.max(0, ...visibleGroups.map((group) => group.records));
  const maxDistrictVolunteers = Math.max(0, ...visibleGroups.map((group) => group.volunteers.length));

  // Fit the map to the selected district or the selected state's outline.
  const mapProjection = useMemo(() => {
    const allPoints = districts.flatMap(({ geometry, center }) =>
      geometry ? extractCoordinates(geometry.type, geometry.coordinates) : [center]
    );
    if (stateOutline) allPoints.push(...extractCoordinates(stateOutline.type, stateOutline.coordinates));

    if (allPoints.length === 0) return null;

    let minLng = Infinity, maxLng = -Infinity, minLat = Infinity, maxLat = -Infinity;
    allPoints.forEach(([lng, lat]) => {
      if (lng < minLng) minLng = lng;
      if (lng > maxLng) maxLng = lng;
      if (lat < minLat) minLat = lat;
      if (lat > maxLat) maxLat = lat;
    });

    // Add 5% comfortable margin so the entire map is centered and fits beautifully
    const lngSpan = Math.max(maxLng - minLng, 0.08);
    const latSpan = Math.max(maxLat - minLat, 0.08);
    const padLng = lngSpan * 0.05;
    const padLat = latSpan * 0.05;

    const pMinLng = minLng - padLng;
    const pMaxLng = maxLng + padLng;
    const pMinLat = minLat - padLat;
    const pMaxLat = maxLat + padLat;

    const midLat = (pMinLat + pMaxLat) / 2;
    const cosLat = Math.cos((midLat * Math.PI) / 180) || 0.95;
    const aspect = Math.max(((pMaxLng - pMinLng) * cosLat) / (pMaxLat - pMinLat), 0.5);
    const canvasHeight = Math.round(CANVAS_WIDTH / aspect);

    function project(lng, lat) {
      const x = ((lng - pMinLng) / (pMaxLng - pMinLng)) * CANVAS_WIDTH;
      const y = ((pMaxLat - lat) / (pMaxLat - pMinLat)) * canvasHeight;
      return [x, y];
    }

    function geomToPath(geomType, coords) {
      if (!coords) return "";
      if (geomType === "Polygon") {
        return coords
          .map((ring) =>
            ring
              .map((pt, i) => {
                const [x, y] = project(pt[0], pt[1]);
                return `${i === 0 ? "M" : "L"} ${x.toFixed(1)} ${y.toFixed(1)}`;
              })
              .join(" ") + " Z"
          )
          .join(" ");
      }
      if (geomType === "MultiPolygon") {
        return coords
          .map((poly) =>
            poly
              .map((ring) =>
                ring
                  .map((pt, i) => {
                    const [x, y] = project(pt[0], pt[1]);
                    return `${i === 0 ? "M" : "L"} ${x.toFixed(1)} ${y.toFixed(1)}`;
                  })
                  .join(" ") + " Z"
              )
              .join(" ")
          )
          .join(" ");
      }
      return "";
    }

    return {
      width: CANVAS_WIDTH,
      height: canvasHeight,
      project,
      geomToPath
    };

  }, [districts, stateOutline]);

  const stateBoundaryPath = useMemo(() => {
    if (!mapProjection || !stateOutline) return "";
    return mapProjection.geomToPath(stateOutline.type, stateOutline.coordinates);
  }, [stateOutline, mapProjection]);

  const renderedDistricts = useMemo(() => {
    if (!mapProjection) return [];
    return districts.map((district) => {
      const { geometry } = district;
      const pathD = geometry ? mapProjection.geomToPath(geometry.type, geometry.coordinates) : "";
      const center = getDistrictCenter(district);
      const [cx, cy] = center ? mapProjection.project(...center) : [CANVAS_WIDTH / 2, mapProjection.height / 2];
      return { ...district, pathD, cx, cy };
    });
  }, [districts, mapProjection]);

  // Smooth mouse move handler using requestAnimationFrame
  const handleMouseMove = useCallback((e) => {
    if (!containerRef.current) return;
    const rect = containerRef.current.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    if (animFrameRef.current) cancelAnimationFrame(animFrameRef.current);
    animFrameRef.current = requestAnimationFrame(() => {
      setTooltipPos({ x, y });
    });
  }, []);

  useEffect(() => {
    return () => {
      if (animFrameRef.current) cancelAnimationFrame(animFrameRef.current);
    };
  }, []);

  const handleMouseDown = useCallback((e) => {
    if (e.button !== 0) return;
    setIsDragging(true);
    dragStartRef.current = { x: e.clientX - pan.x, y: e.clientY - pan.y };
  }, [pan]);

  const handleContainerMouseMove = useCallback((e) => {
    if (isDragging) {
      setPan({
        x: e.clientX - dragStartRef.current.x,
        y: e.clientY - dragStartRef.current.y
      });
    }
    handleMouseMove(e);
  }, [isDragging, handleMouseMove]);

  const handleMouseUp = useCallback(() => {
    setIsDragging(false);
  }, []);

  const resetView = () => {
    setZoom(1);
    setPan({ x: 0, y: 0 });
  };

  function openDistrictDetails(district) {
    setSelectedRegion(district);
    setIsModalOpen(true);
    setModalSearch("");
  }

  const selectedDistrictVolunteers = districtGroups?.get(selectedRegion?.id)?.volunteers || EMPTY_VOLUNTEERS;

  const modalAggregates = useMemo(() => {
    let totRecs = 0;
    const sums = {
      events: 0,
      referrals: 0,
      samples: 0,
      awareness: 0,
      imparted: 0,
      attended: 0
    };
    const villageSet = new Set();

    selectedDistrictVolunteers.forEach((v) => {
      const act = v.activity || {};
      sums.events += Number(act.events) || 0;
      sums.referrals += Number(act.referrals) || 0;
      sums.samples += Number(act.samples) || 0;
      sums.awareness += Number(act.awareness) || 0;
      sums.imparted += Number(act.imparted) || 0;
      sums.attended += Number(act.attended) || 0;

      const recs = Object.values(act).reduce((s, n) => s + (Number(n) || 0), 0);
      totRecs += recs;

      const vil = v.village || v.village_name || v.panchayat;
      if (vil) villageSet.add(vil);
    });

    return {
      totalRecords: totRecs,
      metricSums: sums,
      villages: Array.from(villageSet)
    };
  }, [selectedDistrictVolunteers]);

  const filteredModalVolunteers = useMemo(() => {
    if (!modalSearch.trim()) return selectedDistrictVolunteers;
    const q = modalSearch.toLowerCase().trim();
    return selectedDistrictVolunteers.filter((v) => {
      const name = (v.name || v.volunteer_name || "").toLowerCase();
      const vil = (v.village || v.village_name || v.panchayat || "").toLowerCase();
      const des = (v.designation || "").toLowerCase();
      return name.includes(q) || vil.includes(q) || des.includes(q);
    });
  }, [selectedDistrictVolunteers, modalSearch]);

  const totalModalPages = Math.ceil(filteredModalVolunteers.length / MODAL_PAGE_SIZE) || 1;

  const paginatedModalVolunteers = useMemo(() => {
    const start = modalPage * MODAL_PAGE_SIZE;
    return filteredModalVolunteers.slice(start, start + MODAL_PAGE_SIZE);
  }, [filteredModalVolunteers, modalPage]);

  // Reset page when search changes or when opening modal
  useEffect(() => {
    setModalPage(0);
  }, [modalSearch, isModalOpen]);

  // If initial data is loading, render skeleton
  if (isLoading) {
    return <SupervisorMapSkeleton height={490} />;
  }

  return (
    <div
      ref={containerRef}
      className="supervisor-map-container"
      onMouseMove={handleContainerMouseMove}
      onMouseUp={handleMouseUp}
      onMouseLeave={handleMouseUp}
      style={{
        position: "relative",
        background: "#ffffff",
        border: "1px solid #e2e8f0",
        borderRadius: "14px",
        overflow: "hidden",
        boxShadow: "0 4px 18px rgba(0, 0, 0, 0.04)",
        userSelect: "none",
        touchAction: "none",
        display: "flex",
        flexDirection: "column",
        width: "100%",
        boxSizing: "border-box"
      }}
    >
      {/* Geographic filters and totals */}
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          padding: "10px 16px",
          background: "#ffffff",
          borderBottom: "1px solid #f1f5f9",
          flexWrap: "wrap",
          gap: "10px",
          zIndex: 10,
          position: "relative"
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: "8px", flexWrap: "wrap" }}>
          <select
            className="fbtn"
            aria-label="State"
            value={activeState?.id ?? ""}
            disabled={!activeState}
            onChange={(event) => {
              setSelectedStateId(event.target.value);
              setSelectedDistrictId("");
              setHoveredRegion(null);
              resetView();
            }}
          >
            {profile?.national && <option value="">All states / UTs</option>}
            {!activeState && !profile?.national && <option value="">No state available</option>}
            {[...states.values()].map(({ id, name }) => <option key={id} value={id}>{name}</option>)}
          </select>
          {!nationalView && <select
            className="fbtn"
            aria-label="District"
            value={activeDistrict?.id || ""}
            disabled={!districtGroups?.size}
            onChange={(event) => {
              setSelectedDistrictId(event.target.value);
              setHoveredRegion(null);
              resetView();
            }}
          >
            <option value="">All districts</option>
            {[...(districtGroups?.values() || [])].map(({ id, name }) => <option key={id} value={id}>{name}</option>)}
          </select>}
          {activeDistrict?.volunteers.length > 0 && (
            <button type="button" className="fbtn" onClick={() => openDistrictDetails(activeDistrict)}>
              District details
            </button>
          )}
          <span
            style={{
              background: "#ffedd5",
              color: "#c2410c",
              fontSize: "11px",
              fontWeight: 700,
              padding: "3px 10px",
              borderRadius: "12px",
              border: "1px solid #fed7aa"
            }}
          >
            {totalRecords} Records · {totalVolunteersCount} Volunteers
          </span>
        </div>

        {/* Heatmap Metric Selector: Records vs Volunteers */}
        <div
          style={{
            display: "inline-flex",
            background: "#f8fafc",
            padding: "2px",
            borderRadius: "6px",
            border: "1px solid #e2e8f0"
          }}
        >
          <button
            type="button"
            onClick={() => setHeatMetric("records")}
            style={{
              background: heatMetric === "records" ? "#ea580c" : "transparent",
              color: heatMetric === "records" ? "#ffffff" : "#64748b",
              fontWeight: heatMetric === "records" ? 700 : 500,
              border: "none",
              borderRadius: "4px",
              padding: "4px 10px",
              fontSize: "11px",
              cursor: "pointer",
              transition: "all 0.15s ease"
            }}
          >
            By Records
          </button>
          <button
            type="button"
            onClick={() => setHeatMetric("volunteers")}
            style={{
              background: heatMetric === "volunteers" ? "#ea580c" : "transparent",
              color: heatMetric === "volunteers" ? "#ffffff" : "#64748b",
              fontWeight: heatMetric === "volunteers" ? 700 : 500,
              border: "none",
              borderRadius: "4px",
              padding: "4px 10px",
              fontSize: "11px",
              cursor: "pointer",
              transition: "all 0.15s ease"
            }}
          >
            By Volunteers
          </button>
        </div>
      </div>

      {mapProjection ? (
      <div
        style={{
          position: "relative",
          width: "100%",
          flex: "1 0 auto",
          height: "clamp(380px, 48vh, 490px)",
          minHeight: "360px",
          background: "#ffffff",
          cursor: isDragging ? "grabbing" : "grab",
          overflow: "hidden"
        }}
        onMouseDown={handleMouseDown}
      >
        <svg
          viewBox={`0 0 ${mapProjection.width} ${mapProjection.height}`}
          preserveAspectRatio="xMidYMid meet"
          style={{
            width: "100%",
            height: "100%",
            display: "block",
            transform: `translate(${pan.x}px, ${pan.y}px) scale(${zoom})`,
            transformOrigin: "center center",
            transition: isDragging ? "none" : "transform 0.12s ease-out"
          }}
        >
          {/* State outline */}
          {stateBoundaryPath && (
            <path
              d={stateBoundaryPath}
              fill="#f8fafc"
              stroke="#cbd5e1"
              strokeWidth={1.5}
              strokeDasharray="4 2"
              pointerEvents="none"
            />
          )}

          {/* District heatmap */}
          <g id="district-heatmap">
            {renderedDistricts.map((b) => {
              const group = districtGroups?.get(b.id);
              const data = { records: group?.records || 0, volunteersCount: group?.volunteers.length || 0 };
              const metricValue = heatMetric === "records" ? data.records : data.volunteersCount;
              const maxValue = heatMetric === "records" ? maxDistrictRecords : maxDistrictVolunteers;

              const fillColor = getHeatmapColor(metricValue, maxValue);
              const hasData = data.volunteersCount > 0;
              const isHovered = hoveredRegion?.id === b.id;

              const strokeColor = hasData ? "#9a3412" : "#94a3b8";
              const strokeWidth = hasData ? 1.8 : 0.8;

              return (
                <g
                  key={b.id}
                  role={hasData ? "button" : undefined}
                  tabIndex={hasData ? 0 : undefined}
                  aria-label={hasData ? `${b.name}, ${data.volunteersCount} assigned volunteers` : undefined}
                  onMouseEnter={() => setHoveredRegion({ ...b, ...data })}
                  onMouseLeave={() => setHoveredRegion(null)}
                  onClick={hasData ? () => openDistrictDetails(b) : undefined}
                  onKeyDown={hasData ? (event) => {
                    if (event.key === "Enter" || event.key === " ") {
                      event.preventDefault();
                      openDistrictDetails(b);
                    }
                  } : undefined}
                  style={{ cursor: hasData ? "pointer" : "default" }}
                >
                  {b.pathD ? (
                    <path
                      d={b.pathD}
                      fill={isHovered ? (hasData ? "#9a3412" : "#e2e8f0") : fillColor}
                      stroke={strokeColor}
                      strokeWidth={strokeWidth}
                      strokeLinejoin="round"
                      strokeLinecap="round"
                      style={{ transition: "fill 0.15s ease" }}
                    />
                  ) : (
                    <circle
                      cx={b.cx}
                      cy={b.cy}
                      r={hasData ? "28" : "22"}
                      fill={fillColor}
                      stroke={strokeColor}
                      strokeWidth={hasData ? "1.8" : "1"}
                      strokeDasharray={hasData ? "none" : "3 3"}
                    />
                  )}

                  {(hasData || activeDistrict?.id === b.id) && (
                  <g transform={`translate(${b.cx}, ${b.cy})`} pointerEvents="none">
                    <text
                      textAnchor="middle"
                      y={hasData ? "-2" : "3"}
                      style={{
                        fontSize: hasData ? "12px" : "10px",
                        fontWeight: hasData ? 800 : 600,
                        fill: hasData ? "#0f172a" : "#334155",
                        paintOrder: "stroke fill",
                        stroke: "#ffffff",
                        strokeWidth: "2.5px",
                        strokeLinejoin: "round",
                        fontFamily: "sans-serif"
                      }}
                    >
                      {b.name}
                    </text>

                    {hasData && (
                      <text
                        textAnchor="middle"
                        y="12"
                        style={{
                          fontSize: "9.5px",
                          fontWeight: 700,
                          fill: "#c2410c",
                          paintOrder: "stroke fill",
                          stroke: "#ffffff",
                          strokeWidth: "2px",
                          fontFamily: "sans-serif"
                        }}
                      >
                        {data.records} recs ({data.volunteersCount} COHVs)
                      </text>
                    )}
                  </g>
                  )}
                </g>
              );
            })}
          </g>
        </svg>

        {/* Floating Zoom Controls */}
        <div
          style={{
            position: "absolute",
            top: "12px",
            right: "12px",
            display: "flex",
            flexDirection: "column",
            gap: "5px",
            zIndex: 20
          }}
        >
          <button
            type="button"
            title="Zoom In"
            onClick={() => setZoom((z) => Math.min(z * 1.25, 4))}
            style={{
              width: "30px",
              height: "30px",
              background: "#ffffff",
              border: "1px solid #cbd5e1",
              borderRadius: "6px",
              fontSize: "16px",
              fontWeight: 700,
              color: "#334155",
              cursor: "pointer",
              boxShadow: "0 2px 5px rgba(0,0,0,0.06)",
              display: "flex",
              alignItems: "center",
              justifyContent: "center"
            }}
          >
            +
          </button>
          <button
            type="button"
            title="Zoom Out"
            onClick={() => setZoom((z) => Math.max(z * 0.8, 0.75))}
            style={{
              width: "30px",
              height: "30px",
              background: "#ffffff",
              border: "1px solid #cbd5e1",
              borderRadius: "6px",
              fontSize: "16px",
              fontWeight: 700,
              color: "#334155",
              cursor: "pointer",
              boxShadow: "0 2px 5px rgba(0,0,0,0.06)",
              display: "flex",
              alignItems: "center",
              justifyContent: "center"
            }}
          >
            −
          </button>
          <button
            type="button"
            title="Reset View"
            onClick={resetView}
            style={{
              width: "30px",
              height: "30px",
              background: "#ffffff",
              border: "1px solid #cbd5e1",
              borderRadius: "6px",
              fontSize: "13px",
              fontWeight: 700,
              color: "#334155",
              cursor: "pointer",
              boxShadow: "0 2px 5px rgba(0,0,0,0.06)",
              display: "flex",
              alignItems: "center",
              justifyContent: "center"
            }}
          >
            ⟲
          </button>
        </div>

        {/* Clean Hover Tooltip with Dynamic Data */}
        {hoveredRegion && (
          <div
            style={{
              position: "absolute",
              left: `${tooltipPos.x + 14}px`,
              top: `${tooltipPos.y + 14}px`,
              background: "#0f172a",
              color: "#ffffff",
              padding: "7px 11px",
              borderRadius: "7px",
              fontSize: "11px",
              pointerEvents: "none",
              zIndex: 30,
              boxShadow: "0 4px 14px rgba(0,0,0,0.22)",
              whiteSpace: "nowrap"
            }}
          >
            <div style={{ fontWeight: 700, fontSize: "12px", color: "#f8fafc" }}>
              {hoveredRegion.name}
            </div>
            <div style={{ color: "#94a3b8", fontSize: "10px" }}>
              {hoveredRegion.state}
            </div>
            {hoveredRegion.volunteersCount > 0 ? (
              <>
                <div style={{ color: "#4ade80", fontSize: "10.5px", marginTop: "3px", fontWeight: 700 }}>
                  ● {hoveredRegion.volunteersCount} mapped COHVs · {hoveredRegion.records} Records
                </div>
                <div style={{ color: "#fdba74", fontSize: "9.5px", marginTop: "2px", fontWeight: 600 }}>
                  Click to open full details pop-up
                </div>
              </>
            ) : (
              <div style={{ color: "#94a3b8", fontSize: "10px", marginTop: "2px" }}>
                0 Volunteers · 0 Records
              </div>
            )}
          </div>
        )}
      </div>
      ) : <SupervisorMapEmptyState area={activeDistrict?.name || activeState?.name} onRetry={onRetry} />}

      {mapProjection && (
        <div
          role="group"
          aria-label="Heatmap legend"
          style={{
            borderTop: "1px solid #e2e8f0",
            padding: "8px 12px",
            display: "flex",
            flexWrap: "wrap",
            alignItems: "center",
            gap: "6px 10px",
            fontSize: "11px",
            fontWeight: 600,
            color: "#475569",
          }}
        >
          <span style={{ color: "#0f172a" }}>
            Heatmap ({heatMetric === "records" ? "Records" : "Volunteers"})
          </span>
          <span style={{ display: "inline-flex", alignItems: "center", gap: "3px" }}>
            <span aria-hidden="true" style={{ width: "14px", height: "10px", background: HEAT_COLORS.zero, border: "1px solid #cbd5e1", borderRadius: "1px" }} />
            0
          </span>
          <span aria-hidden="true" style={{ display: "inline-flex", gap: "2px" }}>
            {[HEAT_COLORS.low, HEAT_COLORS.medLow, HEAT_COLORS.medHigh, HEAT_COLORS.high, HEAT_COLORS.peak].map((color) => (
              <span key={color} style={{ width: "14px", height: "10px", background: color, borderRadius: "1px" }} />
            ))}
          </span>
          <span style={{ color: "#c2410c" }}>
            High ({heatMetric === "records" ? maxDistrictRecords : maxDistrictVolunteers})
          </span>
        </div>
      )}

      {/* District details */}
      {isModalOpen && typeof document !== "undefined" && createPortal(
        <div
          role="dialog"
          aria-modal="true"
          aria-labelledby="district-map-details-title"
          onClick={(e) => {
            if (e.target === e.currentTarget) setIsModalOpen(false);
          }}
          onWheel={(e) => {
            e.stopPropagation();
          }}
          style={{
            position: "fixed",
            inset: 0,
            zIndex: 99999,
            background: "rgba(15, 23, 42, 0.65)",
            backdropFilter: "blur(5px)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            padding: "20px"
          }}
        >
          <div
            style={{
              background: "#ffffff",
              borderRadius: "16px",
              width: "min(960px, 96vw)",
              maxHeight: "88vh",
              display: "flex",
              flexDirection: "column",
              boxShadow: "0 25px 60px -15px rgba(15, 23, 42, 0.4)",
              overflow: "hidden",
              border: "1px solid #e2e8f0",
              animation: "fadeIn 0.15s ease-out"
            }}
          >
            {/* Pop-up Header */}
            <div
              style={{
                padding: "16px 22px",
                borderBottom: "1px solid #f1f5f9",
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                background: "#fff7ed"
              }}
            >
              <div>
                <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
                  <span
                    style={{
                      background: "#ea580c",
                      color: "#ffffff",
                      fontSize: "10px",
                      fontWeight: 800,
                      padding: "2px 8px",
                      borderRadius: "6px",
                      textTransform: "uppercase",
                      letterSpacing: "0.05em"
                    }}
                  >
                    Heatmap Detail
                  </span>
                  <span style={{ fontSize: "11px", color: "#9a3412", fontWeight: 700 }}>
                    {selectedRegion?.state}
                  </span>
                </div>
                <h3
                  id="district-map-details-title"
                  style={{
                    margin: "4px 0 0 0",
                    fontSize: "18px",
                    fontWeight: 800,
                    color: "#0f172a"
                  }}
                >
                  {selectedRegion?.name} · Performance Breakdown
                </h3>
              </div>

              <button
                type="button"
                onClick={() => setIsModalOpen(false)}
                title="Close"
                style={{
                  background: "#ffffff",
                  border: "1px solid #fed7aa",
                  width: "34px",
                  height: "34px",
                  borderRadius: "8px",
                  fontSize: "16px",
                  fontWeight: 700,
                  color: "#ea580c",
                  cursor: "pointer",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  transition: "background 0.15s ease"
                }}
              >
                ✕
              </button>
            </div>

            {/* Quick KPI Stat Cards */}
            <div
              style={{
                padding: "14px 22px",
                display: "grid",
                gridTemplateColumns: "repeat(auto-fit, minmax(180px, 1fr))",
                gap: "12px",
                background: "#fafafa",
                borderBottom: "1px solid #f1f5f9"
              }}
            >
              <div
                style={{
                  background: "#ffffff",
                  border: "1px solid #fed7aa",
                  borderRadius: "10px",
                  padding: "10px 14px"
                }}
              >
                <div style={{ fontSize: "11px", fontWeight: 600, color: "#9a3412" }}>
                  Total Records
                </div>
                <div style={{ fontSize: "20px", fontWeight: 800, color: "#ea580c" }}>
                  {modalAggregates.totalRecords}
                </div>
              </div>

              <div
                style={{
                  background: "#ffffff",
                  border: "1px solid #bbf7d0",
                  borderRadius: "10px",
                  padding: "10px 14px"
                }}
              >
                <div style={{ fontSize: "11px", fontWeight: 600, color: "#166534" }}>
                  Active Volunteers
                </div>
                <div style={{ fontSize: "20px", fontWeight: 800, color: "#16a34a" }}>
                  {selectedDistrictVolunteers.length}
                </div>
              </div>

              <div
                style={{
                  background: "#ffffff",
                  border: "1px solid #bfdbfe",
                  borderRadius: "10px",
                  padding: "10px 14px"
                }}
              >
                <div style={{ fontSize: "11px", fontWeight: 600, color: "#1e40af" }}>
                  Villages / Panchayats
                </div>
                <div style={{ fontSize: "20px", fontWeight: 800, color: "#2563eb" }}>
                  {modalAggregates.villages.length}
                </div>
              </div>

              <div
                style={{
                  background: "#ffffff",
                  border: "1px solid #e9d5ff",
                  borderRadius: "10px",
                  padding: "10px 14px"
                }}
              >
                <div style={{ fontSize: "11px", fontWeight: 600, color: "#6b21a8" }}>
                  Avg Records / Vol
                </div>
                <div style={{ fontSize: "20px", fontWeight: 800, color: "#9333ea" }}>
                  {(
                    modalAggregates.totalRecords /
                    (selectedDistrictVolunteers.length || 1)
                  ).toFixed(1)}
                </div>
              </div>
            </div>

            {/* Activity Metrics Badges */}
            <div
              style={{
                padding: "10px 22px",
                background: "#ffffff",
                borderBottom: "1px solid #f1f5f9",
                display: "flex",
                alignItems: "center",
                flexWrap: "wrap",
                gap: "8px"
              }}
            >
              <span style={{ fontSize: "11px", fontWeight: 700, color: "#475569", marginRight: "4px" }}>
                Activities:
              </span>
              <span style={{ background: "#e0f2fe", color: "#0369a1", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
                Events: {modalAggregates.metricSums.events}
              </span>
              <span style={{ background: "#fce7f3", color: "#9d174d", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
                Referrals: {modalAggregates.metricSums.referrals}
              </span>
              <span style={{ background: "#dcfce7", color: "#15803d", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
                Sample Support: {modalAggregates.metricSums.samples}
              </span>
              <span style={{ background: "#ffedd5", color: "#c2410c", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
                Awareness: {modalAggregates.metricSums.awareness}
              </span>
              <span style={{ background: "#f3e8ff", color: "#7e22ce", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
                Trainings Imparted: {modalAggregates.metricSums.imparted}
              </span>
              <span style={{ background: "#fef9c3", color: "#854d0e", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
                Trainings Attended: {modalAggregates.metricSums.attended}
              </span>
            </div>

            {/* Search Input */}
            <div style={{ padding: "10px 22px", borderBottom: "1px solid #f1f5f9" }}>
              <input
                type="text"
                placeholder="Search volunteer by name, village, or role..."
                value={modalSearch}
                onChange={(e) => setModalSearch(e.target.value)}
                style={{
                  width: "100%",
                  padding: "8px 12px",
                  borderRadius: "8px",
                  border: "1px solid #cbd5e1",
                  fontSize: "12px",
                  outline: "none"
                }}
              />
            </div>

            {/* Volunteer Table (Scroll Off, Paginated) */}
            <div
              style={{
                overflow: "hidden",
                padding: "0 22px"
              }}
            >
              <table
                style={{
                  width: "100%",
                  borderCollapse: "separate",
                  borderSpacing: 0,
                  fontSize: "12px"
                }}
              >
                <thead>
                  <tr style={{ background: "#ffffff" }}>
                    <th style={{ padding: "10px 8px", textAlign: "left", color: "#64748b", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
                      Volunteer
                    </th>
                    <th style={{ padding: "10px 8px", textAlign: "left", color: "#64748b", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
                      Village
                    </th>
                    <th style={{ padding: "10px 8px", textAlign: "left", color: "#64748b", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
                      Pillar
                    </th>
                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#5B8BB8", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
                      Events
                    </th>
                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#B85C78", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
                      Referrals
                    </th>
                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#7FA88C", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
                      Samples
                    </th>
                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#D18F6F", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
                      Awareness
                    </th>
                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#8B7EC4", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
                      Trainings
                    </th>
                    <th style={{ padding: "10px 8px", textAlign: "right", color: "#0f172a", fontWeight: 800, borderBottom: "1px solid #e2e8f0" }}>
                      Total
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {paginatedModalVolunteers.length > 0 ? (
                    paginatedModalVolunteers.map((vol, idx) => {
                      const act = vol.activity || {};
                      const recs = Object.values(act).reduce((sum, n) => sum + (Number(n) || 0), 0);
                      const trainingsTotal = (Number(act.imparted) || 0) + (Number(act.attended) || 0);

                      return (
                        <tr
                          key={vol.id || idx}
                          style={{
                            background: idx % 2 === 0 ? "#ffffff" : "#f8fafc",
                            transition: "background 0.12s ease"
                          }}
                        >
                          <td style={{ padding: "10px 8px", borderBottom: "1px solid #f1f5f9" }}>
                            <div style={{ fontWeight: 700, color: "#0f172a" }}>
                              {vol.name || vol.volunteer_name}
                            </div>
                            {vol.designation && (
                              <div style={{ fontSize: "10.5px", color: "#64748b" }}>
                                {vol.designation}
                              </div>
                            )}
                          </td>
                          <td style={{ padding: "10px 8px", borderBottom: "1px solid #f1f5f9", color: "#334155" }}>
                            {vol.village || vol.village_name || vol.panchayat || "—"}
                          </td>
                          <td style={{ padding: "10px 8px", borderBottom: "1px solid #f1f5f9" }}>
                            <span
                              style={{
                                background: "#f1f5f9",
                                color: "#475569",
                                fontSize: "10px",
                                fontWeight: 600,
                                padding: "2px 6px",
                                borderRadius: "4px"
                              }}
                            >
                              {vol.pillarLabel || vol.pillar || "General"}
                            </span>
                          </td>
                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
                            {act.events || 0}
                          </td>
                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
                            {act.referrals || 0}
                          </td>
                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
                            {act.samples || 0}
                          </td>
                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
                            {act.awareness || 0}
                          </td>
                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
                            {trainingsTotal}
                          </td>
                          <td style={{ padding: "10px 8px", textAlign: "right", borderBottom: "1px solid #f1f5f9" }}>
                            <span
                              style={{
                                background: "#ffedd5",
                                color: "#c2410c",
                                fontWeight: 800,
                                fontSize: "12px",
                                padding: "2px 8px",
                                borderRadius: "6px"
                              }}
                            >
                              {recs}
                            </span>
                          </td>
                        </tr>
                      );
                    })
                  ) : (
                    <tr>
                      <td colSpan={9} style={{ textAlign: "center", padding: "24px", color: "#94a3b8" }}>
                        No volunteers found matching &quot;{modalSearch}&quot;
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>

            {/* Modal Footer (Controls & Scroll-Free Pagination) */}
            <div
              style={{
                padding: "10px 22px",
                borderTop: "1px solid #f1f5f9",
                background: "#f8fafc",
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                flexWrap: "wrap",
                gap: "10px"
              }}
            >
              <div style={{ fontSize: "11px", color: "#64748b" }}>
                Showing{" "}
                <b>
                  {filteredModalVolunteers.length > 0
                    ? modalPage * MODAL_PAGE_SIZE + 1
                    : 0}
                </b>
                –
                <b>
                  {Math.min(
                    (modalPage + 1) * MODAL_PAGE_SIZE,
                    filteredModalVolunteers.length
                  )}
                </b>{" "}
                of <b>{filteredModalVolunteers.length}</b> volunteers
              </div>

              <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
                {totalModalPages > 1 && (
                  <div style={{ display: "flex", alignItems: "center", gap: "6px" }}>
                    <button
                      type="button"
                      disabled={modalPage === 0}
                      onClick={() => setModalPage((p) => Math.max(0, p - 1))}
                      style={{
                        padding: "5px 10px",
                        fontSize: "11px",
                        fontWeight: 600,
                        border: "1px solid #cbd5e1",
                        borderRadius: "6px",
                        background: modalPage === 0 ? "#f1f5f9" : "#ffffff",
                        color: modalPage === 0 ? "#94a3b8" : "#334155",
                        cursor: modalPage === 0 ? "not-allowed" : "pointer"
                      }}
                    >
                      ← Prev
                    </button>
                    <span style={{ fontSize: "11px", fontWeight: 700, color: "#475569" }}>
                      Page {modalPage + 1} of {totalModalPages}
                    </span>
                    <button
                      type="button"
                      disabled={modalPage >= totalModalPages - 1}
                      onClick={() => setModalPage((p) => Math.min(totalModalPages - 1, p + 1))}
                      style={{
                        padding: "5px 10px",
                        fontSize: "11px",
                        fontWeight: 600,
                        border: "1px solid #cbd5e1",
                        borderRadius: "6px",
                        background: modalPage >= totalModalPages - 1 ? "#f1f5f9" : "#ffffff",
                        color: modalPage >= totalModalPages - 1 ? "#94a3b8" : "#334155",
                        cursor: modalPage >= totalModalPages - 1 ? "not-allowed" : "pointer"
                      }}
                    >
                      Next →
                    </button>
                  </div>
                )}

                <button
                  type="button"
                  onClick={() => setIsModalOpen(false)}
                  style={{
                    padding: "6px 18px",
                    background: "#0f172a",
                    color: "#ffffff",
                    border: "none",
                    borderRadius: "6px",
                    fontSize: "12px",
                    fontWeight: 600,
                    cursor: "pointer"
                  }}
                >
                  Close
                </button>
              </div>
            </div>
          </div>
        </div>,
        document.body
      )}
    </div>
  );
}
