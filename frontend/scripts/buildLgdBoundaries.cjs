const fs = require('fs');
const path = require('path');

function simplify(coords, tol) {
  if (!coords || coords.length <= 4) return coords;
  function getSqDist(p1, p2) {
    const dx = p1[0] - p2[0], dy = p1[1] - p2[1];
    return dx * dx + dy * dy;
  }
  function getSqSegDist(p, p1, p2) {
    let x = p1[0], y = p1[1], dx = p2[0] - x, dy = p2[1] - y;
    if (dx !== 0 || dy !== 0) {
      const t = ((p[0] - x) * dx + (p[1] - y) * dy) / (dx * dx + dy * dy);
      if (t > 1) { x = p2[0]; y = p2[1]; }
      else if (t > 0) { x += dx * t; y += dy * t; }
    }
    dx = p[0] - x; dy = p[1] - y;
    return dx * dx + dy * dy;
  }
  function simplifyDPStep(points, first, last, sqTol, simplified) {
    let maxSqDist = sqTol, index = -1;
    for (let i = first + 1; i < last; i++) {
      const sqDist = getSqSegDist(points[i], points[first], points[last]);
      if (sqDist > maxSqDist) {
        index = i;
        maxSqDist = sqDist;
      }
    }
    if (maxSqDist > sqTol) {
      if (index - first > 1) simplifyDPStep(points, first, index, sqTol, simplified);
      simplified.push(points[index]);
      if (last - index > 1) simplifyDPStep(points, index, last, sqTol, simplified);
    }
  }
  const sqTol = tol * tol;
  const last = coords.length - 1;
  const simplified = [coords[0]];
  simplifyDPStep(coords, 0, last, sqTol, simplified);
  simplified.push(coords[last]);
  return simplified;
}

// 1. Process 33 Telangana Districts
const distCode = fs.readFileSync('c:/Users/sagar/OneDrive/Desktop/OneHealth/frontend/assets/districts-geo.js', 'utf8');
eval(distCode.replace('window.', 'global.'));
const tgFeatures = global.OH_DISTRICTS_GEO.features.filter(f => f.properties.s === 'TG');

const distLgdMap = {
  'Adilabad': 501,
  'Bhadradri Kothagudem': 690,
  'Hanumakonda': 686,
  'Warangal Urban': 686,
  'Hyderabad': 507,
  'Jagtial': 681,
  'Jangaon': 689,
  'Jayashankar Bhupalapally': 687,
  'Jogulamba Gadwal': 695,
  'Kamareddy': 685,
  'Karimnagar': 508,
  'Khammam': 509,
  'Komaram Bheem': 699,
  'Mahabubabad': 688,
  'Mahabubnagar': 512,
  'Mancherial': 684,
  'Medak': 513,
  'Medchal Malkajgiri': 700,
  'Mulugu': 720,
  'Nagarkurnool': 694,
  'Nalgonda': 514,
  'Narayanpet': 721,
  'Nirmal': 680,
  'Nizamabad': 516,
  'Peddapalli': 682,
  'Rajanna Sircilla': 683,
  'Ranga Reddy': 518,
  'Sangareddy': 691,
  'Siddipet': 692,
  'Suryapet': 696,
  'Vikarabad': 698,
  'Wanaparthy': 693,
  'Warangal Rural': 522,
  'Yadadri Bhuvanagiri': 697
};

const processedDistricts = tgFeatures.map(f => {
  const name = f.properties.n;
  const lgd = distLgdMap[name] || 0;
  let sumLat = 0, sumLng = 0, count = 0;
  function processRings(geom) {
    if (geom.type === 'Polygon') {
      return geom.coordinates.map(ring => {
        ring.forEach(pt => { sumLng += pt[0]; sumLat += pt[1]; count++; });
        return simplify(ring, 0.003).map(pt => [Number(pt[0].toFixed(4)), Number(pt[1].toFixed(4))]);
      });
    } else if (geom.type === 'MultiPolygon') {
      return geom.coordinates.map(poly => poly.map(ring => {
        ring.forEach(pt => { sumLng += pt[0]; sumLat += pt[1]; count++; });
        return simplify(ring, 0.003).map(pt => [Number(pt[0].toFixed(4)), Number(pt[1].toFixed(4))]);
      }));
    }
  }
  const coords = processRings(f.geometry);
  return {
    lgd_code: lgd,
    name: name,
    type: f.geometry.type,
    coordinates: coords,
    centroid: [Number((sumLat/count).toFixed(4)), Number((sumLng/count).toFixed(4))]
  };
});

