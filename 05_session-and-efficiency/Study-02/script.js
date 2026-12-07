// 할 일 관리 앱 - 순수 JavaScript
// Step1 기본 CRUD · Step2 카테고리 · Step3 진행률 대시보드/수정 · Step4 다크 모드/단축키 · Step5 정렬/격언/내보내기·가져오기

const STORAGE_KEY = 'todo-app.todos';
const THEME_KEY = 'todo-app.theme';
const CATEGORIES = ['업무', '개인', '공부'];
const CATEGORY_COLORS = { 업무: 'var(--work)', 개인: 'var(--personal)', 공부: 'var(--study)' };
const QUOTES = [
  '천 리 길도 한 걸음부터. — 속담',
  '오늘 할 수 있는 일을 내일로 미루지 마라. — 벤저민 프랭클린',
  '시작이 반이다. — 아리스토텔레스',
  '작은 일도 무시하지 않는 사람이 큰일을 이룬다. — 속담',
  '계획 없는 목표는 한낱 꿈에 불과하다. — 생텍쥐페리',
  '성공은 매일 반복한 작은 노력의 합이다. — 로버트 콜리어',
  '가장 좋은 때는 바로 지금이다.',
];

const state = { todos: load(), category: 'all', status: 'all', search: '', sort: 'newest' };

// ---------- 저장/불러오기 ----------
function load() {
  try { return JSON.parse(localStorage.getItem(STORAGE_KEY)) || []; } catch { return []; }
}
function save() {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state.todos)); } catch {}
}
const $ = (sel) => document.querySelector(sel);
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);

function toast(msg) {
  let t = $('.toast');
  if (!t) { t = document.createElement('div'); t.className = 'toast'; document.body.appendChild(t); }
  t.textContent = msg; t.classList.add('show');
  clearTimeout(toast.timer); toast.timer = setTimeout(() => t.classList.remove('show'), 1800);
}

// ---------- CRUD ----------
function addTodo(text, category) {
  state.todos.push({ id: uid(), text, category, done: false, createdAt: Date.now() });
  save(); render();
}
function toggleTodo(id) {
  const t = state.todos.find(t => t.id === id);
  if (t) { t.done = !t.done; save(); render(); }
}
function deleteTodo(id) {
  state.todos = state.todos.filter(t => t.id !== id); save(); render();
}
function updateTodo(id, text) {
  const t = state.todos.find(t => t.id === id);
  if (t && text.trim()) { t.text = text.trim(); save(); }
  render();
}
function clearDone() {
  const n = state.todos.filter(t => t.done).length;
  if (!n) { toast('완료된 항목이 없어요.'); return; }
  if (!confirm(`완료된 항목 ${n}개를 삭제할까요?`)) return;
  state.todos = state.todos.filter(t => !t.done); save(); render(); toast(`${n}개 삭제했어요.`);
}

// ---------- 목록 렌더링 ----------
function visibleTodos() {
  const q = state.search.trim().toLowerCase();
  const list = state.todos.filter(t =>
    (state.category === 'all' || t.category === state.category) &&
    (state.status === 'all' || (state.status === 'done' ? t.done : !t.done)) &&
    (!q || t.text.toLowerCase().includes(q)));
  const sorters = {
    newest: (a, b) => b.createdAt - a.createdAt,
    oldest: (a, b) => a.createdAt - b.createdAt,
    name: (a, b) => a.text.localeCompare(b.text, 'ko'),
    'active-first': (a, b) => a.done - b.done || b.createdAt - a.createdAt,
    category: (a, b) => CATEGORIES.indexOf(a.category) - CATEGORIES.indexOf(b.category) || b.createdAt - a.createdAt,
  };
  return list.sort(sorters[state.sort]);
}

function render() {
  const ul = $('#todo-list');
  ul.innerHTML = '';
  const items = visibleTodos();
  items.forEach(t => {
    const li = document.createElement('li');
    li.className = 'todo-item' + (t.done ? ' done' : '');
    const cb = document.createElement('input');
    cb.type = 'checkbox'; cb.checked = t.done; cb.onchange = () => toggleTodo(t.id);
    const span = document.createElement('span');
    span.className = 'text'; span.textContent = t.text; span.title = '더블 클릭해서 수정';
    span.ondblclick = () => startEdit(li, span, t);
    const badge = document.createElement('span');
    badge.className = 'badge ' + t.category; badge.textContent = t.category;
    const del = document.createElement('button');
    del.className = 'del'; del.textContent = '×'; del.title = '삭제'; del.onclick = () => deleteTodo(t.id);
    li.append(cb, span, badge, del);
    ul.appendChild(li);
  });
  $('#empty').style.display = items.length ? 'none' : 'block';
  const remaining = state.todos.filter(t => !t.done).length;
  $('#remaining').textContent = `남은 할 일 ${remaining}개`;
  renderDashboard();
}

