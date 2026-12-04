// Extracts each shot's source segment as 1080×1920 JPEG frames at 30 fps into src/frames/sNN/ and writes src/frames/counts.js.
// Sources: src/assets/clips/<clip>.mp4 (video) or src/assets/img/<clip> (still: one frame). Usage: node tools/frames.mjs [onlyShotIndex]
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
  // crop to 9:16 around cx (0..1, default .5), then scale
  // hf = fraction of the source height to keep (drops burned-in captions at the bottom when cy = 0)
  const hf = s.hf ?? 1;
  const crop = `crop='min(iw,ih*${hf}*9/16)':'min(ih*${hf},iw*16/9)':'(iw-ow)*${s.cx ?? .5}':'(ih-oh)*${s.cy ?? .5}'`;
  const args = still
    ? ['-hide_banner', '-loglevel', 'error', '-y', '-i', src, '-frames:v', '1', '-vf', `${crop},scale=1080:1920:flags=lanczos,setsar=1`, '-q:v', '2', join(dir, '0001.jpg')]
    : ['-hide_banner', '-loglevel', 'error', '-y', '-ss', String(s.vs), '-i', src, '-t', String(s.t1 - s.t0 + .15), '-vf', `fps=30,${crop},scale=1080:1920:flags=lanczos,${hf < .9 ? 'unsharp=5:5:0.6:3:3:0,' : ''}setsar=1`, '-q:v', '2', join(dir, '%04d.jpg')];
  execFileSync('ffmpeg', args);
  counts[i] = readdirSync(dir).length;
  console.log(i, s.clip, s.vs ?? '', counts[i]);
});
writeFileSync(countsPath, 'window.FRAMECOUNT = ' + JSON.stringify(counts) + ';\n');
