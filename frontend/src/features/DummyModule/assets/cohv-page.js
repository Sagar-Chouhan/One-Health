/* SETU — COHV Supervisor & Volunteer Dashboard controller.
   Scoped & locked by OH_USER (National Admin, Department, State Nodal, District Nodal, Block Nodal). */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  function fmt(n) { return Number(n).toLocaleString('en-IN'); }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;'); }
  function opt(list) { return list.map(function (o) { return '<option value="' + esc(o[0]) + '">' + o[1] + '</option>'; }).join(''); }

  var D = window.OH_COHV;
  var ME = window.OH_USER || {};
  var STNAME = { tn: 'Tamil Nadu', tg: 'Telangana' };
  var FONT = "Inter, -apple-system, 'Segoe UI', Roboto, sans-serif";

  if (ME.scopeLabel) {
    $('#cohv-title').innerHTML = 'COHV Supervisor &amp; Volunteer Dashboard · ' + esc(ME.scopeLabel) + ' <span class="hi">समुदाय-आधारित निगरानी डैशबोर्ड</span>';
  }

  /* Role locks */
  var LOCK_ST = ME.state && STNAME[ME.state] ? ME.state : '';
  var LOCK_DIST = LOCK_ST && ME.district ? ME.district : '';
  var LOCK_BLOCK = LOCK_DIST && ME.block ? ME.block : '';
  var LOCK_DEPT = ME.dept && D.DEPT_MAP[ME.dept] ? D.DEPT_MAP[ME.dept] : '';

  /* Build unique district/block lists from COHV supervisors */
  var DISTS = { tn: [], tg: [] }, BLOCKS = {};
  D.SUPERVISORS.forEach(function (s) {
    if (DISTS[s.state].indexOf(s.district) < 0) DISTS[s.state].push(s.district);
    BLOCKS[s.district] = BLOCKS[s.district] || [];
    if (BLOCKS[s.district].indexOf(s.block) < 0) BLOCKS[s.district].push(s.block);
  });
  Object.keys(DISTS).forEach(function (k) { DISTS[k].sort(); });
  Object.keys(BLOCKS).forEach(function (k) { BLOCKS[k].sort(); });

  /* Filter bar */
  var FIELDS = [
    { k: 'state', label: 'State' },
    { k: 'dist',  label: 'District' },
    { k: 'block', label: 'Block / Mandal' },
    { k: 'dept',  label: 'Department' },
    { k: 'form',  label: 'Form Type' }
  ];
  $('#fgrid').classList.remove('wide');
  $('#fgrid').style.setProperty('--fc', FIELDS.length);
  $('#fgrid').innerHTML = FIELDS.map(function (f) {
    return '<label class="fl"><span>' + f.label + '</span><select id="f-' + f.k + '"></select></label>';
  }).join('') + '<div class="fbtns"><button class="b pri" type="submit"><svg class="i"><use href="#i-search"/></svg>Search</button>' +
    '<button class="b sec" type="button" id="reset"><svg class="i"><use href="#i-reset"/></svg>Reset</button></div>';

  var EL = {}, DEF = {
    state: LOCK_ST || 'all',
    dist: LOCK_DIST || 'all',
    block: LOCK_BLOCK || 'all',
    dept: LOCK_DEPT || 'all',
    form: 'all'
  };
  var F = Object.assign({}, DEF);
  FIELDS.forEach(function (f) { EL[f.k] = $('#f-' + f.k); });

  EL.state.innerHTML = opt([['all', 'All states'], ['tn', 'Tamil Nadu'], ['tg', 'Telangana']]);
  EL.dept.innerHTML = opt([['all', 'All 6 departments']].concat(D.DEPTS.map(function (x) { return [x.id, x.name]; })));
  EL.form.innerHTML = opt([['all', 'All 6 forms']].concat(D.FORMS.map(function (x) { return [x.id, x.name]; })));

  if (LOCK_ST) { EL.state.disabled = true; EL.state.title = 'Locked to ' + STNAME[LOCK_ST]; }
  if (LOCK_DEPT) { EL.dept.disabled = true; EL.dept.title = 'Locked to ' + D.deptName(LOCK_DEPT); }

  function fillDistricts(keep) {
    var s = EL.state.value, list = s === 'all' ? [] : (DISTS[s] || []).slice();
    if (LOCK_DIST && list.indexOf(LOCK_DIST) < 0) list.push(LOCK_DIST);
    EL.dist.innerHTML = opt([['all', 'All districts']].concat(list.map(function (d) { return [d, d]; })));
    EL.dist.disabled = s === 'all' || !!LOCK_DIST;
    EL.dist.value = LOCK_DIST || (keep && EL.dist.querySelector('option[value="' + keep + '"]') ? keep : 'all');
    fillBlocks();
  }
  function fillBlocks(keep) {
    var d = EL.dist.value, list = d === 'all' ? [] : (BLOCKS[d] || []).slice();
    if (LOCK_BLOCK && list.indexOf(LOCK_BLOCK) < 0) list.push(LOCK_BLOCK);
    EL.block.innerHTML = opt([['all', d === 'all' ? 'All blocks / mandals' : (EL.state.value === 'tg' ? 'All mandals' : 'All blocks')]].concat(list.map(function (b) { return [b, b]; })));
    EL.block.disabled = d === 'all' || !!LOCK_BLOCK;
    EL.block.value = LOCK_BLOCK || (keep && EL.block.querySelector('option[value="' + keep + '"]') ? keep : 'all');
  }
  function readForm() { var v = {}; FIELDS.forEach(function (f) { v[f.k] = EL[f.k].value; }); return v; }
  function writeForm(v) { EL.state.value = v.state; fillDistricts(v.dist); fillBlocks(v.block); EL.dept.value = v.dept; EL.form.value = v.form; }

  EL.state.addEventListener('change', function () { fillDistricts(); });
  EL.dist.addEventListener('change', function () { fillBlocks(); });
  $('#fform').addEventListener('submit', function (e) { e.preventDefault(); F = readForm(); draw(); });
  $('#reset').addEventListener('click', function () { writeForm(DEF); F = readForm(); draw(); });
  $('#sup-search').addEventListener('input', function () { drawTable(filteredSups()); });

  function filteredSups() {
    return D.SUPERVISORS.filter(function (s) {
      return (F.state === 'all' || s.state === F.state) &&
             (F.dist === 'all' || s.district === F.dist) &&
             (F.block === 'all' || s.block === F.block) &&
             (F.dept === 'all' || s.dept === F.dept);
    });
  }
  function formCount(v) {
    if (F.form !== 'all') return v.forms[F.form] || 0;
    return v.total;
  }

  var CH = {};
  function ec(id) {
    var el = $('#' + id);
    if (!CH[id]) CH[id] = echarts.init(el);
    else CH[id].resize();
    return CH[id];
  }

  var EXPANDED = {};
  function drawTable(sups) {
    var q = ($('#sup-search').value || '').trim().toLowerCase();
    var list = sups.filter(function (s) {
      if (!q) return true;
      var hay = (s.name + ' ' + s.role + ' ' + s.district + ' ' + s.block + ' ' + D.deptName(s.dept) + ' ' +
        s.volunteers.map(function (v) { return v.name; }).join(' ')).toLowerCase();
      return hay.indexOf(q) >= 0;
    });
    $('#tbl-count').textContent = list.length + ' supervisor' + (list.length === 1 ? '' : 's');
    var deptMap = {}; D.DEPTS.forEach(function (x) { deptMap[x.id] = x; });

    $('#sup-rows').innerHTML = list.map(function (s) {
      var dp = deptMap[s.dept] || { name: s.dept, color: '#64748b' };
      var filled = s.volunteers.reduce(function (a, v) { return a + formCount(v); }, 0);
      var open = !!EXPANDED[s.id];
      var row = '<tr>' +
        '<td><b>' + esc(s.name) + '</b><br><small style="color:var(--ink-600)">' + esc(s.role) + ' · ' + s.id + '</small></td>' +
        '<td><span class="cohv-pill" style="--c:' + dp.color + '"><i></i>' + esc(dp.short) + '</span></td>' +
        '<td>' + esc(s.block) + ', ' + esc(s.district) + '<br><small style="color:var(--ink-600)">' + STNAME[s.state] + '</small></td>' +
        '<td class="cohv-num"><b>' + fmt(s.volunteers.length) + '</b></td>' +
        '<td class="cohv-num"><b>' + fmt(filled) + '</b></td>' +
        '<td><button type="button" class="cohv-btn" data-sup="' + s.id + '">' + (open ? 'Hide volunteers' : 'View volunteers') + '</button></td>' +
        '</tr>';
      if (!open) return row;
      var sub = '<tr class="cohv-subrow"><td colspan="6"><table class="cohv-subtbl"><thead><tr>' +
        '<th>Volunteer</th><th>Status</th><th>Last Submission</th>' +
        D.FORMS.map(function (fm) { return '<th class="cohv-num">' + esc(fm.short) + '</th>'; }).join('') +
        '<th class="cohv-num">Total</th></tr></thead><tbody>' +
        s.volunteers.map(function (v) {
          return '<tr><td><b>' + esc(v.name) + '</b> <small style="color:var(--ink-500)">(' + v.id + ')</small></td>' +
            '<td>' + (v.active ? 'Active' : 'Inactive') + '</td>' +
            '<td>' + esc(v.lastAt) + '</td>' +
            D.FORMS.map(function (fm) { return '<td class="cohv-num">' + fmt(v.forms[fm.id]) + '</td>'; }).join('') +
            '<td class="cohv-num"><b>' + fmt(v.total) + '</b></td></tr>';
        }).join('') +
        '</tbody></table></td></tr>';
      return row + sub;
    }).join('') || '<tr><td colspan="6" style="text-align:center;padding:24px;color:var(--ink-600)">No supervisors match these filters.</td></tr>';

    [].forEach.call(document.querySelectorAll('[data-sup]'), function (b) {
      b.addEventListener('click', function () {
        var id = b.getAttribute('data-sup');
        EXPANDED[id] = !EXPANDED[id];
        drawTable(filteredSups());
      });
    });
  }

  function draw() {
    var sups = filteredSups();
    var vols = []; sups.forEach(function (s) { vols = vols.concat(s.volunteers); });
    var activeVols = vols.filter(function (v) { return v.active; }).length;
    var totalForms = vols.reduce(function (a, v) { return a + formCount(v); }, 0);
    var totalEvents = vols.reduce(function (a, v) { return a + v.forms.event; }, 0);
    var totalRefs = vols.reduce(function (a, v) { return a + v.forms.referral; }, 0);

    var place = F.block !== 'all' ? F.block + ', ' + F.dist : F.dist !== 'all' ? F.dist + ' district' : F.state === 'all' ? 'Tamil Nadu and Telangana' : STNAME[F.state];
    var dLabel = F.dept === 'all' ? 'all 6 COHV departments' : D.deptName(F.dept);
    var fLabel = F.form === 'all' ? 'all 6 reporting forms' : D.formName(F.form);
    $('#showing').innerHTML = 'Showing <b>' + esc(place) + '</b> · <b>' + esc(dLabel) + '</b> · <b>' + esc(fLabel) + '</b>';

    var kpis = [
      { icon: 'users',     label: 'COHV Supervisors',       v: fmt(sups.length),      sub: 'Across selected scope' },
      { icon: 'usercheck', label: 'Assigned Volunteers',    v: fmt(vols.length),      sub: fmt(activeVols) + ' active this month' },
      { icon: 'file',      label: 'Total Forms Filled',     v: fmt(totalForms),       sub: F.form === 'all' ? 'All 6 form types' : D.formName(F.form) },
      { icon: 'alert',     label: 'Event Reports & Referrals', v: fmt(totalEvents + totalRefs), sub: fmt(totalEvents) + ' events · ' + fmt(totalRefs) + ' referrals' },
      { icon: 'pulse',     label: 'Avg. Reports / Volunteer', v: vols.length ? (totalForms / vols.length).toFixed(1) : '0', sub: 'Submissions per volunteer' }
    ];
    $('#kpis').innerHTML = kpis.map(function (k) {
      return '<div class="kpi"><div class="kh"><span class="kico"><svg class="i"><use href="#i-' + k.icon + '"/></svg></span><span>' + k.label + '</span></div>' +
        '<div class="kv">' + k.v + '</div><div class="ks">' + k.sub + '</div></div>';
    }).join('');

    /* Chart 1: Reports by 6 Form Types */
    var fTotals = D.FORMS.map(function (fm) {
      var sum = F.form !== 'all' && F.form !== fm.id ? 0 : vols.reduce(function (a, v) { return a + v.forms[fm.id]; }, 0);
      return { name: fm.short, value: sum, itemStyle: { color: fm.color, borderRadius: [0, 4, 4, 0] } };
    });
    ec('chart-forms').setOption({
      tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
      grid: { left: 130, right: 24, top: 12, bottom: 24 },
      xAxis: { type: 'value', splitLine: { lineStyle: { color: '#eef1f5' } } },
      yAxis: { type: 'category', inverse: true, data: fTotals.map(function (x) { return x.name; }), axisLine: { show: false }, axisTick: { show: false } },
      series: [{ type: 'bar', barWidth: 18, data: fTotals, label: { show: true, position: 'right', fontFamily: FONT, fontWeight: 600 } }]
    });

    /* Chart 2: Supervisors, Volunteers & Forms by 6 Departments */
    var dRows = D.DEPTS.map(function (dp) {
      var ds = sups.filter(function (s) { return s.dept === dp.id; });
      var dv = []; ds.forEach(function (s) { dv = dv.concat(s.volunteers); });
      return {
        name: dp.short,
        sups: ds.length,
        vols: dv.length,
        forms: dv.reduce(function (a, v) { return a + formCount(v); }, 0)
      };
    });
    ec('chart-depts').setOption({
      tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
      legend: { bottom: 0, textStyle: { fontSize: 11, fontFamily: FONT } },
      grid: { left: 40, right: 16, top: 16, bottom: 42 },
      xAxis: { type: 'category', data: dRows.map(function (x) { return x.name; }), axisLabel: { interval: 0, fontSize: 11 } },
      yAxis: { type: 'value', splitLine: { lineStyle: { color: '#eef1f5' } } },
      series: [
        { name: 'Supervisors', type: 'bar', data: dRows.map(function (x) { return x.sups; }), itemStyle: { color: '#1f2a44' } },
        { name: 'Volunteers',  type: 'bar', data: dRows.map(function (x) { return x.vols; }), itemStyle: { color: '#3f82cf' } },
        { name: 'Forms Filled',type: 'bar', data: dRows.map(function (x) { return x.forms; }), itemStyle: { color: '#b85c78' } }
      ]
    });

    /* Chart 3: Weekly Trend (12 weeks) */
    var wkLabels = [];
    for (var wi = 11; wi >= 0; wi--) {
      var dt = new Date(2026, 8, 28 - wi * 7);
      wkLabels.push(dt.getDate() + ' ' + ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][dt.getMonth()]);
    }
    var wkData = wkLabels.map(function (_, i) {
      return vols.reduce(function (a, v) { return a + (v.weekly[i] || 0); }, 0);
    });
    ec('chart-trend').setOption({
      tooltip: { trigger: 'axis' },
      grid: { left: 48, right: 20, top: 18, bottom: 28 },
      xAxis: { type: 'category', data: wkLabels, boundaryGap: false },
      yAxis: { type: 'value', splitLine: { lineStyle: { color: '#eef1f5' } } },
      series: [{ name: 'Forms Filled', type: 'line', smooth: true, data: wkData, itemStyle: { color: '#8a3f57' }, areaStyle: { color: 'rgba(138,63,87,0.12)' } }]
    });

    drawTable(sups);
  }

  writeForm(DEF);
  draw();
  window.addEventListener('resize', function () { Object.keys(CH).forEach(function (k) { CH[k].resize(); }); });
})();
