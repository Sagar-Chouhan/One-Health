/* SETU — COHV Supervisor & Volunteer Reporting dataset.
   6 Departments: Public Health, Animal Husbandry, Forest & Wildlife, Environment, Rural, Urban.
   6 Forms: Event Report, Referral, Awareness Activity, Sample Support, Training (Attended & Imparted), Success Story. */
window.OH_COHV = (function () {
  var DEPTS = [
    { id: 'public_health',    name: 'Public Health Department',       short: 'Public Health',    color: '#b85c78' },
    { id: 'animal_husbandry', name: 'Animal Husbandry Department',    short: 'Animal Husbandry', color: '#3f82cf' },
    { id: 'forest_wildlife',  name: 'Forest & Wildlife Department',   short: 'Forest & Wildlife',color: '#5f2d91' },
    { id: 'environment',      name: 'Environment Department',         short: 'Environment',      color: '#12876f' },
    { id: 'rural',            name: 'Rural Department',               short: 'Rural',            color: '#d97706' },
    { id: 'urban',            name: 'Urban Department',               short: 'Urban',            color: '#0f766e' }
  ];

  var FORMS = [
    { id: 'event',     name: 'Event Report',                    short: 'Event Report',       color: '#b85c78' },
    { id: 'referral',  name: 'Referral',                        short: 'Referral',           color: '#3f82cf' },
    { id: 'awareness', name: 'Awareness Activity',              short: 'Awareness Activity', color: '#12876f' },
    { id: 'sample',    name: 'Sample Support',                  short: 'Sample Support',     color: '#7a2fa8' },
    { id: 'training',  name: 'Training (Attended & Imparted)',  short: 'Training',           color: '#d97706' },
    { id: 'story',     name: 'Success Story',                   short: 'Success Story',      color: '#0f766e' }
  ];

  /* Map portal ministry login id -> COHV department */
  var DEPT_MAP = {
    mohfw: 'public_health',
    dahd: 'animal_husbandry',
    icar: 'animal_husbandry',
    forest: 'forest_wildlife',
    pcb: 'environment',
    imd: 'environment',
    municipal: 'urban',
    fssai: 'urban'
  };

  var SUP_TEMPLATES = [
    ['tn', 'Coimbatore', 'Anaikatti',       'Dr. Kavitha Raman',     'MTM-HI',               'public_health',    5],
    ['tn', 'Coimbatore', 'Pollachi',        'S. Muruganandam',       'Livestock Inspector',  'animal_husbandry', 4],
    ['tn', 'Coimbatore', 'Mettupalayam',    'R. Aravind Kumar',      'Forest Range Officer', 'forest_wildlife',  4],
    ['tn', 'Coimbatore', 'Coimbatore North','P. Deepa Lakshmi',      'Sanitary Inspector',   'urban',            4],
    ['tn', 'Nilgiris',   'Kotagiri',        'M. Senthil Nathan',     'Health Inspector',     'public_health',    5],
    ['tn', 'Nilgiris',   'Gudalur',         'K. Vijayalakshmi',      'Green Fellow',         'forest_wildlife',  5],
    ['tn', 'Nilgiris',   'Coonoor',         'T. Rajeshwaran',        'Env. Field Officer',   'environment',      3],
    ['tn', 'Nilgiris',   'Udhagamandalam',  'N. Priyadharshini',     'Block Dev. Officer',   'rural',            4],
    ['tn', 'Namakkal',   'Rasipuram',       'V. Karthikeyan',        'AHA',                  'animal_husbandry', 5],
    ['tn', 'Namakkal',   'Tiruchengode',    'S. Revathi',            'Rural Health Coord.',  'rural',            4],
    ['tn', 'Erode',      'Perundurai',      'A. Balasubramanian',    'Livestock Inspector',  'animal_husbandry', 5],
    ['tn', 'Erode',      'Sathyamangalam',  'G. Meenakshi',          'Forest Range Officer', 'forest_wildlife',  4],
    ['tn', 'Erode',      'Erode',           'D. Prabhu',             'Municipal Health Off.','urban',            3],
    ['tg', 'Sangareddy', 'Patancheru',      'B. Srinivas Rao',       'Health Inspector',     'public_health',    5],
    ['tg', 'Sangareddy', 'Zaheerabad',      'K.Padma',               'AHA',                  'animal_husbandry', 4],
    ['tg', 'Sangareddy', 'Sangareddy',      'M. Venkat Reddy',       'Env. Coordinator',     'environment',      4],
    ['tg', 'Nagarkurnool','Amrabad',        'R. Ramesh Naik',        'Forest Range Officer', 'forest_wildlife',  5],
    ['tg', 'Nagarkurnool','Achampet',       'S. Anitha Devi',        'MTM-HI',               'public_health',    4],
    ['tg', 'Medak',      'Ramayampet',      'T. Narasimha',          'Livestock Inspector',  'animal_husbandry', 4],
    ['tg', 'Medak',      'Medak',           'P. Swapna',             'Panchayat Officer',    'rural',            4],
    ['tg', 'Rangareddy', 'Maheswaram',      'G. Madhavi Latha',      'Health Inspector',     'public_health',    4],
    ['tg', 'Rangareddy', 'Ibrahimpatnam',   'V. Harish Kumar',       'Urban Health Officer', 'urban',            4],
    ['tg', 'Rangareddy', 'Shamshabad',      'C. Kranthi',            'Env. Field Officer',   'environment',      3]
  ];

  var FIRST = ['Anitha', 'Bala', 'Chitra', 'Dinesh', 'Eswari', 'Ganesh', 'Harini', 'Jagan', 'Kalpana', 'Lakshmi', 'Manoj', 'Nandini', 'Prakash', 'Radha', 'Suresh', 'Uma', 'Vani', 'Yogesh'];
  var LAST  = ['Kumar', 'Devi', 'Rao', 'Naik', 'Reddy', 'Nathan', 'Selvam', 'Babu', 'Murthy', 'Priya', 'Shankar', 'Vel'];

  /* Deterministic PRNG */
  var seed = 20261216;
  function R() {
    seed |= 0; seed = seed + 0x6D2B79F5 | 0;
    var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  }
  function ri(a, b) { return a + Math.floor(R() * (b - a + 1)); }

  var DAYS = ['28 Sep', '29 Sep', '30 Sep', '01 Oct'];
  var SUPERVISORS = [];
  var VOLUNTEERS = [];

  SUP_TEMPLATES.forEach(function (t, si) {
    var supId = 'SUP-' + String(si + 1).padStart(3, '0');
    var vols = [];
    for (var vi = 0; vi < t[6]; vi++) {
      var vId = 'VOL-' + String(VOLUNTEERS.length + 1).padStart(3, '0');
      var fn = FIRST[(si * 5 + vi * 3) % FIRST.length];
      var ln = LAST[(si * 3 + vi * 7) % LAST.length];
      var forms = {
        event:     ri(2, 9),
        referral:  ri(1, 7),
        awareness: ri(3, 12),
        sample:    ri(1, 6),
        training:  ri(1, 5),
        story:     ri(0, 3)
      };
      var total = forms.event + forms.referral + forms.awareness + forms.sample + forms.training + forms.story;
      var weekly = [];
      for (var w = 0; w < 12; w++) weekly.push(Math.max(0, Math.round((total / 12) * (0.6 + R() * 0.9))));
      var v = {
        id: vId,
        supId: supId,
        name: fn + ' ' + ln,
        state: t[0],
        district: t[1],
        block: t[2],
        dept: t[5],
        active: R() > 0.06,
        lastAt: DAYS[ri(0, DAYS.length - 1)] + ' 2026',
        forms: forms,
        total: total,
        weekly: weekly
      };
      vols.push(v);
      VOLUNTEERS.push(v);
    }
    SUPERVISORS.push({
      id: supId,
      state: t[0],
      district: t[1],
      block: t[2],
      name: t[3],
      role: t[4],
      dept: t[5],
      volunteers: vols
    });
  });

  return {
    DEPTS: DEPTS,
    FORMS: FORMS,
    DEPT_MAP: DEPT_MAP,
    SUPERVISORS: SUPERVISORS,
    VOLUNTEERS: VOLUNTEERS,
    deptName: function (id) {
      for (var i = 0; i < DEPTS.length; i++) if (DEPTS[i].id === id) return DEPTS[i].name;
      return id;
    },
    formName: function (id) {
      for (var i = 0; i < FORMS.length; i++) if (FORMS[i].id === id) return FORMS[i].name;
      return id;
    }
  };
})();
