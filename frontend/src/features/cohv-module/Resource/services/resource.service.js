// Resource feature service layer
// Handles public advisories, field training manuals, and success stories.
import { getSession } from "../../../../lib/session.js";
import { apiGet, apiAuthPost } from "../../../../lib/api.js";
import { normalizeStories, readStoredStories } from "./resource.transforms.js";

const STORIES_STORAGE_KEY = "oh_success_stories";
const RESOURCES_STORAGE_KEY = "oh_field_resources";

export const ADVISORIES_DATA = {
  avian: {
    id: "avian",
    title: "Avian Influenza H5N1 — Sangareddy poultry cluster, Telangana",
    slug: "avian",
    heroClass: "hero-avian",
    badge: "● Active alert · confirmed outbreak",
    description:
      "Confirmed at a commercial layer farm in Sangareddy. Culling & containment operations under way. Poultry workers & nearby residents — follow the precautions below.",
    situationStats: [
      { val: "18", lbl: "Confirmed farms", sub: "Sangareddy · last 7 d" },
      { val: "42 000", lbl: "Birds culled", sub: "Sangareddy operation" },
      { val: "03", lbl: "Human suspected", sub: "Poultry workers · isolation" },
      { val: "10 km", lbl: "Surveillance zone", sub: "Around index farm" },
    ],
    about: {
      lead:
        'Avian Influenza (AI), commonly called "bird flu", is a highly contagious viral disease of birds. The H5N1 subtype is Highly Pathogenic (HPAI): it causes massive mortality in poultry within 24–48 hours and can occasionally cross to humans through direct contact with infected birds. Person-to-person spread is rare, but any human case demands aggressive containment.',
      symptoms:
        "Human symptoms: sudden high fever > 38 °C, cough, sore throat, severe muscle aches, difficulty breathing, chest pain, pneumonia; rapid progression to respiratory failure in severe cases.",
    },
    redZones: [
      {
        severity: "red",
        title: "Sangareddy — 10 km around index farm (Patancheru cluster)",
        text: "Confirmed outbreak. Poultry movement banned. Do NOT visit affected farms.",
      },
      {
        severity: "orange",
        title: "Rangareddy, Nizamabad, Karimnagar (Telangana)",
        text: "Sero-surveillance active. Live bird markets under inspection.",
      },
      {
        severity: "orange",
        title: "Namakkal, Krishnagiri, Tiruppur (Tamil Nadu)",
        text: "Nation's largest poultry belt (NADCP-sampled). Enhanced biosecurity + H9N2 surveillance.",
      },
      {
        severity: "yellow",
        title: "All poultry districts nationally",
        text: "Migratory season — enhanced surveillance at wetlands and live bird markets. Report unusual mortality on 1962.",
      },
    ],
    precautions: [
      {
        num: 1,
        title: "Avoid contact with sick or dead birds",
        source: "WHO",
        desc: "Do NOT touch or move carcasses. Report deceased animals to local authorities — samples must be collected first.",
      },
      {
        num: 2,
        title: "Report suspicious mortality — call 1962",
        source: "WOAH · DAHD",
        desc: "Report any suspicious case (dead or alive) to veterinary authorities. Use the 1962 Animal Helpline.",
      },
      {
        num: 3,
        title: "Wash hands with soap and running water",
        source: "WHO",
        desc: "Before and after animal contact, especially before eating, drinking or touching your face.",
      },
      {
        num: 4,
        title: "Farm biosecurity — keep wild birds out",
        source: "WOAH",
        desc: "Prevent contact between poultry and wild birds. Control access to flocks. Clean and disinfect equipment.",
      },
      {
        num: 5,
        title: "Handle and cook eggs and meat properly",
        source: "WHO",
        desc: "Only from healthy animals. Animals that unexpectedly died should not be consumed. Heat destroys the virus.",
      },
      {
        num: 6,
        title: "Respiratory symptoms after outbreak-area travel",
        source: "WHO",
        desc: "Report to local health services immediately; mention poultry or animal contact so RT-PCR and antivirals can start early.",
      },
    ],
    references: [
      {
        type: "who",
        tag: "WHO Fact Sheet",
        title: "Avian Influenza A(H5N1) — Fact Sheet",
        desc: "Epidemiology, clinical features, prevention & response.",
        url: "https://www.who.int/news-room/fact-sheets/detail/avian-influenza-(h5n1)",
      },
      {
        type: "woah",
        tag: "WOAH",
        title: "Avian Influenza — Animal Health Portal",
        desc: "Disease cards, situation reports, WOAH Terrestrial Code standards.",
        url: "https://www.woah.org/en/disease/avian-influenza/",
      },
      {
        type: "dahd",
        tag: "DAHD India",
        title: "DAHD — Action Plan for Avian Influenza",
        desc: "National vaccination, culling, biosecurity SOPs for poultry.",
        url: "https://dahd.gov.in/",
      },
    ],
  },
  kfd: {
    id: "kfd",
    title: "Kyasanur Forest Disease — Nilgiris forest-fringe villages, Tamil Nadu",
    slug: "kfd",
    heroClass: "hero-kfd",
    badge: "● Seasonal alert · Nov–May transmission window",
    description:
      "Recent human cases reported in The Nilgiris. Two-dose KFD-Shimoga vaccination drive under way for forest workers and villagers 6–65 years old in endemic panchayats.",
    situationStats: [
      { val: "27", lbl: "Human", sub: "Nilgiris · this season" },
      { val: "840", lbl: "Doses given", sub: "Kotagiri & Coonoor" },
      { val: "14", lbl: "Monkey deaths", sub: "Reported this month" },
      { val: "6 villages", lbl: "Under active surveillance", sub: "Forest fringes" },
    ],
    about: {
      lead:
        'Kyasanur Forest Disease (KFD), commonly called "monkey fever", is a viral haemorrhagic fever endemic to the Western Ghats. First identified in Karnataka in 1957. Case-fatality rate approximately 3–10 %. Transmitted primarily via tick bites (Haemaphysalis spinigera) — no person-to-person spread.',
      symptoms:
        "Human symptoms: sudden high fever, severe headache, muscle pain, vomiting, cough, low blood pressure; in severe cases haemorrhagic signs (bleeding gums/nose), neurological complications (tremor, mental confusion, meningoencephalitis).",
      specialNote:
        "The monkey-death signal. Dead monkeys in the forest are the earliest warning. Report every monkey death to the Forest Department — samples must be collected for RT-PCR at ICMR-NIV Bangalore Unit.",
    },
    redZones: [
      {
        severity: "red",
        title: "The Nilgiris — Kotagiri, Coonoor, Kundah forest fringes",
        text: "Active cases. Two-dose vaccination drive under way for residents 6–65 years old.",
      },
      {
        severity: "orange",
        title: "Coimbatore forest-fringe villages · Anaikatti",
        text: "Historical KFD-positive ticks. Enhanced surveillance during Nov–May.",
      },
      {
        severity: "orange",
        title: "Wayanad · Malappuram · Karnataka Shimoga/Chikmagalur border",
        text: "Cross-state cluster monitoring. Report monkey deaths on 1926.",
      },
      {
        severity: "yellow",
        title: "All Western Ghats forest districts",
        text: "Pre-season vaccination for forest workers, tribal residents. Tick-repellent DMP oil distribution.",
      },
    ],
    precautions: [
      {
        num: 1,
        title: "Get the two-dose KFD-Shimoga vaccine",
        source: "ICMR-NIV",
        desc: "Residents of endemic panchayats aged 6–65 years — two doses one month apart, booster at 6–9 months.",
      },
      {
        num: 2,
        title: "Apply DMP tick-repellent oil",
        source: "Karnataka DHFW SOP",
        desc: "Dimethyl phthalate oil on all exposed skin before entering forests. Reapply every 4 hours.",
      },
      {
        num: 3,
        title: "Wear long sleeves, tucked trousers, closed shoes",
        source: "CDC",
        desc: "Minimize skin exposure. Light-coloured clothing helps you spot ticks. Check yourself after every forest visit.",
      },
      {
        num: 4,
        title: "Do NOT touch dead monkeys — report on 1926",
        source: "Forest Dept",
        desc: "Stay 3 m away. Cover with leaves if possible. Report immediately to Forest Department + local vet officer.",
      },
      {
        num: 5,
        title: "Bathe with soap after every forest visit",
        source: "NCDC",
        desc: "Ticks may attach without you noticing. Full-body check, especially armpits, waistband, behind ears.",
      },
      {
        num: 6,
        title: "Fever within 3–8 days of forest exposure — go to PHC immediately",
        source: "ICMR-NIV",
        desc: "Mention forest visit and tick bites. RT-PCR at ICMR-NIV Bangalore Unit confirms diagnosis. Supportive care within 48 h reduces mortality.",
      },
    ],
    references: [
      {
        type: "icmr",
        tag: "ICMR-NIV",
        title: "National Institute of Virology, Pune",
        desc: "KFD vaccine, diagnostics, surveillance protocols.",
        url: "https://www.niv.co.in/",
      },
      {
        type: "cdc",
        tag: "US CDC",
        title: "CDC — Kyasanur Forest Disease Overview",
        desc: "Pathogen, ticks (H. spinigera), clinical course, prevention.",
        url: "https://www.cdc.gov/vhf/kyasanur/index.html",
      },
      {
        type: "ncdc",
        tag: "NCDC",
        title: "KFD Surveillance Guidelines",
        desc: "Case definition, lab confirmation, vaccination strategy.",
        url: "https://ncdc.mohfw.gov.in/",
      },
    ],
  },
  bruc: {
    id: "bruc",
    title: "Brucellosis — Erode & Namakkal dairy belt, Tamil Nadu",
    slug: "bruc",
    heroClass: "hero-bruc",
    badge: "● Dairy advisory · rising sero-positivity",
    description:
      "Occupational cluster among dairy workers under IDSP investigation. Vaccinate female calves 4–8 months (S19) under NADCP; pasteurise milk before consumption.",
    situationStats: [
      { val: "32", lbl: "Occupational cases", sub: "Erode · under RBPT screening" },
      { val: "6.2%", lbl: "Herd sero-positivity", sub: "Ramayampet baseline" },
      { val: "240", lbl: "Calves vaccinated", sub: "Ramayampet S19 drive" },
      { val: "4 PHCs", lbl: "Same-day RBPT", sub: "Erode dairy belt" },
    ],
    about: {
      lead:
        'Brucellosis is a bacterial zoonosis caused by Brucella species (B. melitensis, B. abortus, B. suis). It is one of the world\'s most common zoonoses and is endemic in dairy belts across India. In cattle and buffalo it causes abortion in the last trimester, retained placenta and infertility; in humans it causes a debilitating chronic febrile illness known as "undulant fever".',
      symptoms:
        "Human symptoms: undulating fever (rising and falling waves), profuse night sweats, weakness, joint and muscle pain, weight loss; long-term complications include arthritis, endocarditis, neurobrucellosis.",
      specialNote:
        "Occupational risk. Highest risk to dairy farmers, veterinarians, abattoir workers, animal-handlers and laboratory personnel — anyone in contact with infected animals, aborted material, or unpasteurised milk.",
    },
    redZones: [
      {
        severity: "red",
        title: "Erode dairy cooperative belt, Tamil Nadu",
        text: "Occupational cluster; RBPT screening drive at 4 PHCs. Early antibiotic treatment for confirmed workers.",
      },
      {
        severity: "orange",
        title: "Namakkal · Salem · Dharmapuri (Tamil Nadu)",
        text: "Rising sero-positivity in cooperative herds. NADCP S19 vaccination priority districts.",
      },
      {
        severity: "orange",
        title: "Medak · Nagarkurnool · Ranga Reddy (Telangana)",
        text: "Confirmed cases in dairy buffalo herds. Mandatory abortion reporting to District AHO.",
      },
      {
        severity: "yellow",
        title: "All dairy-producing districts nationally",
        text: "Enhanced NADCP surveillance. Female calves 4–8 months must be vaccinated with S19.",
      },
    ],
    precautions: [
      {
        num: 1,
        title: "Pasteurise or boil milk before consumption",
        source: "WHO",
        desc: "Never drink raw milk from cattle, buffalo, goats or sheep. Also avoid raw-milk cheese, curd and butter from unverified sources.",
      },
      {
        num: 2,
        title: "Vaccinate female calves 4–8 months with S19",
        source: "DAHD-NADCP",
        desc: "Mass S19 vaccination is the cornerstone of the national control programme. Register your herd with the local Veterinary Assistant Surgeon.",
      },
      {
        num: 3,
        title: "Report every abortion to District AHO",
        source: "WOAH",
        desc: "Do NOT handle aborted foetus or placenta without gloves. Sample collection is required for confirmatory testing.",
      },
      {
        num: 4,
        title: "Full PPE for handlers, veterinarians, abattoir workers",
        source: "WHO · WOAH",
        desc: "Gloves, boots, goggles, mask during obstetric procedures, autopsies, milking. Wash hands with soap after every animal contact.",
      },
      {
        num: 5,
        title: "Undulant fever + dairy contact — get RBPT screening",
        source: "NCDC",
        desc: "Rose Bengal Plate Test at any PHC. If positive, follow-up ELISA + culture at referral lab. Early antibiotic treatment (6 weeks doxycycline + rifampicin) prevents chronic disease.",
      },
      {
        num: 6,
        title: "Do NOT slaughter or sell sero-positive animals",
        source: "WOAH · DAHD",
        desc: "Confirmed positive animals must be quarantined. Follow District AHO instructions on test-and-cull or segregation.",
      },
    ],
    references: [
      {
        type: "who",
        tag: "WHO Fact Sheet",
        title: "Brucellosis — WHO Fact Sheet",
        desc: "Occupational exposure, foodborne route, prevention through pasteurisation.",
        url: "https://www.who.int/news-room/fact-sheets/detail/brucellosis",
      },
      {
        type: "woah",
        tag: "WOAH",
        title: "Brucellosis — WOAH Terrestrial Manual",
        desc: "Diagnosis (RBPT, ELISA, PCR), vaccination (S19, RB51) and control programmes.",
        url: "https://www.woah.org/en/disease/brucellosis/",
      },
      {
        type: "dahd",
        tag: "DAHD-NADCP",
        title: "National Brucellosis Control Programme (NADCP)",
        desc: "Mass S19 vaccination of female calves 4–8 months.",
        url: "https://dahd.gov.in/",
      },
    ],
  },
};

