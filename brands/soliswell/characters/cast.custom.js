// cast.custom.js — Soliswell characters. D Dex is built into the engine. Copied into each project by setup.sh.
import { addCast } from './chars2.js';

// Kimberly Solis — founder, preventive nutrition educator. Shoulder-length chestnut hair with a side part,
// clear round glasses, terracotta cardigan over a plain white tee (no necklace). Same outfit in every scene.
addCast('K', {
  name: 'Kimberly', head: 'ColorMedium', acc: 'GlassesTwo', scale: .265,
  col: { skin: '#e2a877', hair: '#7b4330', top: '#FFFDF9', jacket: '#d9683f', blazer: '#d9683f', pants: '#A9C4A3', shoes: '#3a2a2a', outline: '#17141c' },
  pose: 'standing/BlazerColorTee', bust: 'effigy/BlazerBlackTee',
  sheet: { title: 'KIMBERLY', sub: 'Open Peeps ColorMedium + GlassesTwo · terracotta cardigan, white tee, green trousers',
    poses: ['standing/BlazerColorTee', 'standing/EasingColorTee', 'sitting/MidColorTee'],
    rules: 'Warm, bright, encouraging · terracotta cardigan over a white tee in every scene · always wears her clear glasses · no necklace',
    palette: [['skin', '#e2a877'], ['hair', '#6a3a2a'], ['cardigan', '#d9683f'], ['tee', '#FFFDF9'], ['pants', '#A9C4A3']] },
});
