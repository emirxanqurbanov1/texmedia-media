'use strict';
const $ = (s) => document.querySelector(s);
const el = (tag, cls, text) => {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text != null) e.textContent = text;
  return e;
};

const state = {
  token: localStorage.getItem('bina_token'),
  me: null,
  building: { name: '', blocks: [] },
  residents: [],
  current: null,          // { type: 'block'|'user', id }
  unread: {},             // 'block:3' | 'user:7' -> say
  socket: null,
};

async function api(path, opts = {}) {
  const res = await fetch(path, {
    method: opts.body ? 'POST' : 'GET',
    headers: {
      'Content-Type': 'application/json',
      ...(state.token ? { Authorization: 'Bearer ' + state.token } : {}),
    },
    body: opts.body ? JSON.stringify(opts.body) : undefined,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || 'Xəta baş verdi');
  return data;
}

const blockById = (id) => state.building.blocks.find((b) => b.id === id);
const userById = (id) => state.residents.find((u) => u.id === id);
const blockName = (id) => blockById(id)?.name || '';
const show = (id) => {
  for (const v of ['#auth-view', '#pending-view', '#app-view']) $(v).classList.toggle('hidden', v !== id);
};

// ---------- Başlanğıc ----------
async function boot() {
  state.building = await api('/api/building');
  document.title = state.building.name;
  $('#auth-building').textContent = state.building.name;
  fillBlockSelect();

  if (!state.token) return show('#auth-view');
  try {
    state.me = (await api('/api/me')).user;
  } catch {
    return logout();
  }
  connectSocket();
  if (state.me.status !== 'approved') return showPending();
  await enterApp();
}

function showPending() {
  const rejected = state.me.status === 'rejected';
  $('#pending-view h1').textContent = rejected ? 'Qeydiyyat rədd edildi' : 'Təsdiq gözlənilir';
  $('#pending-view p').textContent = rejected
    ? 'Bina idarəsi qeydiyyatınızı təsdiqləmədi. Ətraflı məlumat üçün idarə ilə əlaqə saxlayın.'
    : 'Qeydiyyatınız qəbul edildi. Bina idarəsi təsdiqlədikdən sonra mesajlaşa biləcəksiniz.';
  show('#pending-view');
}

function fillBlockSelect() {
  const sel = $('#register-form select[name=block_id]');
  sel.innerHTML = '';
  for (const b of state.building.blocks) {
    const o = el('option', null, b.name);
    o.value = b.id;
    sel.append(o);
  }
}

async function enterApp() {
  show('#app-view');
  state.residents = await api('/api/residents');
  $('#building-name').textContent = state.building.name;
  const myBlock = blockName(state.me.block_id);
  $('#me-line').textContent = `${state.me.name} · ${myBlock}${state.me.apartment ? ', mənzil ' + state.me.apartment : ''}`;
  $('#admin-section').classList.toggle('hidden', state.me.role !== 'admin');
  renderSidebar();
  if (state.me.role === 'admin') refreshPendingBadge();
  if (!state.current) openChat('block', state.me.block_id);
}

// ---------- Socket ----------
function connectSocket() {
  if (state.socket) state.socket.disconnect();
  state.socket = io({ auth: { token: state.token } });
  state.socket.on('message:new', onMessage);
  state.socket.on('me:changed', async () => {
    state.me = (await api('/api/me')).user;
    connectSocket();
    if (state.me.status === 'approved') enterApp();
    else showPending();
  });
  state.socket.on('residents:changed', async () => {
    if (state.me?.status !== 'approved') return;
    state.residents = await api('/api/residents');
    renderSidebar();
    if ($('#admin-dialog').open) renderAdmin();
  });
  state.socket.on('building:changed', async () => {
    state.building = await api('/api/building');
    fillBlockSelect();
    if (state.me?.status === 'approved') { $('#building-name').textContent = state.building.name; renderSidebar(); }
  });
  state.socket.on('pending:new', refreshPendingBadge);
}

function onMessage(m) {
  let key;
  if (m.to_block_id) key = 'block:' + m.to_block_id;
  else key = 'user:' + (m.sender_id === state.me.id ? m.to_user_id : m.sender_id);
  const cur = state.current && `${state.current.type}:${state.current.id}`;
  if (key === cur) {
    appendMessage(m, true);
  } else if (m.sender_id !== state.me.id) {
    state.unread[key] = (state.unread[key] || 0) + 1;
    renderSidebar();
  }
}

// ---------- Yan panel ----------
function renderSidebar() {
  const ul = $('#block-list');
  ul.innerHTML = '';
  for (const b of state.building.blocks) {
    const count = state.residents.filter((u) => u.block_id === b.id).length;
    const li = el('li', 'item' + (b.is_management ? ' mgmt' : ''));
    if (isCurrent('block', b.id)) li.classList.add('active');
    const left = el('div');
    left.append(el('div', null, (b.is_management ? '🏢 ' : '🏠 ') + b.name));
    left.append(el('div', 'sub', b.is_management ? 'Üst blok · müraciətlər' : `${count} sakin`));
    li.append(left);
    addBadge(li, 'block:' + b.id);
    li.onclick = () => openChat('block', b.id);
    ul.append(li);
  }

  const q = $('#resident-search').value.trim().toLowerCase();
  const box = $('#resident-list');
  box.innerHTML = '';
  for (const b of state.building.blocks) {
    const people = state.residents.filter((u) => u.block_id === b.id && u.id !== state.me.id &&
      (!q || u.name.toLowerCase().includes(q) || (u.apartment || '').includes(q)));
    if (!people.length) continue;
    box.append(el('div', 'group-title', b.name));
    for (const u of people) {
      const it = el('div', 'item');
      if (isCurrent('user', u.id)) it.classList.add('active');
      const left = el('div');
      left.append(el('div', null, u.name + (u.role === 'admin' ? ' ★' : '')));
      if (u.apartment) left.append(el('div', 'sub', 'Mənzil ' + u.apartment));
      it.append(left);
      addBadge(it, 'user:' + u.id);
      it.onclick = () => openChat('user', u.id);
      box.append(it);
    }
  }
}
const isCurrent = (t, id) => state.current?.type === t && state.current.id === id;
function addBadge(node, key) {
  if (state.unread[key]) node.append(el('span', 'badge', String(state.unread[key])));
}

// ---------- Çat ----------
async function openChat(type, id) {
  state.current = { type, id };
  delete state.unread[`${type}:${id}`];
  $('#app-view').classList.add('chat-open');
  renderSidebar();

  if (type === 'block') {
    const b = blockById(id);
    $('#chat-title').textContent = b.name;
    $('#chat-sub').textContent = b.is_management
      ? 'Bina idarəsinə müraciət. Bütün sakinlər görür.'
      : `${state.residents.filter((u) => u.block_id === id).length} sakin · bütün sakinlər görür`;
  } else {
    const u = userById(id);
    $('#chat-title').textContent = u?.name || 'Sakin';
    $('#chat-sub').textContent = `${blockName(u?.block_id)}${u?.apartment ? ', mənzil ' + u.apartment : ''} · şəxsi yazışma`;
  }

  const box = $('#messages');
  box.innerHTML = '';
  const list = await api(`/api/messages/${type}/${id}`);
  if (!isCurrent(type, id)) return;
  if (!list.length) box.append(el('div', 'empty', 'Hələ mesaj yoxdur. İlk mesajı siz yazın.'));
  lastDay = null;
  for (const m of list) appendMessage(m, false);
  box.scrollTop = box.scrollHeight;
  $('#send-input').focus();
}

const AZ_MONTHS = ['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avqust', 'sentyabr', 'oktyabr', 'noyabr', 'dekabr'];
let lastDay = null;
function appendMessage(m, scroll) {
  const box = $('#messages');
  box.querySelector('.empty')?.remove();
  const d = new Date(m.created_at);
  const day = `${d.getDate()} ${AZ_MONTHS[d.getMonth()]} ${d.getFullYear()}`;
  if (day !== lastDay) { box.append(el('div', 'day', day)); lastDay = day; }

  const mine = m.sender_id === state.me.id;
  const node = el('div', 'msg' + (mine ? ' mine' : ''));
  const meta = el('div', 'meta');
  meta.append(el('b', null, mine ? 'Siz' : m.sender_name));
  const where = blockName(m.sender_block_id) + (m.sender_apartment ? ', m. ' + m.sender_apartment : '');
  meta.append(document.createTextNode(` · ${where} · ${`${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`}`));
  node.append(meta, el('div', 'body', m.body));
  const nearBottom = box.scrollHeight - box.scrollTop - box.clientHeight < 120;
  box.append(node);
  if (scroll && (mine || nearBottom)) box.scrollTop = box.scrollHeight;
}

$('#send-form').addEventListener('submit', (e) => {
  e.preventDefault();
  const input = $('#send-input');
  const body = input.value.trim();
  if (!body || !state.current) return;
  const payload = { body, [state.current.type === 'block' ? 'to_block_id' : 'to_user_id']: state.current.id };
  state.socket.emit('message:send', payload, (r) => {
    if (r?.error) alert(r.error);
  });
  input.value = '';
  input.style.height = '';
});
$('#send-input').addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); $('#send-form').requestSubmit(); }
});
$('#send-input').addEventListener('input', (e) => {
  e.target.style.height = '';
  e.target.style.height = Math.min(e.target.scrollHeight, 140) + 'px';
});
$('#resident-search').addEventListener('input', renderSidebar);
$('#back').onclick = () => { $('#app-view').classList.remove('chat-open'); };

