// FMM BOT: the owner's private control panel in Telegram (@fcmobilemania_bot). Second file of the "FMM Monitor" project.
// A typed message, photo, voice or file = a job for Claude (like the old Instagram prompts); a message ending with ? = Gemini answers at once.
// Answers ONLY the owner (admin of the fan channel with his username); everyone else gets silence.
// Script properties: TELEGRAM_BOT_TOKEN (needed), GITHUB_TOKEN (for the CMT button), GEMINI_KEY (already there).
// Deploy as web app (run as me, access: anyone), then on the PC: python -m fmm.botlink connect <web app address>
// The cloud and the PC read pause / skip / codes / notes from doGet with a key made from the bot token (fmm/botlink.py).

var OWNER_NAME = 'nabilaraf41', CHANNEL = '@fcmobilemania', REPO = 'nabilaraf41/fmm-automation';
var MAIN = [['📊 Go', '📈 STATS'], ['👀 Preview', '💬 CMT'], ['⏭️ Skip', '⏸️ Pause'], ['📝 Note', '➕ More']];
var MORE = [['✅ CHK', '🗓️ BU', '🤝 IG'], ['📡 RADAR', '🎁 Add code', '🗒️ Jobs'], ['Start', 'All', 'Final'],
            ['YT', 'GRP', 'GRPS'], ['DM', 'CYCLE', 'SPON'], ['SAVE', '⬅️ Back']];
var JOBS = ['START', 'ALL', 'FINAL', 'YT', 'GRP', 'GRPS', 'DM', 'CYCLE', 'SPON', 'SAVE'];

function prop(k, v) { var P = PropertiesService.getScriptProperties(); if (v === undefined) return P.getProperty(k); P.setProperty(k, v); }
function botState() {
  var s = JSON.parse(prop('BOT') || '{}');
  ['skip', 'codes', 'notes', 'seen'].forEach(function (k) { s[k] = s[k] || []; });
  return s;
}
function botKey() {
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, 'fmm-bot:' + prop('TELEGRAM_BOT_TOKEN'))
    .map(function (b) { return ('0' + (b & 255).toString(16)).slice(-2); }).join('').slice(0, 40);
}
function tg(method, body) {
  return JSON.parse(UrlFetchApp.fetch('https://api.telegram.org/bot' + prop('TELEGRAM_BOT_TOKEN') + '/' + method,
    { method: 'post', contentType: 'application/json', payload: JSON.stringify(body), muteHttpExceptions: true }).getContentText());
}
function say(text, keys, inline) {
  var m = { chat_id: prop('OWNER_ID'), text: String(text).slice(0, 4000), link_preview_options: { is_disabled: true } };
  if (inline) m.reply_markup = { inline_keyboard: inline };
  else if (keys) m.reply_markup = { keyboard: keys, resize_keyboard: true, is_persistent: true };
  return tg('sendMessage', m);
}
function tellOwner(text, problems) {  // used by mail() in MONITOR.gs: every alert also comes here
  try {
    if (!prop('TELEGRAM_BOT_TOKEN') || !prop('OWNER_ID')) return;
    say(text);
    if (!problems) return;  // a real alert is also a job for Claude: the next "Final" fixes it
    var lock = LockService.getScriptLock(), mine = !lock.hasLock();
    if (mine) lock.waitLock(20000);
    try { var s = botState(); addNote(s, 'ALERT ' + problems); prop('BOT', JSON.stringify(s)); } finally { if (mine) lock.releaseLock(); }
  } catch (ex) { Logger.log('telegram skipped'); }
}
function isOwner(u) {
  if (!u || u.is_bot) return false;
  if (prop('OWNER_ID')) return String(u.id) == prop('OWNER_ID');
  if (String(u.username || '').toLowerCase() != OWNER_NAME) return false;
  var m = tg('getChatMember', { chat_id: CHANNEL, user_id: u.id });
  if (!m.ok || ['administrator', 'creator'].indexOf(m.result.status) < 0) return false;
  prop('OWNER_ID', String(u.id));
  return true;
}

