import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const KIT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const ROOT = path.resolve(KIT, '..');
export const brand = JSON.parse(fs.readFileSync(path.join(KIT, 'brand.json'), 'utf8'));

// puppeteer-core and fontkit come with the globally installed HyperFrames CLI.
const globalRoot = process.env.HYPERFRAMES_HOME ? null : execSync('npm root -g', { encoding: 'utf8' }).trim();
const hf = process.env.HYPERFRAMES_HOME || path.join(globalRoot, 'hyperframes');
if (!fs.existsSync(path.join(hf, 'package.json'))) throw new Error('HyperFrames CLI not found. Run: npm i -g hyperframes');
export const hyperframesRequire = createRequire(path.join(hf, 'package.json'));

export const chromePath = [process.env.CHROME_PATH, 'C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe']
  .find(p => p && fs.existsSync(p));
