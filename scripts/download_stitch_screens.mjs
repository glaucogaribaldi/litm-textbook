
import fs from 'node:fs';
import { StitchToolClient } from '@google/stitch-sdk';

const apiKey = fs.readFileSync('/home/pianodivino/.openclaw/credentials/stitch-api.key', 'utf8').trim();
const client = new StitchToolClient({ apiKey });

const projInfo = await client.callTool('get_project', { name: 'projects/1080704410587946573' });
const screensList = await client.callTool('list_screens', { projectId: '1080704410587946573' });
const dsList = await client.callTool('list_design_systems', { projectId: '1080704410587946573' });

const outDir = '/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/sources/stitch_1080704410587946573';
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(outDir + '/project.json', JSON.stringify(projInfo, null, 2));
fs.writeFileSync(outDir + '/screens.json', JSON.stringify(screensList, null, 2));
fs.writeFileSync(outDir + '/design_systems.json', JSON.stringify(dsList, null, 2));

console.log('Project Title:', projInfo.title || projInfo.name);
const screens = screensList.screens || [];
for (const s of screens) {
  console.log('Screen:', s.name, '| Title:', s.title, '| Device:', s.deviceType);
  console.log('  Keys:', Object.keys(s));
  if (s.htmlCode) {
    console.log('  htmlCode keys:', Object.keys(s.htmlCode));
  }
  if (s.screenshot) {
    console.log('  screenshot keys:', Object.keys(s.screenshot));
  }
}