// ---- time and plan ----
function bdt(ms, f) { return Utilities.formatDate(new Date(ms), 'Asia/Dhaka', f); }
function raw(f) {
  var r = UrlFetchApp.fetch(RAW.replace('posted.json', f) + '?t=' + Date.now(), { muteHttpExceptions: true });
  if (r.getResponseCode() != 200) throw new Error('file not ready: ' + f);
  return r.getContentText();
}
function ampm(hm) { var h = +hm.slice(0, 2); return (h % 12 || 12) + ':' + hm.slice(-2) + (h < 12 ? ' AM' : ' PM'); }
// plan text + "now" -> [{key: '2027-01-03-0700', day, time, what}] of every planned post still to come, `days` days ahead
function upcoming(plan, ms, days) {
  var out = [], now = bdt(ms, 'yyyy-MM-dd-HHmm');
  for (var i = 0; i < days; i++) {
    var t = ms + i * 864e5, part = plan.split('## ' + bdt(t, 'EEEE dd MMM'))[1];
    var rows = part ? part.split('\n## ')[0].match(/^\| \d\d:\d\d \|.*\|/gm) || [] :
      ['01:00', '04:00', '07:00', '10:00', '13:00', '16:00', '22:00'].map(function (x) { return '| ' + x + ' | planned post |'; });
    rows.forEach(function (r) {
      var c = r.split('|'), hm = c[1].trim(), key = bdt(t, 'yyyy-MM-dd') + '-' + hm.replace(':', '');
      if (key > now) out.push({ key: key, day: bdt(t, 'EEE d MMM'), time: ampm(hm), what: c.slice(2, -1).join('|').trim() });
    });
  }
  return out;
}
function nextPosts(n) {
  var s = botState(), plan = '';
  try { plan = raw('week_plan.md'); } catch (ex) { }
  return upcoming(plan, Date.now(), 2).filter(function (p) { return s.skip.indexOf(p.key) < 0; }).slice(0, n);
}
function keyText(k) { return ampm(k.slice(11, 13) + ':' + k.slice(13)) + ' on ' + k.slice(8, 10) + '/' + k.slice(5, 7); }

