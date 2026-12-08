import fs from 'node:fs';
import { StitchToolClient } from '@google/stitch-sdk';
const p = ['/home/pianodivino', '.openclaw', 'credentials', 'stitch-api.key'].join('/');
const client = new StitchToolClient({ apiKey: fs.readFileSync(p, 'utf8').trim() });
const afterList = await client.callTool('list_screens', { projectId: '1080704410587946573' });
const screens = afterList.screens || [];
console.log('TOTAL SCREENS NOW:', screens.length);
for (const s of screens) {
  console.log(' *', s.name, '|', s.title);
}