function startEdit(li, span, todo) {
  const input = document.createElement('input');
  input.type = 'text'; input.className = 'edit'; input.value = todo.text; input.maxLength = 100;
  li.replaceChild(input, span); input.focus(); input.select();
  let finished = false;
  const finish = (commit) => { if (finished) return; finished = true; commit ? updateTodo(todo.id, input.value) : render(); };
  input.onkeydown = e => { if (e.key === 'Enter') finish(true); if (e.key === 'Escape') finish(false); };
  input.onblur = () => finish(true);
}

// ---------- 진행률 대시보드 ----------
function renderDashboard() {
  const total = state.todos.length;
  const done = state.todos.filter(t => t.done).length;
  const pct = total ? Math.round(done / total * 100) : 0;
  $('#total-percent').textContent = pct + '%';
  $('#total-count').textContent = `${done} / ${total}`;
  $('#ring-fg').style.strokeDashoffset = 326.7 * (1 - pct / 100);
  $('#category-progress').innerHTML = CATEGORIES.map(c => {
    const all = state.todos.filter(t => t.category === c);
    const d = all.filter(t => t.done).length;
    const p = all.length ? Math.round(d / all.length * 100) : 0;
    return `<div class="row"><div><span>${c}</span><span>${d}/${all.length} · ${p}%</span></div>
      <div class="track"><div class="fill" style="width:${p}%;background:${CATEGORY_COLORS[c]}"></div></div></div>`;
  }).join('');
}

// ---------- 다크 모드 ----------
function applyTheme(theme) {
  document.body.classList.toggle('dark', theme === 'dark');
  $('#theme-toggle').textContent = theme === 'dark' ? '☀️' : '🌙';
}
function toggleTheme() {
  const next = document.body.classList.contains('dark') ? 'light' : 'dark';
  applyTheme(next);
  try { localStorage.setItem(THEME_KEY, next); } catch {}
}
function initTheme() {
  let saved = null;
  try { saved = localStorage.getItem(THEME_KEY); } catch {}
  const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  applyTheme(saved || (prefersDark ? 'dark' : 'light'));
}