// ---- answers ----
function missing(e) {
  if (/_trial$/.test(e.type || '')) return [];
  var need = e.type == 'yt_stopgame' ? ['youtube'] : e.kind == 'reel' ? ['instagram', 'youtube'] : e.kind == 'long' ? ['facebook', 'youtube'] : ['instagram'];
  return need.filter(function (p) { return !e[p] && (e.skip || []).indexOf(p) < 0; });
}
function runs() {
  var h = { Accept: 'application/vnd.github+json' };
  if (prop('GITHUB_TOKEN')) h.Authorization = 'Bearer ' + prop('GITHUB_TOKEN');
  var r = UrlFetchApp.fetch('https://api.github.com/repos/' + REPO + '/actions/runs?per_page=15', { headers: h, muteHttpExceptions: true });
  return r.getResponseCode() == 200 ? JSON.parse(r.getContentText()).workflow_runs : null;
}
function cloudAge() { return (Date.now() - Date.parse(JSON.parse(raw('fb_views.json')).at)) / 36e5; }  // hours since the cloud last saved (every run)
function health() {  // -> [problem lines]
  var out = [], rs = runs(), log = JSON.parse(raw('posted.json')), ms = Date.now();
  if (!rs) { if (cloudAge() > 4) out.push('The cloud has saved nothing for over 4 hours'); }
  else {
    var bad = rs.filter(function (r) { return ['failure', 'timed_out', 'startup_failure'].indexOf(r.conclusion) >= 0; });
    if (bad.length) out.push(bad.length + ' of the last ' + rs.length + ' cloud runs failed');
    if (!rs.some(function (r) { return r.name == 'FMM hourly' && ms - Date.parse(r.created_at) < 2.5 * 3600e3; })) out.push('The cloud has not started for over 2 hours');
  }
  log.filter(function (e) { return ageMin(e, ms) < 1440; }).forEach(function (e) {
    var m = missing(e);
    if (m.length) out.push(ampm(e.at.slice(11, 16)) + ' ' + (e.type || 'code') + ' is not on ' + m.join(' + '));
  });
  return out;
}
function go() {
  var s = botState(), day = bdt(Date.now(), 'yyyy-MM-dd'), log = JSON.parse(raw('posted.json')), bad = health(), nx = nextPosts(3);
  var today = log.filter(function (e) { return e.at.slice(0, 10) == day && !/_trial$/.test(e.type || ''); });
  return (s.paused ? '⏸️ PAUSED: nothing posts until you tap Resume\n\n' : '🟢 Running\n\n') +
    'Posted today (' + today.length + '):\n' + (today.map(function (e) { return '• ' + ampm(e.at.slice(11, 16)) + ' ' + String(e.caption || e.type || 'code').split('\n')[0].slice(0, 60); }).join('\n') || 'nothing yet') +
    '\n\nNext:\n' + nx.map(function (p) { return '• ' + p.time + ' ' + p.what; }).join('\n') +
    '\n\n' + (bad.length ? '⚠️ ' + bad.join('\n⚠️ ') : '✅ No problems') + '\n📝 Jobs waiting for Claude: ' + s.notes.length;
}
function stats() {
  var v = JSON.parse(raw('daily_views.json')), f = JSON.parse(raw('social.json')).followers, d = Object.keys(v).sort(), n = d.length;
  var t = v[d[n - 1]], rep = raw('weekly_report.md'), c = function (x) { return Number(x || 0).toLocaleString('en-US'); };
  var rows = d.slice(-7).map(function (x, i, a) {
    var j = d.indexOf(x), y = j > 0 ? v[x].yt_total - v[d[j - 1]].yt_total : null;
    return x.slice(8) + '/' + x.slice(5, 7) + ': YT ' + (y === null ? '?' : c(y)) + ' · IG ' + (v[x].ig ? c(v[x].ig) : 'after 2 PM') + ' · FB ' + c(v[x].fb);
  });
  var top = (rep.split('## Top 5 posts')[1] || '').split('\n').filter(function (l) { return /^\d\./.test(l); }).join('\n');
  return '👥 Followers\nYouTube ' + c(f.youtube) + ' · Instagram ' + c(f.instagram) + ' · Facebook ' + c(f.facebook) +
    '\n\n👀 Views per day (today until ' + ampm(t.at) + ')\n' + rows.join('\n') + '\n\n🏆 Best posts, last weekly report\n' + top;
}
function partners() {
  var s = JSON.parse(raw('collab_stats.json')), L = [];
  Object.keys(s).forEach(function (n) {
    var a = 0, b = 0, o = s[n];
    if (n == '_status' || n == '_updated' || !o || typeof o != 'object') return;
    Object.keys(o).forEach(function (k) { if (Array.isArray(o[k]) && o[k].length == 2 && typeof o[k][0] == 'number') { a += o[k][0]; b += o[k][1]; } });
    if (b >= 3) L.push({ n: n, a: a, b: b, p: Math.round(100 * a / b) });
  });
  L.sort(function (x, y) { return y.p - x.p || y.b - x.b; });
  return '🤝 Instagram partners (accepted / invited)\n' + L.slice(0, 40).map(function (x) { return x.p + '%  ' + x.n + '  ' + x.a + '/' + x.b; }).join('\n');
}
function radar() {
  var p = raw('weekly_report.md').split(/^## /m).filter(function (x) { return /^(.*radar|.*outlier)/i.test(x.split('\n')[0]); })[0];
  return p ? '📡 ' + p.slice(0, 3500) + '\n\n(from the last Tuesday report)' : '📡 No radar list in the last report. Tap 📝 Note and write RADAR, and Claude makes a fresh one.';
}
function plan7() {
  var day = '', s = botState();
  return '🗓️ Plan\n' + upcoming(raw('week_plan.md'), Date.now(), 7).filter(function (p) { return p.what != 'planned post'; }).map(function (p) {
    var h = p.day != day ? '\n' + p.day + '\n' : ''; day = p.day;
    return h + p.time + ' ' + (s.skip.indexOf(p.key) >= 0 ? '❌ SKIPPED ' : '') + p.what.slice(0, 70);
  }).join('\n');
}
function ask(q) {  // free question -> Gemini, with our own numbers; it can only answer, never post
  var key = prop('GEMINI_KEY'), facts = '';
  try { facts = go() + '\n' + stats(); } catch (ex) { }
  var r = UrlFetchApp.fetch('https://generativelanguage.googleapis.com/v1beta/interactions', {
    method: 'post', contentType: 'application/json', headers: { 'x-goog-api-key': key }, muteHttpExceptions: true,
    payload: JSON.stringify({ model: MODELS[0], input: 'You help the owner of the FC Mobile channel "FC Mobile Mania". Answer in simple short English, max 120 words, ' +
      'plain text. Use the channel facts when they fit. If you do not know, say so. You cannot post or change anything.\n\nFACTS:\n' + facts + '\n\nQUESTION: ' + q })
  });
  if (r.getResponseCode() != 200) return 'Gemini is busy or out of free answers for today. Tap 📝 Note to save it for Claude.';
  return '🤖 ' + (texts(JSON.parse(r.getContentText())).filter(function (x) { return x.trim() && x != q; }).pop() || 'No answer, try again.');
}

// ---- what a tap does ---- returns the text to send (or null when it already sent it)
function addNote(s, text, file) {
  if (s.notes.length >= 30) return '📝 The list is full (30 jobs). Open the chat on the PC and type Final first.';
  s.nid = (s.nid || 0) + 1;
  var n = { id: s.nid, at: bdt(Date.now(), 'd MMM h:mm a'), text: text.slice(0, 80), parts: 0 };
  for (; n.parts * 2500 < text.length; n.parts++) prop('N' + n.id + '_' + n.parts, text.slice(n.parts * 2500, (n.parts + 1) * 2500));
  if (file) prop('F' + n.id, file);
  s.notes.push(n);
  return '📝 Saved for Claude (job ' + n.id + '). I do it the next time you type Final on the PC.';
}
function noteText(n) { var t = ''; for (var i = 0; i < (n.parts || 0); i++) t += prop('N' + n.id + '_' + i) || ''; return t || n.text; }
function dropNotes(s, ids) {
  s.notes = s.notes.filter(function (n) {
    if (ids.indexOf(String(n.id)) < 0) return true;
    for (var i = 0; i < (n.parts || 0); i++) PropertiesService.getScriptProperties().deleteProperty('N' + n.id + '_' + i);
    PropertiesService.getScriptProperties().deleteProperty('F' + n.id);
  });
}
function saved(s, text, file) {  // saves + shows what can be undone; returns null
  var before = s.notes.length, out = addNote(s, text, file), id = s.nid;
  if (s.notes.length == before) return out;
  return say(out, null, [(file ? [] : [{ text: '🤖 Ask Gemini instead', callback_data: 'gem:' + id }]).concat({ text: '🗑️ Delete', callback_data: 'del:' + id })]) && null;
}
function media(m) {  // -> {id, kind} of a photo, voice, video or file; {big: true} over Telegram's 20 MB limit for bots
  var f = m.photo ? m.photo[m.photo.length - 1] : m.voice || m.video || m.document || m.audio || m.video_note;
  if (!f) return null;
  return f.file_size > 20e6 ? { big: true } : { id: f.file_id, kind: m.photo ? 'photo' : m.voice ? 'voice' : m.video || m.video_note ? 'video' : m.audio ? 'audio' : 'file' };
}
function handle(s, t) {
  var b = t.replace(/[^\w ]/g, '').trim().toUpperCase(), wait = s.wait, kb = function () { return s.paused ? JSON.parse(JSON.stringify(MAIN).replace('⏸️ Pause', '▶️ Resume')) : MAIN; };
  s.wait = '';
  if (wait == 'note' && MAIN.concat(MORE).join(',').split(',').indexOf(t) < 0) return saved(s, t);  // "CHK" typed as a note is a note
  if (b == 'START' && t[0] == '/' || b == 'BACK') return say('FMM control 👇\n\n• Write or send anything = a job for Claude (photos and voice too)\n• End with ? = a quick answer from Gemini\n• Never send passwords here', kb()) && null;
  if (b == 'MORE') return say('More buttons 👇', MORE) && null;
  if (b == 'GO') return go();
  if (b == 'STATS') return stats();
  if (b == 'CHK') { var h = health(); return h.length ? '⚠️ ' + h.join('\n⚠️ ') + '\n\nTap 📝 Note and write CHK if Claude should fix it.' : '✅ All good: cloud runs fine, every post of the last 24 hours is on its platforms.'; }
  if (b == 'BU') return plan7();
  if (b == 'IG') return partners();
  if (b == 'RADAR') return radar();
  if (b == 'PREVIEW') {
    var n = nextPosts(1)[0];
    return say('👀 Next: ' + n.time + '\n' + n.what + '\n\nThe finished picture or video of the 7 AM, 1 PM, 4 PM and 10 PM posts comes here by itself before it goes out.', null,
      [[{ text: '⏭️ Skip it', callback_data: 'skip:' + n.key }]]) && null;
  }
  if (b == 'SKIP') {
    return say('Which post should I skip?', null, nextPosts(4).map(function (p) { return [{ text: p.time + ' ' + p.what.slice(0, 40), callback_data: 'skip:' + p.key }]; })) && null;
  }
  if (b == 'PAUSE') return say('Stop ALL posts until you tap Resume?', null, [[{ text: 'Yes, pause', callback_data: 'pause:1' }, { text: 'No', callback_data: 'no:1' }]]) && null;
  if (b == 'RESUME') {
    if (s.paused) for (var x = s.paused; x < Date.now(); x += 36e5) s.skip.push(bdt(x, 'yyyy-MM-dd-HH') + '00');  // missed while paused: not posted late
    s.paused = 0;
    return say('▶️ Posting is on again. Posts from the pause stay skipped.', kb()) && null;
  }
  if (b == 'CMT') {
    if (Date.now() - (s.cmt || 0) < 3 * 36e5) return '💬 Comments already ran in the last 3 hours. Waiting keeps Instagram safe.';
    if (!prop('GITHUB_TOKEN')) {
      var c = UrlFetchApp.fetch('https://api.github.com/repos/' + REPO + '/actions/workflows/cmt.yml/runs?per_page=1', { muteHttpExceptions: true });
      var l = c.getResponseCode() == 200 && JSON.parse(c.getContentText()).workflow_runs[0];
      return '💬 Comments are answered every 3 hours by themselves.' + (l ? '\nLast round: ' + bdt(Date.parse(l.created_at), 'd MMM h:mm a') + ', ' + (l.conclusion == 'success' ? 'done ✅' : l.conclusion || 'running now') + '.' : '');
    }
    var r = UrlFetchApp.fetch('https://api.github.com/repos/' + REPO + '/actions/workflows/cmt.yml/dispatches', { method: 'post', contentType: 'application/json',
      headers: { Authorization: 'Bearer ' + prop('GITHUB_TOKEN'), Accept: 'application/vnd.github+json' }, payload: JSON.stringify({ ref: 'main', inputs: { send: 'yes' } }), muteHttpExceptions: true });
    if (r.getResponseCode() != 204) return '💬 Could not start it (GitHub said ' + r.getResponseCode() + ').';
    s.cmt = Date.now();
    return '💬 Started. New comments get their replies in the next minutes.';
  }
  if (b == 'NOTE') { s.wait = 'note'; return '📝 Write the job for Claude now. You can also just write it any time, without this button.\nNever send passwords here.'; }
  if (b == 'ADD CODE') { s.wait = 'code'; return '🎁 Send the code and what it gives, like this:\n\nFREEGEMS = 500 gems'; }
  if (b == 'JOBS') return say(s.notes.length ? '🗒️ Waiting for Claude:\n' + s.notes.map(function (n) { return n.id + '. ' + n.text; }).join('\n') : '🗒️ No jobs waiting.', null,
    s.notes.length ? [[{ text: '🗑️ Delete all', callback_data: 'clear:1' }]] : null) && null;
  if (JOBS.indexOf(b) >= 0) return s.notes.some(function (n) { return n.text == b; }) ? '📝 ' + b + ' is already on the list.' : addNote(s, b);
  if (wait == 'code') {
    var m = t.match(/^\s*([A-Za-z0-9-]{4,25})\s*[=:]\s*(.{3,60})$/);
    if (!m) { s.wait = 'code'; return 'I did not understand. Send it like this:\n\nFREEGEMS = 500 gems'; }
    s.code = { code: m[1].toUpperCase(), reward: m[2].trim(), at: Date.now() };
    return say('Post this code on all pages?\n\n' + s.code.code + '\n' + s.code.reward, null, [[{ text: 'Yes, post it', callback_data: 'code:' + s.code.code }, { text: 'No', callback_data: 'no:1' }]]) && null;
  }
  if (!/[?？]\s*$/.test(t)) return saved(s, t);  // not a question = a prompt for Claude
  s.q = t.slice(0, 1500);
  return say(ask(t), null, [[{ text: '📝 Give it to Claude', callback_data: 'saveq:1' }]]) && null;
}
function tap(s, d) {
  var k = d.split(':')[0], v = d.slice(k.length + 1);
  if (k == 'skip') {
    if (v <= bdt(Date.now(), 'yyyy-MM-dd-HHmm')) return 'Too late, that post has already gone out.';
    if (s.skip.indexOf(v) < 0) s.skip.push(v);
    return say('⏭️ Skipped: ' + keyText(v), null, [[{ text: '↩️ Undo', callback_data: 'undo:' + v }]]) && null;
  }
  if (k == 'undo') { s.skip = s.skip.filter(function (x) { return x != v; }); return '↩️ It will post again: ' + keyText(v); }
  if (k == 'pause') { s.paused = s.paused || Date.now(); return say('⏸️ Paused. Nothing posts until you tap Resume.\nComment replies go on.', JSON.parse(JSON.stringify(MAIN).replace('⏸️ Pause', '▶️ Resume'))) && null; }
  if (k == 'code') {
    if (!s.code || s.code.code != v) return 'That code is too old. Tap 🎁 Add code again.';
    s.codes.push(s.code); s.code = null;
    return '🎁 OK. It posts in the next hour (only between 7 AM and 11 PM).';
  }
  if (k == 'clear') { dropNotes(s, s.notes.map(function (n) { return String(n.id); })); return '🗑️ The list is empty.'; }
  if (k == 'del') { dropNotes(s, [v]); return '🗑️ Job ' + v + ' deleted.'; }
  if (k == 'saveq') { var q = s.q; s.q = ''; return q ? addNote(s, q) : 'Already saved.'; }
  if (k == 'gem') {
    var g = s.notes.filter(function (n) { return n.id == v; })[0];
    if (!g) return 'That job is gone.';
    var t = noteText(g);
    dropNotes(s, [v]);
    s.q = t.slice(0, 1500);
    return say(ask(t), null, [[{ text: '📝 Give it to Claude', callback_data: 'saveq:1' }]]) && null;
  }
  return 'OK, nothing changed.';
}

function doPost(e) {
  var ok = HtmlService.createHtmlOutput('ok');  // ContentService answers with a redirect and Telegram would send everything again
  if (!prop('TELEGRAM_BOT_TOKEN') || e.parameter.k != botKey()) return ok;
  var u = JSON.parse(e.postData.contents), q = u.callback_query, m = q ? q.message : u.message;
  if (!m || m.chat.type != 'private' || !isOwner(q ? q.from : m.from)) return ok;
  var lock = LockService.getScriptLock();
  try { lock.waitLock(25000); } catch (ex) { say('Busy, tap again in a moment.'); return ok; }
  try {
    var s = botState(), out;
    if (s.seen.indexOf(u.update_id) >= 0) return ok;
    s.seen = s.seen.concat(u.update_id).slice(-30);
    var old = bdt(Date.now() - 2 * 864e5, 'yyyy-MM-dd');
    s.skip = s.skip.filter(function (k) { return k > old; });
    s.codes = s.codes.filter(function (c) { return Date.now() - c.at < 2 * 864e5; });
    prop('BOT', JSON.stringify(s));  // a crash below must not make Telegram repeat it
    if (q) tg('answerCallbackQuery', { callback_query_id: q.id });
    var f = q || m.text ? null : media(m), fw = !q && m.forward_origin ? '[FORWARDED, someone else wrote this] ' : '';
    out = q ? tap(s, q.data) : f && f.big ? 'That file is over 20 MB, too big for a bot. Put it in the Google Drive folder and write me its name.' :
      f ? saved(s, fw + '[' + f.kind + '] ' + (m.caption || ''), f.id) : !m.text ? 'I can read text, photos, voice, videos and files.' : fw ? saved(s, fw + m.text) : handle(s, m.text);
    prop('BOT', JSON.stringify(s));
    if (out) say(out);
  } catch (ex) {
    Logger.log(ex);
    say('Something went wrong: ' + String(ex.message).split('http')[0].slice(0, 150));
  } finally { lock.releaseLock(); }
  return ok;
}
function doGet(e) {  // for fmm/botlink.py only
  if (!prop('TELEGRAM_BOT_TOKEN') || e.parameter.k != botKey()) return HtmlService.createHtmlOutput('');
  var s = botState();
  if (e.parameter.done) {
    dropNotes(s, e.parameter.done.split(','));
    prop('BOT', JSON.stringify(s));
  }
  return ContentService.createTextOutput(JSON.stringify({ paused: !!s.paused, skip: s.skip, codes: s.codes, notes: e.parameter.notes ? s.notes.map(function (n) { return { id: n.id, at: n.at, text: noteText(n), file: prop('F' + n.id) }; }) : undefined, owner: prop('OWNER_ID') }))
    .setMimeType(ContentService.MimeType.JSON);
}
