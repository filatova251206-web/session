const state = {
  view: 'home',
  data: { subjects: [], theory: [], tickets: [], questions: [], base: [], baseTasks: [], graphs: [], tests: [], tasks: [] },
  subject: 'all',
  topic: 'all',
  ticketFilter: 'all',
  taskLevel: 'all',
  taskTicket: 'all',
  randomPool: 'left',
  randomTopic: 'all',
  randomResult: null,
  randomHistory: [],
  baseCategory: 'all',
  practiceKind: 'tasks',
  graphCategory: 'all',
  editingNoteId: null,
  openTicket: null,
  openMenu: null,
};

const PROGRESS_KEY = 'studhub_progress_v3';
const OLD_PROGRESS_KEY = 'studhub_progress_v2';
const NOTES_KEY = 'studhub_notes_v1';
const THEME_KEY = 'studhub_theme';

/* ---------- Тема ---------- */
function resolvedTheme() {
  const saved = localStorage.getItem(THEME_KEY);
  if (saved === 'light' || saved === 'dark') return saved;
  return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
}

function updateThemeButton(theme) {
  const btn = document.getElementById('themeToggle');
  if (!btn) return;
  const dark = (theme || resolvedTheme()) === 'dark';
  btn.textContent = dark ? '☀️ Светлая тема' : '🌙 Тёмная тема';
}

function applyTheme() {
  const theme = resolvedTheme();
  document.documentElement.setAttribute('data-theme', theme);
  updateThemeButton(theme);
  if (state.data.subjects.length) render();
}

function toggleTheme() {
  localStorage.setItem(THEME_KEY, resolvedTheme() === 'dark' ? 'light' : 'dark');
  applyTheme();
}

window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => {
  if (!localStorage.getItem(THEME_KEY)) applyTheme();
});

/* ---------- Progress ---------- */
function defaultProgress() {
  return { base: [], practice: [], tickets: {} };
}

function getProgress() {
  try {
    const raw = localStorage.getItem(PROGRESS_KEY);
    if (raw) {
      const p = JSON.parse(raw);
      p.base = p.base || [];
      p.practice = p.practice || [];
      p.tickets = p.tickets || {};
      return p;
    }
  } catch { /* создаём заново */ }

  const p = defaultProgress();
  try {
    const old = JSON.parse(localStorage.getItem(OLD_PROGRESS_KEY) || 'null');
    if (old) {
      p.base = old.base || [];
      if (Array.isArray(old.tickets)) {
        old.tickets.forEach(id => { p.tickets[`math-${id}`] = 'learned'; });
      }
    }
  } catch { /* старый прогресс повреждён */ }
  saveProgress(p);
  return p;
}

function saveProgress(p) {
  localStorage.setItem(PROGRESS_KEY, JSON.stringify(p));
}

function ticketStatus(id) {
  return getProgress().tickets[id] || '';
}

function setTicketStatus(id, status) {
  state.openTicket = id;
  const p = getProgress();
  if (p.tickets[id] === status) delete p.tickets[id];
  else p.tickets[id] = status;
  saveProgress(p);
  render();
}

function isDone(type, id) {
  return getProgress()[type]?.includes(id);
}

function toggleDone(type, id) {
  const p = getProgress();
  p[type] = p[type] || [];
  const i = p[type].indexOf(id);
  if (i === -1) p[type].push(id);
  else p[type].splice(i, 1);
  saveProgress(p);
  render();
}

function subjectById(id) {
  return state.data.subjects.find(s => s.id === id);
}

function ticketsOf(subjectId) {
  if (!subjectId || subjectId === 'all') return state.data.tickets;
  return state.data.tickets.filter(t => t.subjectId === subjectId);
}

function topicsOf(subjectId) {
  return [...new Set(ticketsOf(subjectId).map(t => t.topic))];
}

function statsFor(subjectId) {
  const list = ticketsOf(subjectId);
  let learned = 0;
  let learning = 0;
  list.forEach(t => {
    const s = ticketStatus(t.id);
    if (s === 'learned') learned += 1;
    else if (s === 'learning') learning += 1;
  });
  return { total: list.length, learned, learning, left: list.length - learned };
}

function theoryFor(ticket) {
  return state.data.theory.find(t => t.subjectId === ticket.subjectId && Number(t.ticketNumber) === Number(ticket.number));
}

function statusLabel(status) {
  if (status === 'learned') return 'выучен';
  if (status === 'learning') return 'в работе';
  return 'не начат';
}

/* ---------- Notes ---------- */
function getNotes() {
  try { return JSON.parse(localStorage.getItem(NOTES_KEY) || '[]'); }
  catch { return []; }
}
function saveNotes(n) { localStorage.setItem(NOTES_KEY, JSON.stringify(n)); }