// ---------- 내보내기 / 가져오기 ----------
function exportTodos() {
  const blob = new Blob([JSON.stringify({ exportedAt: new Date().toISOString(), todos: state.todos }, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `todos-${new Date().toISOString().slice(0, 10)}.json`;
  a.click(); URL.revokeObjectURL(a.href);
  toast('JSON 파일로 내보냈어요.');
}
function importTodos(file) {
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const data = JSON.parse(reader.result);
      const list = Array.isArray(data) ? data : data.todos;
      if (!Array.isArray(list)) throw new Error('형식 오류');
      const valid = list.filter(t => t && typeof t.text === 'string').map(t => ({
        id: t.id || uid(), text: t.text.slice(0, 100), category: CATEGORIES.includes(t.category) ? t.category : '개인',
        done: !!t.done, createdAt: Number(t.createdAt) || Date.now(),
      }));
      if (!confirm(`할 일 ${valid.length}개를 불러올까요? (현재 목록은 대체됩니다)`)) return;
      state.todos = valid; save(); render(); toast(`${valid.length}개를 불러왔어요.`);
    } catch { alert('올바른 JSON 파일이 아니에요.'); }
  };
  reader.readAsText(file);
}

// ---------- 키워드 기반 자동 카테고리 분류 (05강) ----------
const AUTO_KEY = 'todo-app.auto';
const DEFAULT_KEYWORDS = {
  업무: ['회의', '미팅', '보고서', '보고', '회사', '출근', '업무', '메일', '이메일', '프로젝트', '스케줄', '일정', '고객', '거래처', '결재', '발표', '마감', '야근', '팀장', '기획서', '제안서'],
  개인: ['영화', '운동', '헬스', '산책', '장보기', '마트', '청소', '빨래', '요리', '약속', '친구', '가족', '병원', '은행', '여행', '쇼핑', '생일', '카페', '게임', '택배', '데이트'],
  공부: ['공부', '과제', '숙제', '시험', '강의', '수업', '복습', '예습', '독서', '책', '자격증', '토익', '영어', '코딩', '알고리즘', '논문', '레포트', '학원', '인강', '바이브', '퀴즈'],
};
const auto = loadAuto();

function loadAuto() {
  try {
    const saved = JSON.parse(localStorage.getItem(AUTO_KEY));
    if (saved && saved.keywords) return saved;
  } catch {}
  return { enabled: true, keywords: structuredClone(DEFAULT_KEYWORDS) };
}
function saveAuto() { try { localStorage.setItem(AUTO_KEY, JSON.stringify(auto)); } catch {} }

// 텍스트에 포함된 키워드 수로 점수를 매겨 가장 높은 카테고리를 추천
function suggestCategory(text) {
  const lower = text.toLowerCase();
  let best = null, bestScore = 0;
  for (const cat of CATEGORIES) {
    const score = (auto.keywords[cat] || []).filter(k => k && lower.includes(k.toLowerCase())).length;
    if (score > bestScore) { best = cat; bestScore = score; }
  }
  return best;
}

function resolveCategory(text, selected) {
  if (!auto.enabled) return selected;
  const suggested = suggestCategory(text);
  if (!suggested || suggested === selected) return selected;
  return confirm(`'${text}'은(는) '${suggested}' 카테고리로 보이네요.\n'${suggested}'(으)로 분류할까요?\n(취소를 누르면 '${selected}'에 추가합니다)`) ? suggested : selected;
}

function reclassifyAll() {
  const changes = state.todos.map(t => ({ t, s: suggestCategory(t.text) })).filter(({ t, s }) => s && s !== t.category);
  if (!changes.length) { toast('바꿀 항목이 없어요. 모두 알맞게 분류되어 있어요.'); return; }
  const preview = changes.slice(0, 8).map(({ t, s }) => `· ${t.text}: ${t.category} → ${s}`).join('\n');
  if (!confirm(`${changes.length}개 항목의 카테고리를 바꿀까요?\n\n${preview}${changes.length > 8 ? '\n…' : ''}`)) return;
  changes.forEach(({ t, s }) => { t.category = s; });
  save(); render(); toast(`${changes.length}개 항목을 재분류했어요.`);
}

function openSettings() {
  const dlg = $('#settings-dialog');
  $('#auto-enabled').checked = auto.enabled;
  CATEGORIES.forEach(c => { $(`#kw-${c}`).value = auto.keywords[c].join(', '); });
  dlg.showModal();
  dlg.onclose = () => {
    if (dlg.returnValue === 'save') {
      auto.enabled = $('#auto-enabled').checked;
      CATEGORIES.forEach(c => { auto.keywords[c] = $(`#kw-${c}`).value.split(',').map(s => s.trim()).filter(Boolean); });
      saveAuto(); toast('분류 설정을 저장했어요.');
    } else if (dlg.returnValue === 'reset') {
      auto.enabled = true; auto.keywords = structuredClone(DEFAULT_KEYWORDS);
      saveAuto(); toast('기본 키워드로 되돌렸어요.');
    }
    updateAutoStatus();
  };
}
function updateAutoStatus() {
  const n = CATEGORIES.reduce((s, c) => s + auto.keywords[c].length, 0);
  $('#auto-status').textContent = auto.enabled ? `스마트 키워드 분석 켜짐 · 키워드 ${n}개` : '자동 분류 추천이 꺼져 있어요.';
}

// ---------- 이벤트 ----------
function init() {
  initTheme();
  $('#quote').textContent = '💬 ' + QUOTES[Math.floor(Math.random() * QUOTES.length)];

  $('#todo-form').addEventListener('submit', e => {
    e.preventDefault();
    const input = $('#todo-input');
    const text = input.value.trim();
    if (!text) { input.focus(); return; }
    let category = $('#todo-category').value;
    category = resolveCategory(text, category);
    addTodo(text, category);
    input.value = ''; input.focus();
  });

  $('#category-filters').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    state.category = b.dataset.cat;
    document.querySelectorAll('#category-filters .chip').forEach(c => c.classList.toggle('active', c === b));
    render();
  });
  $('#status-filters').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    state.status = b.dataset.status;
    document.querySelectorAll('#status-filters .chip').forEach(c => c.classList.toggle('active', c === b));
    render();
  });
  $('#search').addEventListener('input', e => { state.search = e.target.value; render(); });
  $('#sort').addEventListener('change', e => { state.sort = e.target.value; render(); });
  $('#theme-toggle').addEventListener('click', toggleTheme);
  $('#clear-done').addEventListener('click', clearDone);
  $('#export').addEventListener('click', exportTodos);
  $('#import').addEventListener('click', () => $('#import-file').click());
  $('#import-file').addEventListener('change', e => { if (e.target.files[0]) importTodos(e.target.files[0]); e.target.value = ''; });
  $('#auto-reclassify').addEventListener('click', reclassifyAll);
  $('#auto-settings').addEventListener('click', openSettings);
  updateAutoStatus();

  // 단축키
  document.addEventListener('keydown', e => {
    const typing = ['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement.tagName);
    if (e.key === '/' && !typing) { e.preventDefault(); $('#todo-input').focus(); }
    if (e.ctrlKey && e.shiftKey && e.key.toLowerCase() === 'd') { e.preventDefault(); toggleTheme(); }
    if (e.ctrlKey && e.shiftKey && e.key.toLowerCase() === 'x') { e.preventDefault(); clearDone(); }
    if (e.key === 'Escape' && typing && document.activeElement.id === 'search') { e.target.value = ''; state.search = ''; render(); }
  });

  render();
}

init();
