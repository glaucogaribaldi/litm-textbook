import fs from 'node:fs';
import { StitchToolClient } from '@google/stitch-sdk';
const p = ['/home/pianodivino', '.openclaw', 'credentials', 'stitch-api.key'].join('/');
const client = new StitchToolClient({ apiKey: fs.readFileSync(p, 'utf8').trim() });
const { tools } = await client.listTools();
for (const t of tools) {
  if (['generate_screen_from_text', 'generate_variants', 'edit_screens'].includes(t.name)) {
    console.log('=== TOOL:', t.name, '===');
    console.log(JSON.stringify(t.inputSchema, null, 2));
  }
}