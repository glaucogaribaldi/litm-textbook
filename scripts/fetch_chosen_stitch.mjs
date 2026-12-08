import fs from 'node:fs';
import { StitchToolClient } from '@google/stitch-sdk';

const keyPath = '/home/pianodivino/.openclaw/credentials/stitch-api.key';
const apiKey = fs.readFileSync(keyPath, 'utf8').trim();
const client = new StitchToolClient({ apiKey });

const list = await client.callTool('list_screens', { projectId: '1080704410587946573' });
const outDir = '/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/sources/stitch_1080704410587946573';
const target = (list.screens || []).find(s => (s.name || '').includes('0288206e029f4b9fbdeb798e6237db59'));

if (!target) {
  throw new Error('Screen 0288206e029f4b9fbdeb798e6237db59 not found!');
}

fs.writeFileSync(`${outDir}/chosen_screen_meta.json`, JSON.stringify(target, null, 2));
console.log('FOUND:', target.title, target.width + 'x' + target.height);

const htmlUrl = target?.htmlCode?.downloadUrl;
if (htmlUrl) {
  let resp = await fetch(htmlUrl, { headers: { 'X-Goog-Api-Key': apiKey } });
  if (!resp.ok) resp = await fetch(htmlUrl);
  let text = await resp.text();
  if (text.trimStart().startsWith('{')) {
    try { text = JSON.parse(text).dataString || text; } catch {}
  }
  fs.writeFileSync(`${outDir}/chosen_0288206e029f4b9fbdeb798e6237db59.html`, text, 'utf8');
  console.log('SAVED HTML:', text.length, 'chars');
}

const imgUrl = target?.screenshot?.downloadUrl;
if (imgUrl) {
  let resp = await fetch(imgUrl, { headers: { 'X-Goog-Api-Key': apiKey } });
  if (!resp.ok) resp = await fetch(imgUrl);
  if (resp.ok) {
    const buf = Buffer.from(await resp.arrayBuffer());
    fs.writeFileSync(`${outDir}/chosen_0288206e029f4b9fbdeb798e6237db59.png`, buf);
    console.log('SAVED PNG:', buf.length, 'bytes');
  } else {
    console.log('PNG fetch status:', resp.status);
  }
}
