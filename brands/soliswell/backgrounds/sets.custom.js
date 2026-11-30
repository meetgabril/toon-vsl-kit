// sets.custom.js — Soliswell's own backgrounds: 'kitchen' (the sunlit kitchen, the brand home) and 'hills' (the sun coming up over the hills).
import { addSet } from './registry.js';
import { W, H, rect, rr, ell, shape, fillOnly, stroke, bands } from './toon.js';

const CREAM = ['#FAF5EC', '#F6EEDF', '#F2E9DA'], SAGE = '#5F8461', SAGE_SOFT = '#E3ECE1', SAGE_MID = '#CFE0CB', TERRA = '#D9683F', SUN = '#F2A93B', BUTTER = '#FFE8BA', WOOD = '#E8C28F';

addSet('kitchen', gt => {
  bands(CREAM, -400, 1220);
  // sage tile backsplash behind the counter
  fillOnly(rect(-600, 800, W + 1200, 420), SAGE_SOFT, { boil: 0 });
  for (let i = -4; i < 14; i++) stroke([[i * 110, 800], [i * 110, 1220]], 3, { line: SAGE_MID, boil: 0 });
  for (let j = 0; j < 5; j++) stroke([[-600, 800 + j * 84], [W + 600, 800 + j * 84]], 3, { line: SAGE_MID, boil: 0 });
  stroke([[-600, 800], [W + 600, 800]], 5);
  // window with the morning sun
  shape(rr(70, 230, 300, 400, 14), { fill: BUTTER, lw: 7, shade: () => {
    const r = 70 + Math.sin(gt * .6) * 3;
    fillOnly(ell(240, 400, r, r, 30), SUN, { boil: 0 });
    for (let k = 0; k < 10; k++) { const a = k * Math.PI / 5 + gt * .15; stroke([[240 + Math.cos(a) * (r + 18), 400 + Math.sin(a) * (r + 18)], [240 + Math.cos(a) * (r + 52), 400 + Math.sin(a) * (r + 52)]], 7, { line: TERRA, boil: 0 });
    }
    fillOnly(rect(70, 530, 300, 100), SAGE_MID, { boil: 0 });
  } });
  stroke([[220, 230], [220, 630]], 7); stroke([[70, 430], [370, 430]], 7);
  shape(rr(52, 622, 336, 26, 8), { fill: '#C9935B', lw: 6 });
  // a pot of herbs on the sill
  shape(rr(120, 570, 70, 56, 8), { fill: TERRA, lw: 6 });
  for (let k = 0; k < 5; k++) shape(ell(120 + 35 + (k - 2) * 20, 548 - Math.abs(k - 2) * 8, 14, 30, 12), { fill: SAGE, lw: 5 });
  // sunlight falling across the floor
  fillOnly([[140, 1220], [420, 1220], [980, 1800], [620, 1800]], 'rgba(255,226,160,0.30)', { boil: 0 });
  // shelf with jars and a plant
  shape(rr(660, 420, 380, 22, 8), { fill: '#C9935B', lw: 6 });
  shape(rr(690, 340, 64, 80, 10), { fill: '#FFF3D2', lw: 6 }); shape(rr(700, 330, 44, 16, 6), { fill: TERRA, lw: 5 });
  shape(rr(780, 360, 58, 60, 10), { fill: SAGE_MID, lw: 6 });
  shape(rr(880, 380, 70, 40, 10), { fill: '#FFF3D2', lw: 6 }); shape(ell(915, 366, 22, 12, 14), { fill: TERRA, lw: 5 });
  shape(rr(965, 370, 50, 50, 8), { fill: TERRA, lw: 6 }); for (let k = 0; k < 3; k++) shape(ell(990 + (k - 1) * 14, 346, 11, 26, 12), { fill: SAGE, lw: 5 });
  // counter: sage cabinet + wood top, a cutting board with a lemon and a bowl
  fillOnly(rect(-600, 1040, W + 1200, 180), SAGE, { boil: 0 });
  for (let i = -2; i < 10; i++) { stroke([[i * 190 + 60, 1100], [i * 190 + 60, 1220]], 4, { line: '#3f5f42', boil: 0 }); shape(ell(i * 190 + 150, 1150, 9, 9, 10), { fill: SAGE_SOFT, lw: 4 }); }
  fillOnly(rect(-600, 1000, W + 1200, 48), WOOD, { boil: 0 }); stroke([[-600, 1000], [W + 600, 1000]], 7); stroke([[-600, 1048], [W + 600, 1048]], 5);
  shape(rr(700, 960, 220, 40, 10), { fill: '#D9A66B', lw: 6 });
  shape(ell(760, 950, 28, 20, 16), { fill: '#FFD66B', lw: 5 });
  shape(rr(930, 930, 110, 70, 16), { fill: '#FFF3D2', lw: 6 }); shape(ell(985, 930, 46, 14, 18), { fill: SAGE, lw: 5 });
  // warm wood floor
  fillOnly(rect(-600, 1220, W + 1200, 1400), WOOD, { boil: 0 });
  for (let i = 0; i < 9; i++) stroke([[-600, 1260 + i * 95], [W + 600, 1260 + i * 95]], 4, { line: '#D6AC78', boil: 0 });
  stroke([[-600, 1220], [W + 600, 1220]], 7);
});

addSet('hills', gt => {
  bands(['#FFE8BA', '#FFF0CC', '#FAF5EC'], -400, 1500);
  // the sun, coming up
  const r = 250 + Math.sin(gt * .7) * 6;
  shape(ell(540, 760, r, r, 48), { fill: SUN, lw: 9, shade: () => { fillOnly(ell(540, 900, r, r, 40), '#E8962A', { boil: 0 }); } });
  for (let k = 0; k < 14; k++) { const a = k * Math.PI * 2 / 14 + gt * .08; stroke([[540 + Math.cos(a) * (r + 40), 760 + Math.sin(a) * (r + 40)], [540 + Math.cos(a) * (r + 120), 760 + Math.sin(a) * (r + 120)]], 12, { line: TERRA, boil: 0 }); }
  // two hills, the same greens as the site
  shape([[-1200, 1150], [-700, 1080], [-200, 1180], [100, 1090], [420, 1100], [760, 1180], [1100, 1110], [1500, 1060], [2000, 1130], [2300, 1100], [2300, 1900], [-1200, 1900]], { fill: SAGE_SOFT, lw: 8 });
  shape([[-1200, 1290], [-600, 1260], [-200, 1330], [160, 1250], [520, 1270], [880, 1330], [1300, 1260], [1800, 1330], [2300, 1270], [2300, 2100], [-1200, 2100]], { fill: SAGE_MID, lw: 8 });
  // a few leaves drifting
  for (let k = 0; k < 6; k++) shape(ell(120 + k * 170, 1500 + (k % 3) * 120 + Math.sin(gt + k) * 8, 22, 10, 12), { fill: k % 2 ? SAGE : SUN, lw: 4 });
});
