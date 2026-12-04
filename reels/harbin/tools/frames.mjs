// Extracts each shot as 16:9 JPEG frames (1300×731, 30 fps) into src/frames/sNN/ and writes src/frames/counts.js.
// Sources: src/assets/clips/<clip>.mp4 or src/assets/img/<clip> (still: one frame). For `news` clips (China News
// Service videos with burned-in captions) the frame is the 16:9 region above the captions: y 10–72 %, centred at cx.
// Usage: node tools/frames.mjs [onlyShotIndex]
import { readFileSync, mkdirSync, rmSync, readdirSync, writeFileSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';
const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const ctx = { window: {} }; vm.runInNewContext(readFileSync(join(root, 'src', 'shots.js'), 'utf8'), ctx);
const { SHOTS } = ctx.window.EDIT;
const only = process.argv[2] !== undefined ? +process.argv[2] : null;
const countsPath = join(root, 'src', 'frames', 'counts.js');
const counts = existsSync(countsPath) ? JSON.parse(readFileSync(countsPath, 'utf8').replace(/^[^{]*/, '').replace(/;\s*$/, '')) : {};
SHOTS.forEach((s, i) => {
  if (only !== null && i !== only) return;
  const dir = join(root, 'src', 'frames', 's' + String(i).padStart(2, '0'));
  rmSync(dir, { recursive: true, force: true }); mkdirSync(dir, { recursive: true });
  const still = /\.(jpe?g|png|webp)$/i.test(s.clip);
  const src = join(root, 'src', 'assets', still ? 'img' : 'clips', still ? s.clip : s.clip + '.mp4');
  const cx = s.cx ?? .5;
  const crop = s.news
    ? `crop='ih*0.60*16/9':'ih*0.60':'(iw-ow)*${cx}':'ih*0.10'`
    : `crop='min(iw,ih*16/9)':'min(ih,iw*9/16)':'(iw-ow)*${cx}':'(ih-oh)/2'`;
  const vf = `${crop},scale=1300:731:flags=lanczos,setsar=1`;
  const args = still
    ? ['-hide_banner', '-loglevel', 'error', '-y', '-i', src, '-frames:v', '1', '-vf', vf, '-q:v', '2', join(dir, '0001.jpg')]
    : ['-hide_banner', '-loglevel', 'error', '-y', '-ss', String(s.vs), '-i', src, '-t', String(s.t1 - s.t0 + .15), '-vf', `fps=30,${vf}`, '-q:v', '2', join(dir, '%04d.jpg')];
  execFileSync('ffmpeg', args);
  counts[i] = readdirSync(dir).length;
  console.log(i, s.clip, s.vs ?? '', counts[i]);
});
writeFileSync(countsPath, 'window.FRAMECOUNT = ' + JSON.stringify(counts) + ';\n');
