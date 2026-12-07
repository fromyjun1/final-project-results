// 상식 퀴즈 게임
// STAGE 1(07강): 기본 퀴즈 · STAGE 2(08강): 점수 시스템·게임 모드·힌트 · STAGE 3(09강): 기록 저장·리더보드·통계·프로필
const STAGE = window.QUIZ_STAGE || 1;
const QUESTIONS_PER_CATEGORY = 3;
const CATEGORIES = ['한국사', '과학', '지리', '예술과 문화'];
const POINTS = { 초급: 10, 중급: 15, 상급: 20 };
const HINT_PENALTY = 5;
const SPEED_LIMIT = 15;          // 스피드 퀴즈 제한 시간(초)
const SURVIVAL_LIVES = 3;
const KEYS = { records: 'quiz.records', profile: 'quiz.profile' };

const $ = (s) => document.querySelector(s);
const esc = (s) => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
};

let game = null;
let timerId = null;

// ---------- 화면 전환 ----------
function show(id) {
  document.querySelectorAll('.screen').forEach(s => s.classList.toggle('active', s.id === id));
  window.scrollTo(0, 0);
}

function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
}

// 네 카테고리에서 같은 수만큼 뽑아 카테고리 순서대로 출제
function pickQuestions(mode) {
  if (mode === 'survival') return shuffle(window.QUIZ_DATA);
  return CATEGORIES.flatMap(c => shuffle(window.QUIZ_DATA.filter(q => q.category === c)).slice(0, QUESTIONS_PER_CATEGORY));
}

// ---------- 시작 화면 ----------
function renderStart() {
  const modes = $('#modes');
  if (STAGE >= 2) {
    modes.innerHTML = [
      ['normal', '📘 일반 모드', '카테고리별 3문제씩 총 12문제. 난이도별 점수 차등'],
      ['speed', '⚡ 스피드 퀴즈', `문제당 ${SPEED_LIMIT}초 제한. 빨리 맞힐수록 보너스 점수`],
      ['survival', '❤️ 서바이벌', `목숨 ${SURVIVAL_LIVES}개. 틀릴 때마다 하나씩 줄어들어요`],
    ].map(([m, t, d]) => `<button class="mode" data-mode="${m}"><b>${t}</b><span>${d}</span></button>`).join('');
    modes.onclick = e => { const b = e.target.closest('.mode'); if (b) startGame(b.dataset.mode); };
  } else {
    modes.innerHTML = `<button class="btn primary big" id="start-btn">게임 시작</button>`;
    $('#start-btn').onclick = () => startGame('normal');
  }
  if (STAGE >= 3) {
    const p = store.get(KEYS.profile, { name: '', avatar: '🙂' });
    $('#player-greeting').textContent = p.name ? `${p.avatar} ${p.name}님, 환영합니다!` : '상단의 [프로필]에서 닉네임을 설정해 보세요.';
  }
}

// ---------- 게임 진행 ----------
function startGame(mode) {
  if (STAGE >= 3 && !store.get(KEYS.profile, {}).name) {
    alert('기록을 저장하려면 먼저 프로필에서 닉네임을 설정해 주세요.');
    openProfile(); return;
  }
  game = {
    mode, questions: pickQuestions(mode), index: 0, score: 0, correct: 0,
    lives: SURVIVAL_LIVES, hintsUsed: 0, answers: [], startedAt: Date.now(),
  };
  show('quiz-screen');
  renderQuestion();
}

function renderQuestion() {
  const q = game.questions[game.index];
  const total = game.mode === 'survival' ? '∞' : game.questions.length;
  $('#q-progress').textContent = `${game.index + 1} / ${total}`;
  $('#q-category').textContent = q.category;
  $('#q-category').dataset.cat = q.category;
  $('#q-difficulty').textContent = STAGE >= 2 ? `${q.difficulty} · ${POINTS[q.difficulty]}점` : q.difficulty;
  $('#q-text').textContent = q.question;
  $('#score').textContent = STAGE >= 2 ? `점수 ${game.score}` : `정답 ${game.correct}`;
  $('#lives').textContent = game.mode === 'survival' ? '❤️'.repeat(game.lives) + '🤍'.repeat(SURVIVAL_LIVES - game.lives) : '';
  $('#progress-fill').style.width = game.mode === 'survival' ? '0%' : `${(game.index / game.questions.length) * 100}%`;
  $('#hint').hidden = true;
  $('#feedback').className = 'feedback';
  $('#feedback').innerHTML = '';
  $('#next-btn').hidden = true;

  const hintBtn = $('#hint-btn');
  hintBtn.hidden = STAGE < 2;
  hintBtn.disabled = false;
  hintBtn.textContent = `💡 힌트 사용 (−${HINT_PENALTY}점)`;
  game.usedHint = false;

  $('#options').innerHTML = q.options.map((o, i) => `<button class="option" data-i="${i}"><span>${'ABCD'[i]}</span>${esc(o)}</button>`).join('');
  $('#options').onclick = e => { const b = e.target.closest('.option'); if (b && !b.disabled) answer(Number(b.dataset.i)); };

  clearInterval(timerId);
  $('#timer').hidden = game.mode !== 'speed';
  if (game.mode === 'speed') {
    game.timeLeft = SPEED_LIMIT;
    $('#timer').textContent = `⏱ ${game.timeLeft}초`;
    timerId = setInterval(() => {
      game.timeLeft--;
      $('#timer').textContent = `⏱ ${game.timeLeft}초`;
      $('#timer').classList.toggle('danger', game.timeLeft <= 5);
      if (game.timeLeft <= 0) { clearInterval(timerId); answer(-1); }
    }, 1000);
  }
}