// ---------- Giriş / qeydiyyat ----------
document.querySelectorAll('.tab').forEach((t) => t.addEventListener('click', () => {
  document.querySelectorAll('.tab').forEach((x) => x.classList.toggle('active', x === t));
  $('#login-form').classList.toggle('hidden', t.dataset.tab !== 'login');
  $('#register-form').classList.toggle('hidden', t.dataset.tab !== 'register');
  $('#auth-error').textContent = '';
}));

async function handleAuth(form, path) {
  $('#auth-error').textContent = '';
  try {
    const data = await api(path, { body: Object.fromEntries(new FormData(form)) });
    state.token = data.token;
    localStorage.setItem('bina_token', data.token);
    form.reset();
    boot();
  } catch (err) {
    $('#auth-error').textContent = err.message;
  }
}
$('#login-form').addEventListener('submit', (e) => { e.preventDefault(); handleAuth(e.target, '/api/login'); });
$('#register-form').addEventListener('submit', (e) => { e.preventDefault(); handleAuth(e.target, '/api/register'); });

function logout() {
  localStorage.removeItem('bina_token');
  state.token = null; state.me = null; state.current = null; state.unread = {};
  state.socket?.disconnect();
  show('#auth-view');
}
document.querySelectorAll('.logout').forEach((b) => b.addEventListener('click', logout));

