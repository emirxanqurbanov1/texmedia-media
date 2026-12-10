import express from 'express';
import http from 'node:http';
import path from 'node:path';
import fs from 'node:fs';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { DatabaseSync } from 'node:sqlite';
import { Server } from 'socket.io';
import bcrypt from 'bcryptjs';
import jwt from 'jsonwebtoken';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PORT = Number(process.env.PORT) || 3000;
const DATA_DIR = process.env.DATA_DIR || path.join(__dirname, 'data');
fs.mkdirSync(DATA_DIR, { recursive: true });

// ---------- Gizli açar (JWT) ----------
let SECRET = process.env.JWT_SECRET;
if (!SECRET) {
  const f = path.join(DATA_DIR, 'secret.key');
  if (!fs.existsSync(f)) fs.writeFileSync(f, crypto.randomBytes(48).toString('hex'));
  SECRET = fs.readFileSync(f, 'utf8').trim();
}

// ---------- Baza ----------
const db = new DatabaseSync(path.join(DATA_DIR, 'bina.db'));
db.exec(`
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS blocks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL UNIQUE,
  is_management INTEGER NOT NULL DEFAULT 0,
  sort INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  phone TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  block_id INTEGER NOT NULL REFERENCES blocks(id),
  apartment TEXT NOT NULL DEFAULT '',
  role TEXT NOT NULL DEFAULT 'resident',      -- resident | admin
  status TEXT NOT NULL DEFAULT 'pending',     -- pending | approved | rejected
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS messages (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  sender_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  to_block_id INTEGER REFERENCES blocks(id) ON DELETE CASCADE,
  to_user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
  body TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS idx_msg_block ON messages(to_block_id, id);
CREATE INDEX IF NOT EXISTS idx_msg_dm ON messages(sender_id, to_user_id, id);
`);

// İlk açılışda standart bloklar
if (db.prepare('SELECT COUNT(*) c FROM blocks').get().c === 0) {
  const ins = db.prepare('INSERT INTO blocks (name, is_management, sort) VALUES (?, ?, ?)');
  ins.run('Bina idarəsi', 1, 0);
  ins.run('A blok', 0, 1);
  ins.run('B blok', 0, 2);
  ins.run('C blok', 0, 3);
  db.prepare("INSERT OR IGNORE INTO settings VALUES ('building_name', 'Bizim bina')").run();
}

const getSetting = (k) => db.prepare('SELECT value FROM settings WHERE key = ?').get(k)?.value;
const publicUser = (u) => u && ({
  id: u.id, name: u.name, block_id: u.block_id, apartment: u.apartment,
  role: u.role, status: u.status,
});

// ---------- Tətbiq ----------
const app = express();
app.use(express.json({ limit: '50kb' }));
app.use(express.static(path.join(__dirname, 'public')));

const sign = (u) => jwt.sign({ uid: u.id }, SECRET, { expiresIn: '30d' });
function userFromToken(token) {
  try {
    const { uid } = jwt.verify(token, SECRET);
    return db.prepare('SELECT * FROM users WHERE id = ?').get(uid) || null;
  } catch { return null; }
}
function auth(req, res, next) {
  const token = (req.headers.authorization || '').replace(/^Bearer /, '');
  const u = userFromToken(token);
  if (!u) return res.status(401).json({ error: 'Giriş tələb olunur' });
  req.user = u;
  next();
}
const approved = (req, res, next) =>
  req.user.status === 'approved' ? next() : res.status(403).json({ error: 'Hesabınız hələ təsdiqlənməyib' });
const adminOnly = (req, res, next) =>
  req.user.role === 'admin' ? next() : res.status(403).json({ error: 'Yalnız admin üçün' });

const clean = (s, max) => String(s ?? '').trim().slice(0, max);

// Bina və bloklar: qeydiyyat formu üçün açıqdır
app.get('/api/building', (req, res) => {
  res.json({
    name: getSetting('building_name'),
    blocks: db.prepare('SELECT * FROM blocks ORDER BY sort, id').all(),
  });
});

