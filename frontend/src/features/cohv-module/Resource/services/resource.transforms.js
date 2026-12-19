const STORIES_STORAGE_KEY = 'oh_success_stories';

export function readStoredStories() {
  try {
    const stored = JSON.parse(localStorage.getItem(STORIES_STORAGE_KEY));
    return Array.isArray(stored) ? stored : [];
  } catch { return []; }
}

export function normalizeStories(response) {
  const list = response?.data || (Array.isArray(response) ? response : []);
  return (Array.isArray(list) ? list : []).map((story) => ({
    id: story.story_code || `story-${story.story_id}`,
    level: story.level || 'block',
    title: story.title,
    desc: story.situation ? `${story.situation} ${story.action_taken || ''}` : story.one_health_issue || '',
    loc: [...new Set([story.location_text, story.district_name, story.state_name].filter(Boolean))].join(', '),
    by: story.volunteer_name || 'Volunteer',
    date: story.story_date || '',
    cover: (story.attachments || []).find((item) => item.file_kind === 'IMAGE')?.file_url || '/assets/img/india-cows-path.jpg',
    attachments: story.attachments || [],
    department: story.department_name || '',
    metrics: [{ n: story.outcome ? '1' : '0', l: 'Outcome recorded' }],
  }));
}
