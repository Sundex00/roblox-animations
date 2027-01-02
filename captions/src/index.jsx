// Animated captions over a finished, caption-free render. Everything comes in as props, so nothing about a
// particular short lives here: { video, audio, words: [[speaker, text, start, end]], width, height, fps, seconds }
import React from 'react';
import { registerRoot, Composition, AbsoluteFill, OffthreadVideo, Audio, staticFile, useCurrentFrame, useVideoConfig, continueRender, delayRender, spring } from 'remotion';

const SIZE = 80, MAX_WIDTH = 760;          // for a 1080-wide video: leaves 160 on each side, clear of the YouTube Shorts buttons
const font = delayRender('font'), pen = document.createElement('canvas').getContext('2d');
const widthOf = (text, size) => { pen.font = `700 ${size}px Poppins`; return pen.measureText(text).width; };
new FontFace('Poppins', `url(${staticFile('poppins-latin-700-normal.woff2')})`, { weight: '700' }).load().then(f => { document.fonts.add(f); registerRoot(Root); continueRender(font); });
const COLOURS = { ADAM: '#ffffff', GIRL: '#ff8fc4', MOM: '#ff8fc4', AGENT: '#ff4a42', DAD: '#6fd0ff', OFFICER: '#ffd83a', JUDGE: '#ff9a5c', MUM: '#ff9ec2', BROTHER: '#7fe3d4', OLDMAN: '#ffcf70' };

/** Up to three words at a time, never across a pause, a sentence end or a change of speaker. */
export function group(words) {
  const out = [];
  for (const [who, text, a, b] of words) {
    const g = out.at(-1), last = g?.words.at(-1);
    const fits = g && g.who === who && g.words.length < 3 && a - last.b < .28 && !/[.?!,]["”]?$/.test(last.text) && (g.words.map(w => w.text).join(' ') + ' ' + text).length <= 16;
    fits ? g.words.push({ text, a, b }) : out.push({ who, words: [{ text, a, b }] });
  }
  return out.map((g, i) => { const a = g.words[0].a, end = g.words.at(-1).b, next = out[i + 1]?.words[0].a ?? end + .4; return { ...g, a, b: Math.min(next, end + .45) }; });
}
const clean = t => t.replace(/[",.“”]/g, '');

function Captions({ words }) {
  const { fps, width } = useVideoConfig(), frame = useCurrentFrame(), t = frame / fps, g = React.useMemo(() => group(words), [words]).find(g => t >= g.a - .02 && t < g.b - .02);
  if (!g) return null;
  const s = width / 1080, line = g.words.map(w => clean(w.text)).join(' '), pop = spring({ frame: frame - Math.floor(g.a * fps), fps, config: { damping: 13, stiffness: 260, mass: .5 } });
  const shout = g.who === 'AGENT', shown = shout ? line.toUpperCase() : line, full = SIZE * (shout ? 1.1 : 1), size = Math.min(full, full * MAX_WIDTH / widthOf(shown, full)) * s, wob = shout ? Math.sin(frame * 2.3) * 5 * s : 0;
  const layer = (style, active) => <div style={{ gridArea: '1/1', ...style }}>{g.words.map((w, i) => <span key={i} style={active ? { color: t >= w.a - .03 ? COLOURS[g.who] : '#d9d9de' } : null}>{(shout ? clean(w.text).toUpperCase() : clean(w.text)) + (i < g.words.length - 1 ? ' ' : '')}</span>)}</div>;
  return <AbsoluteFill><div style={{ position: 'absolute', top: '72%', width: '100%', display: 'grid', justifyItems: 'center', textAlign: 'center', whiteSpace: 'pre', font: `700 ${size}px Poppins`, letterSpacing: -1.5 * s, transform: `translateX(${wob}px) scale(${.8 + .2 * pop})` }}>
    {layer({ WebkitTextStroke: `${21 * s}px #000`, strokeLinejoin: 'round', paintOrder: 'stroke', filter: `drop-shadow(0 ${5 * s}px ${7 * s}px rgba(0,0,0,.5))` })}
    {layer({ position: 'relative', zIndex: 1 }, true)}
  </div></AbsoluteFill>;
}
const Film = p => <AbsoluteFill style={{ background: '#000' }}>{p.video && <OffthreadVideo src={staticFile(p.video)} muted style={{ width: '100%', height: '100%' }} />}<Captions words={p.words} />{p.audio && <Audio src={staticFile(p.audio)} />}</AbsoluteFill>;
const Root = () => <Composition id="Short" component={Film} width={1080} height={1920} fps={30} durationInFrames={30} defaultProps={{ words: [] }}
  calculateMetadata={({ props: p }) => ({ width: p.width ?? 1080, height: p.height ?? 1920, fps: p.fps ?? 30, durationInFrames: Math.round((p.seconds ?? 1) * (p.fps ?? 30)) })} />;