// ---------- Admin ----------
async function refreshPendingBadge() {
  if (state.me?.role !== 'admin') return;
  const list = await api('/api/admin/pending');
  const b = $('#pending-badge');
  b.textContent = list.length;
  b.classList.toggle('hidden', !list.length);
  if ($('#admin-dialog').open) renderAdmin();
}

async function renderAdmin() {
  const pending = await api('/api/admin/pending');
  const pl = $('#pending-list');
  pl.innerHTML = '';
  if (!pending.length) pl.append(el('div', 'muted', 'Gözləyən yoxdur.'));
  for (const p of pending) {
    const row = el('div', 'prow');
    const info = el('div');
    info.append(el('div', null, p.name));
    info.append(el('div', 'muted small', `${p.phone} · ${blockName(p.block_id)}${p.apartment ? ', mənzil ' + p.apartment : ''}`));
    const act = el('div', 'actions');
    const ok = el('button', 'ok', 'Təsdiqlə');
    const no = el('button', 'no', 'Rədd et');
    ok.onclick = () => setStatus(p.id, 'approved');
    no.onclick = () => setStatus(p.id, 'rejected');
    act.append(ok, no);
    row.append(info, act);
    pl.append(row);
  }

  $('#building-form [name=name]').value = state.building.name;

  const rl = $('#role-list');
  rl.innerHTML = '';
  for (const u of state.residents) {
    const row = el('div', 'prow');
    const info = el('div');
    info.append(el('div', null, u.name + (u.id === state.me.id ? ' (siz)' : '')));
    info.append(el('div', 'muted small', blockName(u.block_id) + (u.role === 'admin' ? ' · admin' : '')));
    row.append(info);
    if (u.id !== state.me.id) {
      const btn = el('button', null, u.role === 'admin' ? 'Adminlikdən çıxar' : 'Admin et');
      btn.onclick = async () => {
        await api(`/api/admin/users/${u.id}/role`, { body: { role: u.role === 'admin' ? 'resident' : 'admin' } });
      };
      row.append(btn);
    }
    rl.append(row);
  }
}
async function setStatus(id, status) {
  await api(`/api/admin/users/${id}/status`, { body: { status } });
  refreshPendingBadge();
}
$('#open-admin').onclick = () => { $('#admin-dialog').showModal(); renderAdmin(); };
$('#close-admin').onclick = () => $('#admin-dialog').close();
$('#building-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  try { await api('/api/admin/building', { body: Object.fromEntries(new FormData(e.target)) }); }
  catch (err) { alert(err.message); }
});
$('#block-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  try { await api('/api/admin/blocks', { body: Object.fromEntries(new FormData(e.target)) }); e.target.reset(); }
  catch (err) { alert(err.message); }
});

boot();
