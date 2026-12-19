function locationKey(name) {
  return (name || "").trim().toLowerCase().replace(/[^\p{L}\p{N}]+/gu, "");
}

function districtKey(name) {
  return locationKey((name || "").trim().replace(/^the\s+/i, ""));
}

export function groupTeamLocations(profile, volunteers, metrics) {
  const states = new Map();

  function getState(name) {
    const stateId = locationKey(name);
    if (!states.has(stateId)) {
      states.set(stateId, { id: stateId, name: name || "State unavailable", districts: new Map() });
    }
    return states.get(stateId);
  }

  function getDistrict(state, name) {
    const id = districtKey(name) || "district-unavailable";
    if (!state.districts.has(id)) {
      state.districts.set(id, {
        id, name: name || "District unavailable", state: state.name,
        records: 0, volunteers: [], coordinates: null,
      });
    }
    return state.districts.get(id);
  }

  if (profile?.state && !profile.national) {
    const state = getState(profile.state);
    if (profile.district) getDistrict(state, profile.district);
  }
  for (const volunteer of volunteers) {
    const district = getDistrict(getState(volunteer.state), volunteer.district);
    district.volunteers.push(volunteer);
    district.records += metrics.reduce((count, { k }) => count + (Number(volunteer.activity?.[k]) || 0), 0);
    if (!district.coordinates && Number.isFinite(volunteer.longitude) && Number.isFinite(volunteer.latitude)) {
      district.coordinates = [volunteer.longitude, volunteer.latitude];
    }
  }

  return states;
}

export function getNationalMap(geoData) {
  const aliases = new Map((geoData?.aliases?.states || []).map(({ original_name, name }) => [locationKey(original_name), name]));
  return {
    stateOutline: null,
    districts: (geoData?.states || []).filter(({ geometry }) => geometry).map(({ properties, geometry }) => {
      const name = aliases.get(locationKey(properties.n)) || properties.n;
      return { id: locationKey(name), name, state: name, geometry };
    }),
  };
}

export function nationalTeamGroups(states) {
  return new Map([...states.values()].map((state) => {
    const groups = [...state.districts.values()];
    return [state.id, {
      id: state.id, name: state.name, state: state.name,
      volunteers: groups.flatMap((group) => group.volunteers),
      records: groups.reduce((sum, group) => sum + group.records, 0),
      coordinates: null,
    }];
  }));
}

export function getStateMap(geoData, state, selectedDistrictId) {
  const stateAlias = geoData?.aliases?.states?.find(({ name }) => locationKey(name) === state?.id);
  const stateBoundaryId = stateAlias ? locationKey(stateAlias.original_name) : state?.id;
  const stateFeature = geoData?.states?.find(({ properties }) => locationKey(properties.n) === stateBoundaryId);
  const stateCode = stateFeature?.properties.c;
  const groups = state?.districts;
  const districts = new Map();
  const renamedDistricts = new Map(
    (geoData?.aliases?.districts || [])
      .filter((entry) => locationKey(entry.state) === state?.id)
      .map(({ original_name, name }) => [districtKey(original_name), name]),
  );

  for (const { properties, geometry } of geoData?.districts || []) {
    if (!stateCode || properties.s !== stateCode || !geometry) continue;
    const name = renamedDistricts.get(districtKey(properties.n)) || properties.n;
    const id = districtKey(name);
    if (selectedDistrictId && selectedDistrictId !== id) continue;
    districts.set(id, {
      id, name: groups?.get(id)?.name || name, state: state.name, geometry,
    });
  }

  for (const group of groups?.values() || []) {
    if (selectedDistrictId && selectedDistrictId !== group.id) continue;
    if (!districts.has(group.id) && group.coordinates) {
      districts.set(group.id, {
        id: group.id, name: group.name, state: state.name, center: group.coordinates,
      });
    }
  }

  return {
    stateOutline: selectedDistrictId ? null : stateFeature?.geometry,
    districts: [...districts.values()],
  };
}