app.post('/api/register', (req, res) => {
  const name = clean(req.body.name, 60);
  const phone = clean(req.body.phone, 30).replace(/[^\d+]/g, '');
  const password = String(req.body.password || '');
  const apartment = clean(req.body.apartment, 20);
  const block_id = Number(req.body.block_id);
  if (name.length < 2) return res.status(400).json({ error: 'Ad ən azı 2 hərf olmalıdır' });
  if (phone.length < 7) return res.status(400).json({ error: 'Telefon nömrəsi düzgün deyil' });
  if (password.length < 6) return res.status(400).json({ error: 'Şifrə ən azı 6 simvol olmalıdır' });
  if (!db.prepare('SELECT id FROM blocks WHERE id = ?').get(block_id))
    return res.status(400).json({ error: 'Blok seçin' });
  if (db.prepare('SELECT id FROM users WHERE phone = ?').get(phone))
    return res.status(409).json({ error: 'Bu nömrə ilə artıq qeydiyyat var' });

  // İlk qeydiyyatdan keçən şəxs avtomatik admin olur
  const first = db.prepare('SELECT COUNT(*) c FROM users').get().c === 0;
  const r = db.prepare(`INSERT INTO users (name, phone, password_hash, block_id, apartment, role, status)
                        VALUES (?, ?, ?, ?, ?, ?, ?)`)
    .run(name, phone, bcrypt.hashSync(password, 10), block_id, apartment,
         first ? 'admin' : 'resident', first ? 'approved' : 'pending');
  const u = db.prepare('SELECT * FROM users WHERE id = ?').get(r.lastInsertRowid);
  if (!first) io.to('admins').emit('pending:new');
  res.json({ token: sign(u), user: publicUser(u) });
});

app.post('/api/login', (req, res) => {
  const phone = clean(req.body.phone, 30).replace(/[^\d+]/g, '');
  const u = db.prepare('SELECT * FROM users WHERE phone = ?').get(phone);
  if (!u || !bcrypt.compareSync(String(req.body.password || ''), u.password_hash))
    return res.status(401).json({ error: 'Nömrə və ya şifrə yanlışdır' });
  res.json({ token: sign(u), user: publicUser(u) });
});

app.get('/api/me', auth, (req, res) => res.json({ user: publicUser(req.user) }));

// Bütün təsdiqlənmiş sakinlər (hər kəs hamını görür)
app.get('/api/residents', auth, approved, (req, res) => {
  res.json(db.prepare(`SELECT id, name, block_id, apartment, role FROM users
                       WHERE status = 'approved' ORDER BY name`).all());
});

const MSG_SELECT = `SELECT m.id, m.sender_id, m.to_block_id, m.to_user_id, m.body, m.created_at,
                    u.name AS sender_name, u.block_id AS sender_block_id, u.apartment AS sender_apartment
                    FROM messages m JOIN users u ON u.id = m.sender_id`;

app.get('/api/messages/block/:id', auth, approved, (req, res) => {
  const before = Number(req.query.before) || 1e15;
  const rows = db.prepare(`${MSG_SELECT} WHERE m.to_block_id = ? AND m.id < ? ORDER BY m.id DESC LIMIT 100`)
    .all(Number(req.params.id), before);
  res.json(rows.reverse());
});

app.get('/api/messages/user/:id', auth, approved, (req, res) => {
  const me = req.user.id, other = Number(req.params.id);
  const before = Number(req.query.before) || 1e15;
  const rows = db.prepare(`${MSG_SELECT}
      WHERE ((m.sender_id = ? AND m.to_user_id = ?) OR (m.sender_id = ? AND m.to_user_id = ?))
      AND m.id < ? ORDER BY m.id DESC LIMIT 100`).all(me, other, other, me, before);
  res.json(rows.reverse());
});

// ---------- Admin ----------
app.get('/api/admin/pending', auth, adminOnly, (req, res) => {
  res.json(db.prepare(`SELECT id, name, phone, block_id, apartment, created_at FROM users
                       WHERE status = 'pending' ORDER BY id`).all());
});