function useHint() {
  const q = game.questions[game.index];
  $('#hint').textContent = '💡 ' + q.hint;
  $('#hint').hidden = false;
  $('#hint-btn').disabled = true;
  if (!game.usedHint) { game.usedHint = true; game.hintsUsed++; game.score = Math.max(0, game.score - HINT_PENALTY); }
  $('#score').textContent = `점수 ${game.score}`;
}

function answer(choice) {
  clearInterval(timerId);
  const q = game.questions[game.index];
  const ok = choice === q.answer;
  let gained = 0;
  if (ok) {
    game.correct++;
    gained = STAGE >= 2 ? POINTS[q.difficulty] : 1;
    if (game.mode === 'speed') gained += Math.max(0, game.timeLeft);   // 남은 시간만큼 보너스
    game.score += gained;
  } else if (game.mode === 'survival') {
    game.lives--;
  }
  game.answers.push({ id: q.id, category: q.category, difficulty: q.difficulty, correct: ok, hint: game.usedHint });

  document.querySelectorAll('.option').forEach((b, i) => {
    b.disabled = true;
    if (i === q.answer) b.classList.add('correct');
    else if (i === choice) b.classList.add('wrong');
  });
  const fb = $('#feedback');
  fb.className = 'feedback ' + (ok ? 'ok' : 'no');
  const head = ok ? `🎉 정답입니다!${STAGE >= 2 ? ` +${gained}점` : ''}` : (choice === -1 ? '⏰ 시간 초과!' : '❌ 아쉬워요, 오답입니다.');
  fb.innerHTML = `<b>${head}</b><p>정답: ${esc(q.options[q.answer])}</p><p class="exp">${esc(q.explanation)}</p>`;
  $('#score').textContent = STAGE >= 2 ? `점수 ${game.score}` : `정답 ${game.correct}`;

  const last = game.mode === 'survival' ? (game.lives <= 0 || game.index === game.questions.length - 1) : game.index === game.questions.length - 1;
  const next = $('#next-btn');
  next.hidden = false;
  next.textContent = last ? '결과 보기' : '다음 문제 →';
  next.onclick = () => { if (last) finish(); else { game.index++; renderQuestion(); } };
  next.focus();
}

// ---------- 결과 ----------
function finish() {
  const answered = game.answers.length;
  const rate = answered ? Math.round(game.correct / answered * 100) : 0;
  const msg = rate === 100 ? '완벽해요! 상식 만렙 🏆' : rate >= 80 ? '훌륭해요! 👏' : rate >= 50 ? '좋아요, 조금만 더! 💪' : '다음엔 더 잘할 수 있어요 🌱';
  $('#result-score').textContent = STAGE >= 2 ? `${game.score}점` : `${game.correct} / ${answered}`;
  $('#result-msg').textContent = msg;
  const byCat = CATEGORIES.map(c => {
    const list = game.answers.filter(a => a.category === c);
    const ok = list.filter(a => a.correct).length;
    return { c, ok, n: list.length };
  });
  $('#result-detail').innerHTML = `<p>정답률 ${rate}% (${game.correct}/${answered})${STAGE >= 2 ? ` · 힌트 ${game.hintsUsed}회` : ''}</p>` +
    byCat.filter(x => x.n).map(x => `<div class="cat-row"><span>${x.c}</span><span>${x.ok}/${x.n}</span></div>`).join('');

  if (STAGE >= 3) saveRecord(rate);
  $('#rank-btn').hidden = STAGE < 3;
  show('result-screen');
}

// ---------- STAGE 3: 기록 · 리더보드 · 통계 · 프로필 ----------
function saveRecord(rate) {
  const profile = store.get(KEYS.profile, { name: '익명', avatar: '🙂' });
  const records = store.get(KEYS.records, []);
  records.push({
    player: profile.name, avatar: profile.avatar, mode: game.mode, score: game.score,
    correct: game.correct, total: game.answers.length, rate, hints: game.hintsUsed,
    durationSec: Math.round((Date.now() - game.startedAt) / 1000), date: new Date().toISOString(), answers: game.answers,
  });
  store.set(KEYS.records, records);
}