function escapeHtml(s) {
  return String(s || '')
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

/* ---------- KaTeX ---------- */
function renderMath() {
  if (typeof renderMathInElement !== 'function') return;
  renderMathInElement(document.getElementById('app'), {
    delimiters: [
      { left: '$$', right: '$$', display: true },
      { left: '$', right: '$', display: false },
      { left: '\\(', right: '\\)', display: false },
      { left: '\\[', right: '\\]', display: true },
    ],
    throwOnError: false,
  });
}

/* ---------- Data ---------- */
async function loadData() {
  const files = ['subjects', 'tickets', 'questions', 'base', 'base-tasks', 'graphs', 'tests'];
  const loaded = await Promise.all(files.map(f => fetch(`data/${f}.json`).then(r => {
    if (!r.ok) throw new Error(f);
    return r.json();
  })));
  state.data.subjects = loaded[0];
  state.data.tickets = loaded[1];
  state.data.questions = loaded[2];
  state.data.base = loaded[3];
  state.data.baseTasks = loaded[4];
  state.data.graphs = loaded[5];
  state.data.tests = loaded[6];

  const theoryNames = ['algebra', 'geometry', 'math', 'programming'];
  const chunks = await Promise.all(theoryNames.map(name =>
    fetch(`data/theory/${name}.json`).then(r => (r.ok ? r.json() : []))));
  state.data.theory = chunks.flat();

  const taskNames = ['math-tasks-1', 'math-tasks-2', 'math-tasks-3', 'math-tasks-4', 'algebra-tasks'];
  const taskChunks = await Promise.all(taskNames.map(name =>
    fetch(`data/${name}.json`).then(r => (r.ok ? r.json() : []))));
  state.data.tasks = taskChunks.flat();
}

/* ---------- Sidebar ---------- */
const OVERVIEW_VIEWS = [
  ['home', '🏠', 'Главная'],
  ['progress', '📊', 'Прогресс'],
  ['base', '🧱', 'База'],
  ['graphs', '📈', 'Графики'],
  ['notes', '📝', 'Конспект'],
];
const SUBJECT_VIEWS = [
  ['tickets', 'Билеты'],
  ['tasks', 'Задачник'],
  ['practice', 'Практика'],
  ['random', 'Рандом'],
];

function renderSidebar() {
  const isOverview = OVERVIEW_VIEWS.some(([v]) => v === state.view);
  return `
    <div class="side-group-label">Обзор</div>
    ${OVERVIEW_VIEWS.map(([v, icon, label]) => `
      <button class="side-link ${isOverview && state.view === v ? 'active' : ''}" onclick="goView('${v}')">
        <span class="side-ic">${icon}</span>${label}
      </button>
    `).join('')}
    <div class="side-group-label">Предметы</div>
    ${state.data.subjects.map(s => {
      const open = state.openMenu === s.id;
      const active = state.subject === s.id && !isOverview;
      return `
        <div class="side-subject ${open ? 'open' : ''}">
          <button class="side-subject-head ${active ? 'active' : ''}" onclick="toggleSubjectMenu('${s.id}')">
            <span class="side-ic">${s.icon || '📘'}</span>
            <span class="side-subject-title">${s.title}</span>
            <span class="side-caret">▸</span>
          </button>
          <div class="side-submenu">
            ${SUBJECT_VIEWS.map(([v, label]) => `
              <button class="side-link sub ${active && state.view === v ? 'active' : ''}" onclick="openSubjectView('${s.id}', '${v}')">${label}</button>
            `).join('')}
          </div>
        </div>
      `;
    }).join('')}
  `;
}

function goView(v) {
  state.view = v;
  closeSidebar();
  render();
}

function toggleSubjectMenu(id) {
  state.openMenu = state.openMenu === id ? null : id;
  render();
}

function openSubjectView(subjectId, view) {
  state.subject = subjectId;
  state.topic = 'all';
  state.ticketFilter = 'all';
  state.taskTicket = 'all';
  state.view = view;
  state.openMenu = subjectId;
  closeSidebar();
  render();
}

function toggleSidebar(force) {
  const sb = document.getElementById('sidebar');
  const bd = document.getElementById('backdrop');
  if (!sb) return;
  const open = typeof force === 'boolean' ? force : !sb.classList.contains('open');
  sb.classList.toggle('open', open);
  if (bd) bd.classList.toggle('show', open);
}

function closeSidebar() {
  const sb = document.getElementById('sidebar');
  if (sb && sb.classList.contains('open')) toggleSidebar(false);
}

function renderTopicFilter() {
  const topics = topicsOf(state.subject);
  if (!topics.length) return '';
  return `
    <div class="filter">
      <button class="chip ${state.topic === 'all' ? 'active' : ''}" onclick="setTopic('all')">Все темы</button>
      ${topics.map(topic => `
        <button class="chip ${state.topic === topic ? 'active' : ''}" onclick="setTopic('${escapeHtml(topic)}')">${topic}</button>
      `).join('')}
    </div>
  `;
}

function progressLine(stat) {
  const pct = stat.total ? Math.round(stat.learned / stat.total * 100) : 0;
  return `
    <div class="progress-bar" title="Выучено ${stat.learned} из ${stat.total}">
      <div class="progress-fill" style="width:${pct}%"></div>
    </div>
    <p class="progress-text">Выучено ${stat.learned} из ${stat.total} · в работе ${stat.learning} · осталось ${stat.left}</p>
  `;
}

/* ---------- Home ---------- */
function renderHome() {
  const stat = statsFor('all');
  const pct = stat.total ? Math.round(stat.learned / stat.total * 100) : 0;
  return `
    <section class="hero">
      <h1>Готовься к сессии по билетам</h1>
      <p>Четыре предмета. Теория лежит в <code>data/theory</code> — по файлу на предмет, билет к билету. Рандом берёт то, что ещё не выучено.</p>
    </section>
    <div class="progress-bar"><div class="progress-fill" style="width:${pct}%"></div></div>
    <p class="progress-text">Выучено ${stat.learned} из ${stat.total} билетов (${pct}%). В работе ${stat.learning}, осталось ${stat.left}.</p>
    <div class="subjects-grid">
      ${state.data.subjects.map(s => {
        const st = statsFor(s.id);
        const p = st.total ? Math.round(st.learned / st.total * 100) : 0;
        return `
          <div class="subject-card" onclick="openSubject('${s.id}')">
            <div class="subject-icon">${s.icon || '📘'}</div>
            <div class="subject-card-body">
              <div class="subject-title">${s.title}</div>
              <div class="subject-desc">${s.description || ''}</div>
              <div class="progress-bar thin"><div class="progress-fill" style="width:${p}%"></div></div>
              <div class="subject-meta">${st.learned}/${st.total} выучено · осталось ${st.left}</div>
            </div>
          </div>
        `;
      }).join('')}
    </div>
  `;
}

/* ---------- Base ---------- */
function renderBase() {
  const cats = [...new Set(state.data.base.map(t => t.category))];
  const list = state.baseCategory === 'all'
    ? state.data.base
    : state.data.base.filter(t => t.category === state.baseCategory);
  const done = list.filter(t => isDone('base', t.id)).length;

  return `
    <h2 class="section-title">База перед билетами</h2>
    <p class="hint">Короткие формулы по всем экзаменам. Отмечай тему, когда формулы уже узнаёшь без подсказки. Сейчас отмечено ${done} из ${list.length} в этом списке.</p>
    <div class="filter">
      <button class="chip ${state.baseCategory === 'all' ? 'active' : ''}" onclick="setBaseCategory('all')">Все</button>
      ${cats.map(c => `
        <button class="chip ${state.baseCategory === c ? 'active' : ''}" onclick="setBaseCategory('${c}')">${c}</button>
      `).join('')}
    </div>
    <div class="base-list">
      ${list.map(topic => renderBaseTopic(topic)).join('')}
    </div>
  `;
}

function renderBaseTopic(t) {
  const done = isDone('base', t.id);
  const tasks = state.data.baseTasks.filter(x => x.topicId === t.id);
  return `
    <details class="base-card ${done ? 'done' : ''}" id="base-${t.id}">
      <summary>
        <label class="checkbox" onclick="event.stopPropagation()">
          <input type="checkbox" ${done ? 'checked' : ''} onchange="toggleDone('base', '${t.id}')">
          <span class="checkmark"></span>
        </label>
        <div class="base-card-head">
          <div class="base-cat">${t.category}</div>
          <div class="base-title">${t.title}</div>
        </div>
      </summary>
      <div class="base-body">
        <div class="base-content">${t.content}</div>
        ${t.graph ? `<canvas class="graph-canvas" data-graph="${t.graph}"></canvas>` : ''}
        ${tasks.length ? `
          <details class="tasks-block">
            <summary>Задания (${tasks.length})</summary>
            ${tasks.map(task => `
              <div class="task">
                <div class="task-q">${task.question}</div>
                <button class="btn-mini" onclick="revealTask('${task.id}')">Показать ответ</button>
                <div class="task-a" id="task-${task.id}" style="display:none">${task.answer}</div>
              </div>
            `).join('')}
          </details>
        ` : ''}
      </div>
    </details>
  `;
}

function setBaseCategory(cat) { state.baseCategory = cat; render(); }
function revealTask(id) {
  const el = document.getElementById(`task-${id}`);
  if (el) el.style.display = 'block';
}

/* ---------- Tickets ---------- */
function filteredTickets() {
  return state.data.tickets.filter(t => {
    if (state.subject !== 'all' && t.subjectId !== state.subject) return false;
    if (state.topic !== 'all' && t.topic !== state.topic) return false;
    const status = ticketStatus(t.id);
    if (state.ticketFilter === 'left' && status === 'learned') return false;
    if (state.ticketFilter === 'fresh' && status) return false;
    if (state.ticketFilter === 'learning' && status !== 'learning') return false;
    if (state.ticketFilter === 'learned' && status !== 'learned') return false;
    return true;
  });
}

function renderTickets() {
  const list = filteredTickets();
  const stat = statsFor(state.subject);
  const filters = [
    ['all', 'Все'],
    ['left', 'Не выученные'],
    ['fresh', 'Не начатые'],
    ['learning', 'В работе'],
    ['learned', 'Выученные'],
  ];
  return `
    <h2 class="section-title">Билеты</h2>
    <p class="hint">«В работе» — билет уже разбирал. «Выучен» — можно ответить без конспекта. Повторное нажатие той же кнопки снимает отметку.</p>
    ${progressLine(stat)}
    ${renderTopicFilter()}
    <div class="filter">
      ${filters.map(([id, label]) => `
        <button class="chip ${state.ticketFilter === id ? 'active' : ''}" onclick="setTicketFilter('${id}')">${label}</button>
      `).join('')}
    </div>
    ${list.length === 0 ? '<p class="empty">В этом фильтре билетов нет.</p>' : `
      <div class="tickets-list">
        ${list.map(t => renderTicketCard(t)).join('')}
      </div>
    `}
  `;
}

function renderTicketCard(t) {
  const status = ticketStatus(t.id);
  const theory = theoryFor(t);
  const open = state.openTicket === t.id;
  const sub = subjectById(t.subjectId);
  return `
    <details class="ticket-card ${status}" ${open ? 'open' : ''}>
      <summary>
        <div class="ticket-summary">
          <div>
            <div class="ticket-num">Билет ${t.number}${state.subject === 'all' ? ` · ${sub ? sub.title : ''}` : ''}</div>
            <div class="ticket-topic">${t.topic}</div>
          </div>
          <span class="badge ${status || 'fresh'}">${statusLabel(status)}</span>
        </div>
      </summary>
      <div class="ticket-body">
        <div class="ticket-questions">
          ${t.questions.length === 1 ? `<div>${t.questions[0]}</div>` : `<ol>${t.questions.map(q => `<li>${q}</li>`).join('')}</ol>`}
        </div>
        <div class="status-row">
          <button class="btn-mini ${status === 'learning' ? 'active' : ''}" onclick="setTicketStatus('${t.id}', 'learning')">В работе</button>
          <button class="btn-mini ${status === 'learned' ? 'active' : ''}" onclick="setTicketStatus('${t.id}', 'learned')">Выучен</button>
        </div>
        <div class="theory-content base-content">
          ${theory && theory.content
            ? theory.content
            : `<p class="empty">Теории пока нет. Допиши поле content у билета ${t.number} в файле data/theory/${t.subjectId}.json.</p>`}
        </div>
      </div>
    </details>
  `;
}

function setTicketFilter(id) { state.ticketFilter = id; render(); }
function setTopic(topic) { state.topic = topic; render(); }

/* ---------- Practice ---------- */
function renderPractice() {
  const tasks = state.data.questions.filter(q => state.subject === 'all' || q.subjectId === state.subject)
    .filter(q => state.topic === 'all' || q.topic === state.topic);
  const tests = state.data.tests.filter(t => state.subject === 'all' || t.subjectId === state.subject)
    .filter(t => state.topic === 'all' || t.topic === state.topic);
  const done = tasks.filter(q => isDone('practice', q.id)).length;

  return `
    <h2 class="section-title">Практика</h2>
    <p class="hint">Свои задачи с ответом и подборки тестов из интернета. Сейчас тесты собраны по алгебре и математическому анализу.</p>
    ${renderTopicFilter()}
    <div class="random-tabs">
      <button class="tab-btn ${state.practiceKind === 'tasks' ? 'active' : ''}" onclick="setPracticeKind('tasks')">Задачи (${done}/${tasks.length})</button>
      <button class="tab-btn ${state.practiceKind === 'tests' ? 'active' : ''}" onclick="setPracticeKind('tests')">Тесты в интернете (${tests.length})</button>
    </div>
    ${state.practiceKind === 'tasks' ? renderPracticeTasks(tasks) : renderExternalTests(tests)}
  `;
}

function renderPracticeTasks(list) {
  if (!list.length) return '<p class="empty">Для этого фильтра задач пока нет.</p>';
  return `
    <div class="practice-list">
      ${list.map((q, i) => {
        const done = isDone('practice', q.id);
        const sub = subjectById(q.subjectId);
        return `
          <div class="practice-card ${done ? 'done' : ''}">
            <div class="practice-head">
              <label class="checkbox">
                <input type="checkbox" ${done ? 'checked' : ''} onchange="toggleDone('practice', '${q.id}')">
                <span class="checkmark"></span>
              </label>
              <div>
                <div class="ticket-topic">${sub ? sub.title : ''} · ${q.topic}</div>
                <div class="practice-q">${i + 1}. ${q.text}</div>
              </div>
            </div>
            <button class="btn-mini" onclick="showAnswer('${q.id}')">Показать ответ</button>
            <div class="practice-answer" id="ans-${q.id}" style="display:none">${q.answer}</div>
          </div>
        `;
      }).join('')}
    </div>
  `;
}

function renderExternalTests(list) {
  if (!list.length) return '<p class="empty">Для геометрии и программирования внешние тесты ещё не подобраны.</p>';
  const kindName = { test: 'тест', practice: 'тренажёр', course: 'курс' };
  return `
    <div class="practice-list">
      ${list.map(t => {
        const sub = subjectById(t.subjectId);
        return `
          <a class="test-card" href="${t.url}" target="_blank" rel="noopener">
            <div class="ticket-topic">${sub ? sub.title : ''} · ${t.topic} · ${kindName[t.kind] || t.kind}</div>
            <div class="test-title">${t.title}</div>
            <p>${t.note}</p>
          </a>
        `;
      }).join('')}
    </div>
  `;
}

function setPracticeKind(kind) { state.practiceKind = kind; render(); }

/* ---------- Tasks (задачник) ---------- */
const TASK_LEVELS = [
  ['базовый', 'Базовый'],
  ['средний', 'Средний'],
  ['повышенный', 'Повышенный'],
  ['олимпиадный', 'Олимпиадный'],
];

function taskSubjects() {
  return [...new Set(state.data.tasks.map(t => t.subjectId))];
}

function taskTickets() {
  return [...new Set(state.data.tasks
    .filter(t => state.subject === 'all' || t.subjectId === state.subject)
    .map(t => t.ticketNumber)
    .filter(n => n != null))]
    .sort((a, b) => Number(a) - Number(b));
}

function filteredTasks() {
  return state.data.tasks
    .filter(t => state.subject === 'all' || t.subjectId === state.subject)
    .filter(t => state.taskLevel === 'all' || t.level === state.taskLevel)
    .filter(t => state.taskTicket === 'all' || String(t.ticketNumber) === String(state.taskTicket))
    .sort((a, b) => (Number(a.ticketNumber) || 0) - (Number(b.ticketNumber) || 0)
      || String(a.id).localeCompare(String(b.id)));
}

function renderTasks() {
  const list = filteredTasks();
  const tickets = taskTickets();
  const levelCount = lvl => state.data.tasks.filter(t =>
    (state.subject === 'all' || t.subjectId === state.subject) && t.level === lvl).length;

  return `
    <h2 class="section-title">Задачник</h2>
    <p class="hint">Подборка заданий по билетам, разбитая по уровням сложности. К каждой задаче — ответ, способ решения и похожие задачи для самостоятельного разбора. Матанализ — по сборнику Демидовича, алгебра — по подборке Беловой О.О.</p>
    <div class="filter">
      <button class="chip ${state.taskLevel === 'all' ? 'active' : ''}" onclick="setTaskLevel('all')">Все уровни</button>
      ${TASK_LEVELS.map(([id, label]) => `
        <button class="chip ${state.taskLevel === id ? 'active' : ''}" onclick="setTaskLevel('${id}')">${label} (${levelCount(id)})</button>
      `).join('')}
    </div>
    ${tickets.length ? `
      <div class="filter">
        <button class="chip ${state.taskTicket === 'all' ? 'active' : ''}" onclick="setTaskTicket('all')">Все билеты</button>
        ${tickets.map(n => `
          <button class="chip ${String(state.taskTicket) === String(n) ? 'active' : ''}" onclick="setTaskTicket('${n}')">Билет ${n}</button>
        `).join('')}
      </div>
    ` : ''}
    ${list.length === 0
      ? '<p class="empty">Для этого фильтра заданий нет. Задачник наполняется по билетам; выбери другой билет или уровень.</p>'
      : `<div class="tasks-list">${list.map(t => renderTaskCard(t)).join('')}</div>`}
  `;
}

function renderTaskCard(t) {
  const sub = subjectById(t.subjectId);
  const solved = isDone('practice', t.id);
  const similar = t.similar || [];
  return `
    <details class="task-card ${solved ? 'done' : ''}" id="taskcard-${t.id}">
      <summary>
        <span class="level-badge level-${t.level}">${t.level}</span>
        <div class="task-card-head">
          <div class="task-card-title">${sub ? sub.title : ''}${t.ticketNumber ? ` · билет ${t.ticketNumber}` : ''} · ${t.topic}</div>
          <div class="task-card-source">${t.source || ''}</div>
        </div>
      </summary>
      <div class="task-body">
        <label class="checkbox task-solved">
          <input type="checkbox" ${solved ? 'checked' : ''} onchange="toggleDone('practice', '${t.id}')">
          <span class="checkmark"></span>
          <span>Решено</span>
        </label>
        <div class="practice-q">${t.problem}</div>
        <button class="btn-mini" onclick="showAnswer('${t.id}')">Показать ответ и решение</button>
        <div class="practice-answer" id="ans-${t.id}" style="display:none">
          <div class="task-answer-line"><b>Ответ.</b> ${t.answer}</div>
          <div class="task-solution"><b>Решение.</b> ${t.solution}</div>
        </div>
        ${similar.length ? `
          <details class="tasks-block">
            <summary>Похожие задачи для самостоятельного разбора (${similar.length})</summary>
            <ol class="similar-list">${similar.map(s => `<li>${s}</li>`).join('')}</ol>
          </details>
        ` : ''}
      </div>
    </details>
  `;
}

function setTaskLevel(id) { state.taskLevel = id; render(); }
function setTaskTicket(id) { state.taskTicket = id; render(); }

/* ---------- Progress ---------- */
function renderProgress() {
  const all = statsFor('all');
  return `
    <h2 class="section-title">Прогресс по билетам</h2>
    <p class="hint">«Осталось» — всё, что ещё не отмечено как выученное, включая билеты в работе.</p>
    ${progressLine(all)}
    <div class="progress-grid">
      ${state.data.subjects.map(s => renderSubjectProgress(s)).join('')}
    </div>
  `;
}

function renderSubjectProgress(s) {
  const stat = statsFor(s.id);
  const pct = stat.total ? Math.round(stat.learned / stat.total * 100) : 0;
  const topics = topicsOf(s.id);
  return `
    <section class="progress-card">
      <div class="progress-card-head">
        <div>
          <div class="subject-title">${s.icon} ${s.title}</div>
          <div class="subject-meta">${stat.learned} выучено · ${stat.learning} в работе · ${stat.left} осталось</div>
        </div>
        <button class="btn-mini" onclick="openSubject('${s.id}')">К билетам</button>
      </div>
      <div class="progress-bar thin"><div class="progress-fill" style="width:${pct}%"></div></div>
      <div class="topic-stats">
        ${topics.map(topic => {
          const list = state.data.tickets.filter(t => t.subjectId === s.id && t.topic === topic);
          const learned = list.filter(t => ticketStatus(t.id) === 'learned').length;
          return `
            <button class="topic-stat" onclick="openTopic('${s.id}', '${escapeHtml(topic)}')">
              <span>${topic}</span>
              <b>${learned}/${list.length}</b>
            </button>
          `;
        }).join('')}
      </div>
    </section>
  `;
}

/* ---------- Random ---------- */
function randomPool() {
  let pool = ticketsOf(state.subject);
  if (state.randomTopic !== 'all') pool = pool.filter(t => t.topic === state.randomTopic);
  if (state.randomPool === 'left') pool = pool.filter(t => ticketStatus(t.id) !== 'learned');
  if (state.randomPool === 'fresh') pool = pool.filter(t => !ticketStatus(t.id));
  if (state.randomPool === 'learning') pool = pool.filter(t => ticketStatus(t.id) === 'learning');
  if (state.randomPool === 'learned') pool = pool.filter(t => ticketStatus(t.id) === 'learned');
  return pool;
}

function renderRandom() {
  const pool = randomPool();
  const topics = topicsOf(state.subject);
  const stat = statsFor(state.subject === 'all' ? 'all' : state.subject);
  const modes = [
    ['left', 'Не выученные'],
    ['fresh', 'Не начатые'],
    ['learning', 'Только в работе'],
    ['learned', 'Только выученные'],
    ['all', 'Все билеты'],
  ];
  let resultHtml = '';
  if (state.randomResult) {
    const r = state.randomResult;
    const fresh = state.data.tickets.find(t => t.id === r.id) || r;
    const status = ticketStatus(fresh.id);
    const theory = theoryFor(fresh);
    const sub = subjectById(fresh.subjectId);
    resultHtml = `
      <div class="random-result">
        <div class="random-label">${sub ? sub.title : ''} · билет ${fresh.number}</div>
        <div class="ticket-topic">${fresh.topic} · ${statusLabel(status)}</div>
        <div class="random-q">${fresh.questions.join('<br>')}</div>
        <div class="status-row">
          <button class="btn-mini ${status === 'learning' ? 'active' : ''}" onclick="setTicketStatus('${fresh.id}', 'learning')">В работе</button>
          <button class="btn-mini ${status === 'learned' ? 'active' : ''}" onclick="setTicketStatus('${fresh.id}', 'learned')">Выучен</button>
          <button class="btn-mini" onclick="pickRandom()">Следующий</button>
        </div>
        <details open class="theory-fold">
          <summary>Теория к билету</summary>
          <div class="theory-content base-content">
            ${theory && theory.content
              ? theory.content
              : `Теории пока нет. Файл: data/theory/${fresh.subjectId}.json, билет ${fresh.number}.`}
          </div>
        </details>
      </div>
    `;
  }

  return `
    <h2 class="section-title">Случайный билет</h2>
    <p class="hint">Выбери колоду и тяни билет. «Только выученные» — чтобы повторить уже пройденное, «Не выученные» — по умолчанию. Тема сужает колоду.</p>
    ${progressLine(stat)}
    <div class="filter">
      ${modes.map(([id, label]) => `
        <button class="chip ${state.randomPool === id ? 'active' : ''}" onclick="setRandomPool('${id}')">${label}</button>
      `).join('')}
    </div>
    <label class="select-label">Тема
      <select onchange="setRandomTopic(this.value)">
        <option value="all" ${state.randomTopic === 'all' ? 'selected' : ''}>Все темы предмета</option>
        ${topics.map(topic => `<option value="${escapeHtml(topic)}" ${state.randomTopic === topic ? 'selected' : ''}>${topic}</option>`).join('')}
      </select>
    </label>
    <button class="btn-primary big" onclick="pickRandom()" ${pool.length ? '' : 'disabled'}>
      Тянуть билет · в колоде ${pool.length}
    </button>
    ${pool.length === 0 ? '<p class="empty">В этой колоде пусто. Смени фильтр или сними отметку «выучен».</p>' : ''}
    ${resultHtml}
  `;
}

function setRandomPool(mode) {
  state.randomPool = mode;
  state.randomResult = null;
  render();
}
function setRandomTopic(topic) {
  state.randomTopic = topic;
  state.randomResult = null;
  render();
}
function pickRandom() {
  const pool = randomPool();
  if (!pool.length) {
    state.randomResult = null;
    render();
    return;
  }
  const recent = state.randomHistory.slice(-5);
  let candidates = pool.filter(x => !recent.includes(x.id));
  if (!candidates.length) candidates = pool;
  const pick = candidates[Math.floor(Math.random() * candidates.length)];
  state.randomResult = pick;
  state.randomHistory.push(pick.id);
  if (state.randomHistory.length > 30) state.randomHistory.shift();
  const status = ticketStatus(pick.id);
  if (!status) setTicketStatus(pick.id, 'learning');
  else render();
}

/* ---------- Notes ---------- */
function renderNotes() {
  const notes = getNotes();
  const editing = state.editingNoteId ? notes.find(n => n.id === state.editingNoteId) : null;
  return `
    <h2 class="section-title">Конспект</h2>
    <p class="hint">Поддерживается LaTeX: <code>$x^2$</code> в строке, <code>$$\\int_0^1 x\\,dx$$</code> отдельным блоком.</p>
    ${editing ? renderNoteEditor(editing) : `
      <button class="btn-primary" onclick="newNote()">Новый конспект</button>
      <div class="notes-list">
        ${notes.length === 0 ? '<p class="empty">Пока нет конспектов.</p>' : notes.map(n => `
          <div class="note-card">
            <div class="note-title">${escapeHtml(n.title) || 'Без названия'}</div>
            <div class="note-preview">${escapeHtml(n.content).slice(0, 120)}</div>
            <div class="note-actions">
              <button class="btn-mini" onclick="editNote('${n.id}')">Открыть</button>
              <button class="btn-mini danger" onclick="deleteNote('${n.id}')">Удалить</button>
            </div>
          </div>
        `).join('')}
      </div>
    `}
  `;
}

function renderNoteEditor(note) {
  return `
    <div class="note-editor">
      <input id="note-title" class="note-input" placeholder="Название" value="${escapeHtml(note.title || '')}">
      <textarea id="note-content" class="note-textarea" placeholder="Текст с формулами">${escapeHtml(note.content || '')}</textarea>
      <div class="note-preview-block">
        <div class="preview-label">Предпросмотр</div>
        <div id="note-preview" class="base-content">${note.content || ''}</div>
      </div>
      <div class="note-actions">
        <button class="btn-primary" onclick="saveNote()">Сохранить</button>
        <button class="btn-mini" onclick="cancelNote()">Отмена</button>
      </div>
    </div>
  `;
}

function newNote() {
  const notes = getNotes();
  const id = Date.now().toString(36);
  notes.push({ id, title: '', content: '' });
  saveNotes(notes);
  state.editingNoteId = id;
  render();
}
function editNote(id) { state.editingNoteId = id; render(); }
function cancelNote() { state.editingNoteId = null; render(); }
function saveNote() {
  const notes = getNotes();
  const note = notes.find(n => n.id === state.editingNoteId);
  if (!note) return;
  note.title = document.getElementById('note-title').value;
  note.content = document.getElementById('note-content').value;
  saveNotes(notes);
  state.editingNoteId = null;
  render();
}
function deleteNote(id) {
  if (!confirm('Удалить конспект?')) return;
  saveNotes(getNotes().filter(n => n.id !== id));
  render();
}

/* ---------- Graphs ---------- */
function renderGraphs() {
  const cats = [...new Set(state.data.graphs.map(g => g.category))];
  const list = state.graphCategory === 'all'
    ? state.data.graphs
    : state.data.graphs.filter(g => g.category === state.graphCategory);

  return `
    <h2 class="section-title">Графики элементарных функций</h2>
    <p class="hint">Область определения, область значений, чётность, монотонность, асимптоты и производная.</p>
    <div class="filter">
      <button class="chip ${state.graphCategory === 'all' ? 'active' : ''}" onclick="setGraphCategory('all')">Все (${state.data.graphs.length})</button>
      ${cats.map(c => {
        const n = state.data.graphs.filter(g => g.category === c).length;
        return `<button class="chip ${state.graphCategory === c ? 'active' : ''}" onclick="setGraphCategory('${c}')">${c} (${n})</button>`;
      }).join('')}
    </div>
    ${list.length === 0 ? '<p class="empty">Здесь пока пусто.</p>' : `
      <div class="graphs-grid">
        ${list.map(g => renderGraphCard(g)).join('')}
      </div>
    `}
  `;
}

function renderGraphCard(g) {
  const p = g.properties;
  return `
    <div class="graph-card">
      <div class="graph-header">
        <div class="graph-title">${g.formula}</div>
        <div class="graph-cat">${g.category}</div>
      </div>
      <canvas class="graph-canvas" data-graph="${g.graph}"></canvas>
      <table class="graph-props">
        <tr><td>D(y)</td><td>${p.domain}</td></tr>
        <tr><td>E(y)</td><td>${p.range}</td></tr>
        <tr><td>Чётность</td><td>${p.parity}</td></tr>
        <tr><td>Период</td><td>${p.period}</td></tr>
        <tr><td>Монотонность</td><td>${p.monotonicity}</td></tr>
        <tr><td>Нули</td><td>${p.zeros}</td></tr>
        <tr><td>Асимптоты</td><td>${p.asymptotes}</td></tr>
        <tr><td>Производная</td><td>${p.derivative}</td></tr>
      </table>
    </div>
  `;
}

function setGraphCategory(cat) {
  state.graphCategory = cat;
  render();
}

/* ---------- Actions ---------- */
function openSubject(id) {
  state.subject = id;
  state.topic = 'all';
  state.view = 'tickets';
  state.openMenu = id;
  render();
}

function openTopic(subjectId, topic) {
  state.subject = subjectId;
  state.topic = topic;
  state.view = 'tickets';
  state.ticketFilter = 'all';
  state.openMenu = subjectId;
  render();
}

function showAnswer(id) {
  const el = document.getElementById(`ans-${id}`);
  if (el) el.style.display = 'block';
}

function attachNotesPreview() {
  const ta = document.getElementById('note-content');
  const preview = document.getElementById('note-preview');
  if (!ta || !preview) return;
  ta.addEventListener('input', () => {
    preview.innerHTML = ta.value;
    renderMath();
  });
}

function render() {
  const app = document.getElementById('app');
  const views = {
    base: renderBase,
    tickets: renderTickets,
    practice: renderPractice,
    tasks: renderTasks,
    notes: renderNotes,
    graphs: renderGraphs,
    random: renderRandom,
    progress: renderProgress,
    home: renderHome,
  };
  app.innerHTML = (views[state.view] || renderHome)();
  const nav = document.getElementById('sidebarNav');
  if (nav) nav.innerHTML = renderSidebar();
  renderMath();
  document.querySelectorAll('canvas.graph-canvas').forEach(cv => {
    if (typeof drawGraph === 'function') drawGraph(cv, cv.dataset.graph);
  });
  attachNotesPreview();
}

async function init() {
  try {
    await loadData();
  } catch (err) {
    document.getElementById('app').innerHTML = `<p class="error">Не удалось загрузить данные. Открой сайт через локальный сервер, а не двойным щелчком по файлу. ${escapeHtml(err.message)}</p>`;
    return;
  }
  updateThemeButton();
  render();
}

window.addEventListener('load', () => {
  setTimeout(init, 50);
});