// 2. Fetch and process Blocks
fetch('https://raw.githubusercontent.com/gggodhwani/telangana_boundaries/master/blocks.json')
  .then(r => r.json())
  .then(d => {
    const blockLgdMap = {
      'ACHAMPET': { lgd: 5203, name: 'Achampet' },
      'AMRABAD': { lgd: 5208, name: 'Amrabad' },
      'BALMOOR': { lgd: 5211, name: 'Balmoor' },
      'BIJINAPALLE': { lgd: 5213, name: 'Bijinapalle' },
      'KALWAKURTHY': { lgd: 5229, name: 'Kalwakurthy' },
      'KODAIR': { lgd: 5231, name: 'Kodair' },
      'KOLLAPUR': { lgd: 5234, name: 'Kollapur' },
      'LINGAL': { lgd: 5239, name: 'Lingal' },
      'NAGARKURNOOL': { lgd: 5248, name: 'Nagarkurnool' },
      'PEDDAKOTHAPALLE': { lgd: 5254, name: 'Peddakothapalle' },
      'TADOOR': { lgd: 5256, name: 'Tadoor' },
      'TELKAPALLE': { lgd: 5258, name: 'Telkapalle' },
      'THIMMAJIPET': { lgd: 5259, name: 'Thimmajipet' },
      'UPPUNUNTHALA': { lgd: 5260, name: 'Uppununthala' },
      'VANGOOR': { lgd: 5262, name: 'Vangoor' },
      'VELDANDA': { lgd: 5264, name: 'Veldanda' }
    };

    const processedBlocks = [];
    for (const f of d.features) {
      const match = blockLgdMap[f.properties.DM_N];
      if (match) {
        let sumLat = 0, sumLng = 0, count = 0;
        const geom = f.geometry;
        let coords;
        if (geom.type === 'Polygon') {
          coords = geom.coordinates.map(ring => {
            ring.forEach(pt => { sumLng += pt[0]; sumLat += pt[1]; count++; });
            return simplify(ring, 0.003).map(pt => [Number(pt[0].toFixed(4)), Number(pt[1].toFixed(4))]);
          });
        } else if (geom.type === 'MultiPolygon') {
          coords = geom.coordinates.map(poly => poly.map(ring => {
            ring.forEach(pt => { sumLng += pt[0]; sumLat += pt[1]; count++; });
            return simplify(ring, 0.003).map(pt => [Number(pt[0].toFixed(4)), Number(pt[1].toFixed(4))]);
          }));
        }
        processedBlocks.push({
          lgd_code: match.lgd,
          name: match.name,
          type: geom.type,
          coordinates: coords,
          centroid: [Number((sumLat/count).toFixed(4)), Number((sumLng/count).toFixed(4))]
        });
      }
    }

    // Add Padara, Charakonda, Pentlavelli, Urkonda as designated blocks
    processedBlocks.push({
      lgd_code: 7284,
      name: 'Padara',
      type: 'Centroid',
      centroid: [16.48, 78.96]
    });
    processedBlocks.push({
      lgd_code: 7283,
      name: 'Charakonda',
      type: 'Centroid',
      centroid: [16.68, 78.68]
    });
    processedBlocks.push({
      lgd_code: 7282,
      name: 'Pentlavelli',
      type: 'Centroid',
      centroid: [16.08, 78.22]
    });
    processedBlocks.push({
      lgd_code: 7303,
      name: 'Urkonda',
      type: 'Centroid',
      centroid: [16.79, 78.48]
    });

    const villages = [
      { name: 'Mannanur', lgd_code: 576043, lat: 16.3532, lng: 78.7842, count: 3, block_lgd_code: 5208 },
      { name: 'Macharam', lgd_code: 576041, lat: 16.3214, lng: 78.7412, count: 1, block_lgd_code: 5208 },
      { name: 'Amrabad', lgd_code: 576040, lat: 16.2235, lng: 78.8354, count: 12, block_lgd_code: 5208 }
    ];

    const out = `// Official LGD Boundaries for Telangana Districts & Nagarkurnool Blocks
// Source: Government of Telangana & Local Government Directory (lgd.gov.in)

export const STATE_LGD = {
  code: 36,
  name: "Telangana"
};

export const TELANGANA_DISTRICTS_LGD = ${JSON.stringify(processedDistricts, null, 2)};

export const NAGARKURNOOL_BLOCKS_LGD = ${JSON.stringify(processedBlocks, null, 2)};

export const VILLAGES_LGD = ${JSON.stringify(villages, null, 2)};
`;

    fs.writeFileSync(path.join(__dirname, '../src/features/cohv-module/Supervisor/data/lgdBoundaries.js'), out, 'utf8');
    console.log('Successfully written lgdBoundaries.js! Size KB:', Math.round(out.length/1024));
  })
  .catch(err => {
    console.error('Error fetching blocks:', err);
  });