export const INITIAL_FIELD_RESOURCES = [
  {
    id: 1,
    cat: "training",
    title: "Dashboard User Manual (v1.0)",
    tag: "NOHM",
    url: "/assets/docs/training-manual.pdf",
    downloadName: "One-Health-Portal-Training-Manual.pdf",
    subtitle: "Step-by-step guide to every module · with labeled screenshots",
    desc:
      'Complete reference for every screen on the portal — Home, Analytics, Data Map, all four Surveillance sub-tabs (Human · Animal · Environmental · Referral labs), Prediction (One Health cross-pillar spillover), Data Sources, Audit, Activity Log (Super Admin only) and Resources. Each module has a step-by-step walkthrough, a "what you see" list of KPIs and charts, and role-specific notes for Block / District / State / Ministry / Super Admin users.',
    meta: [
      { label: "Format", value: "PDF" },
      { label: "Length", value: "~28 pages" },
      { label: "Audience", value: "All roles" },
      { label: "Language", value: "English" },
    ],
    type: "dashboard",
  },
  {
    id: 2,
    cat: "training",
    title: "Mobile App User Manual (v1.0)",
    tag: "NOHM",
    url: "/assets/docs/mobile-app-manual.pdf",
    downloadName: "COHV-Mobile-App-User-Manual.pdf",
    subtitle: "Step-by-step guide to every screen · with labeled screenshots",
    desc:
      "Complete reference for the COHV handset app — registration and sign-in, the dashboard tiles, and each Quick Action: Report Event, Referral, Awareness Activity, Sample Support, Capacity Building and Success Stories. Covers photo, video and document attachments with geo-tagging, how an alert travels from volunteer to supervisor to department, and working offline until the device can synchronise.",
    meta: [
      { label: "Format", value: "PDF" },
      { label: "Audience", value: "COHV volunteers & supervisors" },
      { label: "Language", value: "English" },
    ],
    type: "mobile",
  },
  {
    id: 8,
    cat: "advisory",
    title: "KFD season advisory (Nilgiris)",
    tag: "NCDC",
    url: "https://ncdc.mohfw.gov.in/",
    subtitle: "Endemic cluster precautionary protocol for tribal & forest belts",
    desc:
      "Precautionary containment protocol and two-dose KFD vaccination guidelines for district medical officers, primary health centers, and community forest workers.",
    meta: [
      { label: "Format", value: "Circular" },
      { label: "Audience", value: "PHC / Medical Officers" },
      { label: "Agency", value: "NCDC" },
    ],
    type: "circular",
  },
];