const MODE_NAMES = { normal: '일반', speed: '스피드', survival: '서바이벌' };

function renderLeaderboard(mode = 'normal') {
  document.querySelectorAll('#lb-tabs .chip').forEach(c => c.classList.toggle('active', c.dataset.mode === mode));
  const top = store.get(KEYS.records, []).filter(r => r.mode === mode).sort((a, b) => b.score - a.score || a.durationSec - b.durationSec).slice(0, 10);
  $('#lb-body').innerHTML = top.length ? top.map((r, i) => `<tr><td>${['🥇', '🥈', '🥉'][i] || i + 1}</td><td>${esc(r.avatar)} ${esc(r.player)}</td><td>${r.score}</td><td>${r.rate}%</td><td>${new Date(r.date).toLocaleDateString('ko-KR')}</td></tr>`).join('')
    : '<tr><td colspan="5" class="muted">아직 기록이 없어요.</td></tr>';
  show('leaderboard-screen');
}

function renderStats() {
  const profile = store.get(KEYS.profile, { name: '' });
  const mine = store.get(KEYS.records, []).filter(r => r.player === profile.name);
  const answers = mine.flatMap(r => r.answers);
  const avg = mine.length ? Math.round(mine.reduce((s, r) => s + r.score, 0) / mine.length) : 0;
  const best = mine.length ? Math.max(...mine.map(r => r.score)) : 0;
  const rate = answers.length ? Math.round(answers.filter(a => a.correct).length / answers.length * 100) : 0;
  $('#stats-summary').innerHTML = [['플레이 횟수', mine.length + '회'], ['평균 점수', avg + '점'], ['최고 점수', best + '점'], ['전체 정답률', rate + '%']]
    .map(([k, v]) => `<div class="stat"><b>${v}</b><span>${k}</span></div>`).join('');
  $('#stats-cats').innerHTML = CATEGORIES.map(c => {
    const l = answers.filter(a => a.category === c);
    const p = l.length ? Math.round(l.filter(a => a.correct).length / l.length * 100) : 0;
    return `<div class="bar"><div><span>${c}</span><span>${p}% (${l.length}문항)</span></div><span class="track"><span class="fill" data-cat="${c}" style="width:${p}%"></span></span></div>`;
  }).join('');
  $('#stats-recent').innerHTML = mine.slice(-5).reverse().map(r => `<li>${new Date(r.date).toLocaleString('ko-KR')} · ${MODE_NAMES[r.mode]} · ${r.score}점 (${r.rate}%)</li>`).join('') || '<li class="muted">아직 기록이 없어요.</li>';
  show('stats-screen');
}

function openProfile() {
  const p = store.get(KEYS.profile, { name: '', avatar: '🙂' });
  $('#profile-name').value = p.name;
  document.querySelectorAll('#avatars button').forEach(b => b.classList.toggle('active', b.textContent === p.avatar));
  $('#profile-dialog').showModal();
}

function exportRecords() {
  const blob = new Blob([JSON.stringify(store.get(KEYS.records, []), null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob); a.download = 'quiz_records.json'; a.click(); URL.revokeObjectURL(a.href);
}

// ---------- 초기화 ----------
function init() {
  document.body.dataset.stage = STAGE;
  $('#stage-label').textContent = `STAGE ${STAGE}`;
  $('#hint-btn').onclick = useHint;
  $('#restart-btn').onclick = () => { renderStart(); show('start-screen'); };
  document.querySelectorAll('[data-go-home]').forEach(b => b.onclick = () => { clearInterval(timerId); renderStart(); show('start-screen'); });

  if (STAGE >= 3) {
    $('#nav').hidden = false;
    $('#nav-rank').onclick = () => renderLeaderboard();
    $('#nav-stats').onclick = renderStats;
    $('#nav-profile').onclick = openProfile;
    $('#rank-btn').onclick = () => renderLeaderboard(game ? game.mode : 'normal');
    $('#lb-tabs').onclick = e => { const c = e.target.closest('.chip'); if (c) renderLeaderboard(c.dataset.mode); };
    $('#export-records').onclick = exportRecords;
    $('#avatars').onclick = e => {
      const b = e.target.closest('button'); if (!b) return;
      document.querySelectorAll('#avatars button').forEach(x => x.classList.toggle('active', x === b));
    };
    $('#profile-dialog').addEventListener('close', () => {
      if ($('#profile-dialog').returnValue !== 'save') return;
      const name = $('#profile-name').value.trim().slice(0, 12);
      if (!name) return;
      const avatar = document.querySelector('#avatars button.active')?.textContent || '🙂';
      store.set(KEYS.profile, { name, avatar });
      renderStart();
    });
  }
  renderStart();
  show('start-screen');
}

init();
