import fs from 'node:fs';
import https from 'node:https';
import { StitchToolClient } from '@google/stitch-sdk';

const p = ['/home/pianodivino', '.openclaw', 'credentials', 'stitch-api.key'].join('/');
const client = new StitchToolClient({ apiKey: fs.readFileSync(p, 'utf8').trim() });
const projectId = '1080704410587946573';
const outDir = '/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/sources/stitch_1080704410587946573';

const list = await client.callTool('list_screens', { projectId });
fs.writeFileSync(outDir + '/screens_with_4_home_variants.json', JSON.stringify(list, null, 2));

const targets = [
  '29194a229e6a4880bb1a93729292852d',
  '238b1d45b2c04fa88d630cba06361265',
  'ad1f063a81cf47868f9dea084c065f48',
  'df21b3910eab480d81e9e776f305c623'
];

for (const s of (list.screens || [])) {
  const sid = s.name.split('/').pop();
  if (targets.includes(sid)) {
    console.log('Variant on Stitch:', sid, '|', s.title, '| HTML URL:', Boolean(s.htmlCode?.downloadUrl));
  }
}