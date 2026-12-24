/* Encrypts the private part of Every Hour, You into story.enc (AES-256-GCM).
   Usage: node tools/encrypt.js private story.enc
   Reads private/memories.js and the photos it names; uses private/key.txt,
   or makes a new random key there the first time. Never commit private/. */
const fs = require('fs'), path = require('path'), vm = require('vm'), crypto = require('crypto');
const [dir = 'private', outFile = 'story.enc'] = process.argv.slice(2);
const story = vm.runInNewContext(fs.readFileSync(path.join(dir, 'memories.js'), 'utf8') + '\n;STORY');
const photos = {};
for (const s of story.stops || []) for (const f of s.frames || []) if (f.photo && !photos[f.photo]) {
  const p = path.join(dir, f.photo); if (fs.existsSync(p)) photos[f.photo] = fs.readFileSync(p).toString('base64'); else console.warn('missing photo', f.photo);
}
let music = '';
if (story.music && fs.existsSync(path.join(dir, story.music))) music = fs.readFileSync(path.join(dir, story.music)).toString('base64');
const keyFile = path.join(dir, 'key.txt');
let key;
if (fs.existsSync(keyFile)) key = Buffer.from(fs.readFileSync(keyFile, 'utf8').trim(), 'base64url');
else { key = crypto.randomBytes(32); fs.writeFileSync(keyFile, key.toString('base64url') + '\n', { mode: 0o600 }); console.log('made a new key in', keyFile); }
if (key.length !== 32) throw new Error('key must be 32 bytes');
const iv = crypto.randomBytes(12), c = crypto.createCipheriv('aes-256-gcm', key, iv);
const body = Buffer.concat([c.update(JSON.stringify({ story, photos, music }), 'utf8'), c.final(), c.getAuthTag()]);
fs.writeFileSync(outFile, Buffer.concat([iv, body]));
console.log('wrote', outFile, (body.length / 1024).toFixed(0) + ' KB,', Object.keys(photos).length, 'photos', music ? '+ music' : '(no music)');
