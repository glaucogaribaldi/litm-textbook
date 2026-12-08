
import fs from 'node:fs';
import { StitchToolClient } from '@google/stitch-sdk';

const apiKey = fs.readFileSync('/home/pianodivino/.openclaw/credentials/stitch-api.key', 'utf8').trim();
const client = new StitchToolClient({ apiKey });

const projInfo = await client.callTool('get_project', { name: 'projects/1080704410587946573' });
console.log('PROJECT INFO:', JSON.stringify(projInfo, null, 2));

const screensList = await client.callTool('list_screens', { projectId: '1080704410587946573' });
console.log('SCREENS LIST:', JSON.stringify(screensList, null, 2));

const dsList = await client.callTool('list_design_systems', { projectId: '1080704410587946573' });
console.log('DESIGN SYSTEMS:', JSON.stringify(dsList, null, 2));