app.post('/api/admin/users/:id/status', auth, adminOnly, (req, res) => {
  const status = req.body.status;
  if (!['approved', 'rejected'].includes(status)) return res.status(400).json({ error: 'Yanlış status' });
  db.prepare("UPDATE users SET status = ? WHERE id = ? AND role != 'admin'").run(status, Number(req.params.id));
  io.emit('residents:changed');
  io.to(`user:${req.params.id}`).emit('me:changed');
  res.json({ ok: true });
});

app.post('/api/admin/users/:id/role', auth, adminOnly, (req, res) => {
  const role = req.body.role;
  if (!['admin', 'resident'].includes(role)) return res.status(400).json({ error: 'Yanlış rol' });
  if (Number(req.params.id) === req.user.id) return res.status(400).json({ error: 'Öz rolunuzu dəyişə bilməzsiniz' });
  db.prepare("UPDATE users SET role = ? WHERE id = ? AND status = 'approved'").run(role, Number(req.params.id));
  io.emit('residents:changed');
  io.to(`user:${req.params.id}`).emit('me:changed');
  res.json({ ok: true });
});

app.post('/api/admin/blocks', auth, adminOnly, (req, res) => {
  const name = clean(req.body.name, 40);
  if (!name) return res.status(400).json({ error: 'Blok adı boşdur' });
  try {
    const sort = db.prepare('SELECT COALESCE(MAX(sort),0)+1 s FROM blocks').get().s;
    db.prepare('INSERT INTO blocks (name, sort) VALUES (?, ?)').run(name, sort);
  } catch { return res.status(409).json({ error: 'Bu adda blok var' }); }
  io.emit('building:changed');
  res.json({ ok: true });
});

app.post('/api/admin/building', auth, adminOnly, (req, res) => {
  const name = clean(req.body.name, 60);
  if (!name) return res.status(400).json({ error: 'Ad boşdur' });
  db.prepare("INSERT OR REPLACE INTO settings VALUES ('building_name', ?)").run(name);
  io.emit('building:changed');
  res.json({ ok: true });
});

// ---------- Canlı mesajlar (Socket.IO) ----------
const server = http.createServer(app);
const io = new Server(server);

io.use((socket, next) => {
  const u = userFromToken(socket.handshake.auth?.token);
  if (!u) return next(new Error('unauthorized'));
  socket.data.uid = u.id;
  next();
});

io.on('connection', (socket) => {
  const uid = socket.data.uid;
  const u = db.prepare('SELECT * FROM users WHERE id = ?').get(uid);
  socket.join(`user:${uid}`);
  if (u.role === 'admin') socket.join('admins');
  if (u.status === 'approved') socket.join('building');

  socket.on('message:send', (payload, ack) => {
    const me = db.prepare('SELECT * FROM users WHERE id = ?').get(uid);
    const reply = typeof ack === 'function' ? ack : () => {};
    if (!me || me.status !== 'approved') return reply({ error: 'Hesab təsdiqlənməyib' });
    const body = clean(payload?.body, 2000);
    if (!body) return reply({ error: 'Mesaj boşdur' });

    let toBlock = null, toUser = null;
    if (payload.to_block_id) {
      toBlock = Number(payload.to_block_id);
      if (!db.prepare('SELECT id FROM blocks WHERE id = ?').get(toBlock)) return reply({ error: 'Blok tapılmadı' });
    } else if (payload.to_user_id) {
      toUser = Number(payload.to_user_id);
      const t = db.prepare("SELECT id FROM users WHERE id = ? AND status = 'approved'").get(toUser);
      if (!t || toUser === uid) return reply({ error: 'Sakin tapılmadı' });
    } else return reply({ error: 'Ünvan yoxdur' });

    const r = db.prepare('INSERT INTO messages (sender_id, to_block_id, to_user_id, body) VALUES (?, ?, ?, ?)')
      .run(uid, toBlock, toUser, body);
    const msg = db.prepare(`${MSG_SELECT} WHERE m.id = ?`).get(r.lastInsertRowid);
    if (toBlock) io.to('building').emit('message:new', msg);
    else io.to(`user:${uid}`).to(`user:${toUser}`).emit('message:new', msg);
    reply({ ok: true, message: msg });
  });
});

server.listen(PORT, () => console.log(`Bina sistemi işləyir: http://localhost:${PORT}`));