export const INITIAL_STORIES = [
  {
    id: "story-1",
    source: "official",
    level: "block",
    title: "Ramayampet (Medak) — zero brucellosis abortions after S19 campaign",
    loc: "Ramayampet · Medak · Telangana",
    cover: "/assets/img/india-milking.jpg",
    pos: "center 55%",
    desc:
      "Under NADCP, Ramayampet BMO ran a village-by-village S19 vaccination camp reaching 240 female calves 4–8 months in 6 weeks. Herd sero-positivity dropped from 6.2 % → 1.1 %, and no abortions were reported in the following breeding cycle.",
    metrics: [
      { n: "240", l: "Calves vaccinated" },
      { n: "−5.1 %", l: "Sero-positivity" },
      { n: "0", l: "Abortions" },
    ],
    by: "Ramayampet BMO",
    date: "22 Jun 2026",
  },
  {
    id: "story-2",
    source: "official",
    level: "district",
    title: "Erode dairy belt — RBPT screening turnaround dropped from 21 to 4 days",
    loc: "Erode · Tamil Nadu",
    cover: "/assets/img/india-cows-path.jpg",
    desc:
      "Erode DHO partnered with the state veterinary lab to add same-day RBPT screening at 4 PHCs across the dairy belt. Sample-to-report turnaround fell from 21 days → 4 days; early antibiotic treatment prevented chronic brucellosis in 32 confirmed workers.",
    metrics: [
      { n: "−81 %", l: "Turnaround" },
      { n: "32", l: "Workers treated" },
      { n: "4", l: "PHCs enabled" },
    ],
    by: "Erode DHO",
    date: "14 Jun 2026",
  },
  {
    id: "story-3",
    source: "official",
    level: "district",
    title: "Kotagiri (Nilgiris) — 840 forest workers vaccinated before KFD season",
    loc: "Kotagiri · The Nilgiris · Tamil Nadu",
    cover: "/assets/img/india-field.jpg",
    pos: "center 92%",
    desc:
      "A joint Health + Forest + Tribal Welfare drive delivered the two-dose KFD-Shimoga schedule to forest-fringe villagers before the Nov–May transmission window. Zero human cases were reported in the fully-vaccinated cohort during the following season.",
    metrics: [
      { n: "840", l: "Vaccinated" },
      { n: "6", l: "Villages" },
      { n: "0", l: "Human" },
    ],
    by: "Nilgiris DHO",
    date: "09 May 2026",
  },
  {
    id: "story-4",
    source: "official",
    level: "block",
    title: "Perundurai (Erode) — early signal caught herd outbreak in 3 weeks",
    loc: "Perundurai · Erode · Tamil Nadu",
    cover: "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Goat_rearing_rural_woman_India_village_livestock_management.jpg/1280px-Goat_rearing_rural_woman_India_village_livestock_management.jpg",
    desc:
      "Bharat Pashudhan FIR entry by the local Veterinary Assistant Surgeon triggered a block-level yellow alert. Because the alert reached the district within hours (vs. weeks previously), test-and-cull was completed while the outbreak was still contained to 2 herds.",
    metrics: [
      { n: "3 wk", l: "Total containment" },
      { n: "2", l: "Herds affected" },
      { n: "0", l: "Cross-farm spread" },
    ],
    by: "Perundurai BMO",
    date: "02 Jun 2026",
  },
  {
    id: "story-5",
    source: "official",
    level: "state",
    title: "Tamil Nadu — inter-departmental One Health cell operationalised",
    loc: "Chennai · Tamil Nadu",
    cover: "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e3/Rajiv_Bahl_at_the_DHR-ICMR_Health_Research_Excellence_Summit_2024.jpg/1280px-Rajiv_Bahl_at_the_DHR-ICMR_Health_Research_Excellence_Summit_2024.jpg",
    desc:
      "TN Directorate of Public Health, DAH, Forest Department, TN Agricultural University and TNHSP signed a joint SOP for cross-sector data sharing. Median inter-department signal-to-response time fell from 9 days to 42 hours.",
    metrics: [
      { n: "5", l: "Agencies" },
      { n: "−82 %", l: "Response time" },
      { n: "1", l: "Joint SOP" },
    ],
    by: "TN OHCC Hub",
    date: "28 May 2026",
  },
  {
    id: "story-6",
    source: "official",
    level: "national",
    title: "NOHM — first quarterly All-India One Health Steering Meeting completed",
    loc: "New Delhi",
    cover: "https://upload.wikimedia.org/wikipedia/commons/thumb/0/00/PM_Modi_chairing_a_high-level_meeting_with_Government_officials_on_the_SmartCity_initiative_in_December_2014.jpg/1280px-PM_Modi_chairing_a_high-level_meeting_with_Government_officials_on_the_SmartCity_initiative_in_December_2014.jpg",
    desc:
      "NOHM convened the first quarterly steering meeting across MoHFW, DAHD, MoEFCC, IMD, ISRO, ICMR and ICAR. A common data-exchange schema was ratified — reducing duplicate data entry across ministries by an estimated 60 %.",
    metrics: [
      { n: "16+", l: "Ministries" },
      { n: "−60 %", l: "Duplicate entry" },
      { n: "1", l: "Shared schema" },
    ],
    by: "NOHM · Office of PSA",
    date: "05 May 2026",
  },
  {
    id: "story-7",
    source: "cohv",
    cohvSubRole: "mtm-hi",
    cohvDept: "health",
    level: "block",
    title: "Kotagiri — MTM-HI door-to-door screening caught KFD cluster early",
    loc: "Kotagiri · The Nilgiris · Tamil Nadu",
    cover: "/assets/img/india-field.jpg",
    pos: "center 92%",
    desc:
      "During routine MTM-HI household visits along the forest fringe, three villagers reported a shared febrile illness with headache and back pain after grazing cattle in the same forest patch. COHV flagged as suspected KFD in the mobile app; PHC blood samples confirmed KFD IgM. Vector-control team deployed within 48 hours.",
    metrics: [
      { n: "3", l: "Suspect cases flagged" },
      { n: "48 h", l: "To response" },
      { n: "6", l: "Contacts screened" },
    ],
    by: "K. Suganya · COHV-26-0042 (MTM-HI)",
    date: "03 Sep 2026",
  },
  {
    id: "story-8",
    source: "cohv",
    cohvSubRole: "hi",
    cohvDept: "health",
    level: "block",
    title: "Anaikatti — HI-led sanitation drive after community diarrhoea cluster",
    loc: "Anaikatti · Coimbatore · Tamil Nadu",
    cover: "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Goat_rearing_rural_woman_India_village_livestock_management.jpg/1280px-Goat_rearing_rural_woman_India_village_livestock_management.jpg",
    desc:
      "Health Inspector volunteer noticed a spike in gastro cases across two hamlets and traced it to a shared water point contaminated by nearby cattle drainage. Filed an environmental event in the app; Panchayat resolved within a week. Case count dropped from 14 to zero over the next fortnight.",
    metrics: [
      { n: "14 → 0", l: "Weekly cases" },
      { n: "2", l: "Hamlets covered" },
      { n: "1", l: "Water point fixed" },
    ],
    by: "P. Meenakshi · COHV-26-0041 (HI)",
    date: "29 Aug 2026",
  },
  {
    id: "story-9",
    source: "cohv",
    cohvSubRole: "fro",
    cohvDept: "wildlife",
    level: "block",
    title: "Gudalur fringe — FRO volunteer's dead-monkey report caught avian spillover risk",
    loc: "Gudalur · The Nilgiris · Tamil Nadu",
    cover: "/assets/img/india-cows-path.jpg",
    desc:
      "Forest Range Officer volunteer photographed three dead monkeys near a poultry-adjacent forest fringe and uploaded the event with GPS. Escalated to DFO Nilgiris, which coordinated sample collection with the state VRDL. Samples ruled out H5N1 but flagged a KFD hotspot — vector control moved into the villages within the surveillance ring.",
    metrics: [
      { n: "3", l: "Wildlife mortalities" },
      { n: "2", l: "Depts coordinating" },
      { n: "5 km", l: "Ring surveillance" },
    ],
    by: "G. Mohan · COHV-26-0036 (FRO)",
    date: "26 Aug 2026",
  },
];

export const resourceService = {
  getAdvisories() {
    return ADVISORIES_DATA;
  },

  getAdvisory(slug) {
    return ADVISORIES_DATA[slug] || ADVISORIES_DATA.avian;
  },

  getMaterials() {
    try {
      const stored = localStorage.getItem(RESOURCES_STORAGE_KEY);
      if (stored) {
        const parsed = JSON.parse(stored);
        if (Array.isArray(parsed) && parsed.length > 0) return parsed;
      }
    } catch {
      // Local storage is optional
    }
    return INITIAL_FIELD_RESOURCES;
  },

  addMaterial(resource) {
    const list = this.getMaterials();
    const newResource = {
      ...resource,
      id: Date.now(),
      dateAdded: new Date().toLocaleDateString("en-GB", {
        day: "2-digit",
        month: "short",
        year: "numeric",
      }),
    };
    const updated = [newResource, ...list];
    try {
      localStorage.setItem(RESOURCES_STORAGE_KEY, JSON.stringify(updated));
    } catch {
      // Local storage is optional
    }
    return updated;
  },

  deleteMaterial(id) {
    const list = this.getMaterials();
    const updated = list.filter((r) => r.id !== id);
    try {
      localStorage.setItem(RESOURCES_STORAGE_KEY, JSON.stringify(updated));
    } catch {
      // Local storage is optional
    }
    return updated;
  },

  async getStories(level = "all") {
    let stories = [];
    try {
      const res = await apiGet("/api/success-stories/all");
      stories = normalizeStories(res);
    } catch (e) {
      console.warn("Could not fetch stories from DB:", e);
    }

    stories = [...readStoredStories(), ...stories];

    if (level && level !== "all") {
      return stories.filter((s) => s.level?.toLowerCase() === level.toLowerCase());
    }
    return stories;
  },

  async addStory(storyData) {
    try {
      const fd = new FormData();
      fd.append("title", storyData.title);
      fd.append("story_date", new Date().toISOString().split("T")[0]);
      fd.append("location_text", storyData.loc || "Telangana · India");
      fd.append("situation", storyData.desc || "");
      fd.append("action_taken", "Cross-pillar coordination and community intervention");
      fd.append("outcome", "Improved health indicators and community resilience");
      fd.append("department_id", "1");
      if (storyData.attachments) {
        (storyData.attachments.photos || []).forEach((f) => fd.append("photos", f));
        (storyData.attachments.videos || []).forEach((f) => fd.append("videos", f));
        (storyData.attachments.documents || []).forEach((f) => fd.append("documents", f));
      }
      await apiAuthPost("/api/success-stories", fd);
    } catch (e) {
      console.warn("Could not submit story to API, using local storage fallback:", e);
    }

    let stories = INITIAL_STORIES;
    try {
      const stored = localStorage.getItem(STORIES_STORAGE_KEY);
      if (stored) {
        const parsed = JSON.parse(stored);
        if (Array.isArray(parsed)) stories = parsed;
      }
    } catch {
      // Local storage is optional
    }

    const newStory = {
      ...storyData,
      id: `story-${Date.now()}`,
      date:
        storyData.date ||
        new Date().toLocaleDateString("en-GB", {
          day: "2-digit",
          month: "short",
          year: "numeric",
        }),
      source: storyData.source || "official",
    };

    const updated = [newStory, ...stories];
    try {
      localStorage.setItem(STORIES_STORAGE_KEY, JSON.stringify(updated));
    } catch {
      // Local storage is optional
    }
    return updated;
  },

  deleteStory(storyId) {
    let stories = INITIAL_STORIES;
    try {
      const stored = localStorage.getItem(STORIES_STORAGE_KEY);
      if (stored) {
        const parsed = JSON.parse(stored);
        if (Array.isArray(parsed)) stories = parsed;
      }
    } catch {
      // Local storage is optional
    }

    const updated = stories.filter((s) => s.id !== storyId);
    try {
      localStorage.setItem(STORIES_STORAGE_KEY, JSON.stringify(updated));
    } catch {
      // Local storage is optional
    }
    return updated;
  },
};

export default resourceService;
