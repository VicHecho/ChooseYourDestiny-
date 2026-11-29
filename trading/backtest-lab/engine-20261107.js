// Backtest Lab engine — intraday, one symbol, long/short, flat by end of day.
// Works in the browser (window.BT) and in node (module.exports).
(function (root) {
  'use strict';
  const BT = {};

  // ---------- CSV parsing ----------
  const fmtCache = {};
  function tzParts(ms, tz) {
    let f = fmtCache[tz];
    if (!f) {
      f = fmtCache[tz] = new Intl.DateTimeFormat('en-US', {
        timeZone: tz, year: 'numeric', month: '2-digit', day: '2-digit',
        hour: '2-digit', minute: '2-digit', hourCycle: 'h23'
      });
    }
    const o = {};
    for (const p of f.formatToParts(new Date(ms))) o[p.type] = p.value;
    return { y: +o.year, mo: +o.month, d: +o.day, h: +o.hour % 24, mi: +o.minute };
  }

  // Returns {y,mo,d,h,mi} in market time, or null.
  function parseStamp(raw, tz) {
    let s = String(raw).trim().replace(/^"|"$/g, '');
    if (!s) return null;
    if (/^\d{9,13}(\.\d+)?$/.test(s)) {           // unix seconds / ms
      let n = +s; if (n < 1e12) n *= 1000;
      return tzParts(n, tz);
    }
    const hasZone = /(Z|[+-]\d{2}:?\d{2})$/.test(s);
    if (hasZone) {
      const ms = Date.parse(s.replace(' ', 'T'));
      if (!isNaN(ms)) return tzParts(ms, tz);
    }
    let m = s.match(/^(\d{4})[-\/.](\d{1,2})[-\/.](\d{1,2})[ T,]+(\d{1,2}):(\d{2})(?::(\d{2}))?\s*(AM|PM)?/i);
    if (m) return ampm({ y: +m[1], mo: +m[2], d: +m[3], h: +m[4], mi: +m[5] }, m[7]);
    m = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{2,4})[ T,]+(\d{1,2}):(\d{2})(?::(\d{2}))?\s*(AM|PM)?/i);
    if (m) {
      let y = +m[3]; if (y < 100) y += 2000;
      return ampm({ y, mo: +m[1], d: +m[2], h: +m[4], mi: +m[5] }, m[7]);
    }
    return null;
  }
  function ampm(p, ap) {
    if (!ap) return p;
    ap = ap.toUpperCase();
    if (ap === 'PM' && p.h < 12) p.h += 12;
    if (ap === 'AM' && p.h === 12) p.h = 0;
    return p;
  }

  BT.parseCSV = function (text, tz) {
    tz = tz || 'America/New_York';
    const lines = text.replace(/\r/g, '').split('\n').filter(l => l.trim());
    if (lines.length < 3) throw new Error('The file has fewer than 3 rows.');
    const first = lines[0];
    const delim = [',', ';', '\t'].map(d => [d, first.split(d).length]).sort((a, b) => b[1] - a[1])[0][0];
    const head = first.split(delim).map(h => h.trim().replace(/^"|"$/g, '').toLowerCase());
    const find = (...names) => head.findIndex(h => names.some(n => h === n));
    const findStart = (...names) => head.findIndex(h => names.some(n => h.startsWith(n)));
    let iT = find('time', 'datetime', 'timestamp', 'date/time', 'date_time', 'dt', 'ts_event', 'timestamp_utc');
    let iD = find('date', 'day');
    const iO = findStart('open'), iH = findStart('high'), iL = findStart('low');
    let iC = find('close', 'last', 'c'); if (iC < 0) iC = findStart('close');
    const iV = findStart('vol');
    if ([iO, iH, iL, iC].some(i => i < 0)) throw new Error('Could not find open/high/low/close columns. Header seen: ' + head.join(', '));
    if (iT < 0 && iD < 0) throw new Error('Could not find a time or date column.');
    const bars = [];
    let bad = 0;
    for (let k = 1; k < lines.length; k++) {
      const c = lines[k].split(delim);
      let stamp;
      if (iT >= 0 && iD >= 0 && iT !== iD && !/\d{4}|\//.test(c[iT] || '')) stamp = c[iD] + ' ' + c[iT];
      else if (iT >= 0) stamp = c[iT];
      else stamp = c[iD];
      const p = parseStamp(stamp, tz);
      const o = +c[iO], h = +c[iH], l = +c[iL], cl = +c[iC];
      if (!p || ![o, h, l, cl].every(isFinite) || cl <= 0) { bad++; continue; }
      const v = iV >= 0 ? +c[iV] : NaN;
      bars.push(mkBar(p, o, h, l, cl, isFinite(v) ? v : NaN));
    }
    if (bars.length < 3) throw new Error('No usable intraday rows. Does the time column include a clock time (e.g. 2024-03-01 09:35)?');
    return finishBars(bars, bad);
  };

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function mkBar(p, o, h, l, c, v) {
    return {
      key: Date.UTC(p.y, p.mo - 1, p.d, p.h, p.mi),
      day: p.y + '-' + pad(p.mo) + '-' + pad(p.d),
      mins: p.h * 60 + p.mi,
      o, h: Math.max(h, o, c), l: Math.min(l, o, c), c, v
    };
  }
  function finishBars(bars, bad) {
    bars.sort((a, b) => a.key - b.key);
    const out = [];
    for (const b of bars) if (!out.length || out[out.length - 1].key !== b.key) out.push(b);
    const diffs = [];
    for (let i = 1; i < out.length && diffs.length < 5000; i++)
      if (out[i].day === out[i - 1].day) diffs.push(out[i].mins - out[i - 1].mins);
    diffs.sort((a, b) => a - b);
    const barMin = diffs.length ? diffs[Math.floor(diffs.length / 2)] : 0;
    if (!barMin) throw new Error('Could not see more than one bar per day. This tool needs intraday bars (1–60 minute).');
    const hasVol = out.some(b => isFinite(b.v) && b.v > 0);
    return { bars: out, barMin, hasVol, skipped: bad };
  }

  // ---------- Synthetic demo data (clearly fake) ----------
  BT.demoData = function (days, seed) {
    days = days || 120; let s = seed || 7;
    const rnd = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    const gauss = () => { let u = 0, v = 0; while (!u) u = rnd(); v = rnd(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
    const bars = [];
    let px = 450, date = new Date(Date.UTC(2026, 0, 5));
    let made = 0;
    while (made < days) {
      const wd = date.getUTCDay();
      if (wd !== 0 && wd !== 6) {
        const p = { y: date.getUTCFullYear(), mo: date.getUTCMonth() + 1, d: date.getUTCDate() };
        px *= 1 + gauss() * 0.006;                      // overnight gap
        const drift = gauss() * 0.0001;                 // trend of the day
        const dayVol = 0.0009 * (0.6 + rnd());
        for (let k = 0; k < 78; k++) {
          const mins = 570 + k * 5;
          const u = 1 + 1.6 * Math.pow((k - 38.5) / 38.5, 2); // U-shaped volatility
          const o = px;
          const c = o * (1 + drift + gauss() * dayVol * u);
          const h = Math.max(o, c) * (1 + Math.abs(gauss()) * dayVol * 0.5 * u);
          const l = Math.min(o, c) * (1 - Math.abs(gauss()) * dayVol * 0.5 * u);
          const v = Math.round(200000 * u * (0.5 + rnd()));
          bars.push(mkBar({ ...p, h: Math.floor(mins / 60), mi: mins % 60 }, r2(o), r2(h), r2(l), r2(c), v));
          px = c;
        }
        made++;
      }
      date = new Date(date.getTime() + 86400000);
    }
    return finishBars(bars, 0);
  };
  function r2(x) { return Math.round(x * 100) / 100; }

  // ---------- Astronomy (no libraries; ~1 minute sun / ~0.3° moon accuracy) ----------
  const RAD = Math.PI / 180;
  const sinD = x => Math.sin(x * RAD), cosD = x => Math.cos(x * RAD);
  const norm = x => ((x % 360) + 360) % 360;
  const A = BT.astro = {};
  A.PLANETS = ['Saturn', 'Jupiter', 'Mars', 'Sun', 'Venus', 'Mercury', 'Moon']; // Chaldean order
  A.DAY_RULER = ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn']; // Sunday..Saturday
  A.QUALITY_NAMES = { hd: 'hot & dry', hm: 'hot & moist', cd: 'cold & dry', cm: 'cold & moist' };
  // Moon quarters, classical (Ptolemy, Tetrabiblos I.8): waxing to 1st qtr moist, to full hot, to last qtr dry, to new cold
  A.MOON_Q = [
    { name: 'New → First Quarter (waxing crescent)', q: 'hm' },
    { name: 'First Quarter → Full (waxing gibbous)', q: 'hd' },
    { name: 'Full → Last Quarter (waning gibbous)', q: 'cd' },
    { name: 'Last Quarter → New (waning crescent)', q: 'cm' }
  ];
  const jd = ms => ms / 86400000 + 2440587.5;
  // Sunrise/sunset (UTC ms) for the calendar date y-mo-d at lat/lon (east +)
  A.sunTimes = function (y, mo, d, lat, lon) {
    const JD0 = jd(Date.UTC(y, mo - 1, d, 12));
    const n = Math.round(JD0 - 2451545.0 + 0.0008);
    const Js = n - lon / 360;
    const M = norm(357.5291 + 0.98560028 * Js);
    const C = 1.9148 * sinD(M) + 0.02 * sinD(2 * M) + 0.0003 * sinD(3 * M);
    const L = norm(M + C + 180 + 102.9372);
    const Jt = 2451545.0 + Js + 0.0053 * sinD(M) - 0.0069 * sinD(2 * L);
    const sdec = sinD(L) * sinD(23.4397), cdec = Math.cos(Math.asin(sdec));
    const cw = (sinD(-0.833) - sinD(lat) * sdec) / (cosD(lat) * cdec);
    if (cw < -1 || cw > 1) return null;
    const w = Math.acos(cw) / RAD;
    const toMs = J => (J - 2440587.5) * 86400000;
    return { rise: toMs(Jt - w / 360), set: toMs(Jt + w / 360) };
  };
  // Moon–Sun elongation in degrees (0 = new, 180 = full)
  A.moonAngle = function (ms) {
    const d = jd(ms) - 2451545.0;
    const g = norm(357.528 + 0.9856003 * d);
    const ls = norm(280.460 + 0.9856474 * d) + 1.915 * sinD(g) + 0.020 * sinD(2 * g);
    const Lm = 218.316 + 13.176396 * d, Mm = 134.963 + 13.064993 * d;
    const D = 297.850 + 12.190749 * d, F = 93.272 + 13.229350 * d;
    const lm = Lm + 6.289 * sinD(Mm) + 1.274 * sinD(2 * D - Mm) + 0.658 * sinD(2 * D)
      + 0.214 * sinD(2 * Mm) - 0.186 * sinD(g) - 0.114 * sinD(2 * F);
    return norm(lm - ls);
  };
  A.moonQuarter = ms => Math.floor(A.moonAngle(ms) / 90) % 4;
  A.illumination = ms => (1 - cosD(A.moonAngle(ms))) / 2;
  // Market-local minutes of a UTC ms, relative to local midnight of `day` (can be <0 or >1440)
  function localMins(ms, tz, day) {
    const p = tzParts(ms, tz);
    const k = Date.UTC(p.y, p.mo - 1, p.d, p.h, p.mi);
    const [y, m, dd] = day.split('-').map(Number);
    return (k - Date.UTC(y, m - 1, dd)) / 60000;
  }
  // UTC ms for a market-local minute of `day` (approximate via offset at local noon)
  function utcOfLocal(day, mins, tz) {
    const [y, m, d] = day.split('-').map(Number);
    const guess = Date.UTC(y, m - 1, d, 12);
    const off = localMins(guess, tz, day) - 720; // local - utc, minutes
    return Date.UTC(y, m - 1, d) + (mins - off) * 60000;
  }
  A.utcOfLocal = utcOfLocal;
  // Planetary hours covering the local calendar day: [{start,end (local mins), ruler, night, n}]
  const hourCache = {};
  A.hoursFor = function (day, lat, lon, tz) {
    const ck = day + '|' + lat + '|' + lon + '|' + tz;
    if (hourCache[ck]) return hourCache[ck];
    const [y, m, d] = day.split('-').map(Number);
    const t0 = A.sunTimes(y, m, d, lat, lon);
    const nx = new Date(Date.UTC(y, m - 1, d + 1)), pv = new Date(Date.UTC(y, m - 1, d - 1));
    const t1 = A.sunTimes(nx.getUTCFullYear(), nx.getUTCMonth() + 1, nx.getUTCDate(), lat, lon);
    const tm = A.sunTimes(pv.getUTCFullYear(), pv.getUTCMonth() + 1, pv.getUTCDate(), lat, lon);
    if (!t0 || !t1 || !tm) return (hourCache[ck] = []);
    const wd = new Date(Date.UTC(y, m - 1, d)).getUTCDay();
    const out = [];
    const push = (from, to, startRuler, night, dayName) => {
      let idx = A.PLANETS.indexOf(startRuler);
      const len = (to - from) / 12;
      for (let k = 0; k < 12; k++) {
        out.push({ start: localMins(from + k * len, tz, day), end: localMins(from + (k + 1) * len, tz, day),
          ruler: A.PLANETS[(idx + k) % 7], night, n: k + 1, of: dayName });
      }
    };
    // previous evening's night hours (ruler continues from yesterday's day hours)
    const ywd = (wd + 6) % 7;
    push(tm.set, t0.rise, A.PLANETS[(A.PLANETS.indexOf(A.DAY_RULER[ywd]) + 12) % 7], true, A.DAY_RULER[ywd]);
    push(t0.rise, t0.set, A.DAY_RULER[wd], false, A.DAY_RULER[wd]);
    push(t0.set, t1.rise, A.PLANETS[(A.PLANETS.indexOf(A.DAY_RULER[wd]) + 12) % 7], true, A.DAY_RULER[wd]);
    return (hourCache[ck] = out.filter(h => h.end > 0 && h.start < 1440));
  };
  A.hourAt = function (hours, mins) {
    for (let i = 0; i < hours.length; i++) if (mins >= hours[i].start && mins < hours[i].end) return i;
    return -1;
  };
  // ---- Planet positions: JPL approximate Keplerian elements (Standish), valid 1800–2050 ----
  const EL = {
    Mercury: [0.38709927, 0.00000037, 0.20563593, 0.00001906, 7.00497902, -0.00594749, 252.25032350, 149472.67411175, 77.45779628, 0.16047689, 48.33076593, -0.12534081],
    Venus:   [0.72333566, 0.00000390, 0.00677672, -0.00004107, 3.39467605, -0.00078890, 181.97909950, 58517.81538729, 131.60246718, 0.00268329, 76.67984255, -0.27769418],
    Earth:   [1.00000261, 0.00000562, 0.01671123, -0.00004392, -0.00001531, -0.01294668, 100.46457166, 35999.37244981, 102.93768193, 0.32327364, 0, 0],
    Mars:    [1.52371034, 0.00001847, 0.09339410, 0.00007882, 1.84969142, -0.00813131, -4.55343205, 19140.30268499, -23.94362959, 0.44441088, 49.55953891, -0.29257343],
    Jupiter: [5.20288700, -0.00011607, 0.04838624, -0.00013253, 1.30439695, -0.00183714, 34.39644051, 3034.74612775, 14.72847983, 0.21252668, 100.47390909, 0.20469106],
    Saturn:  [9.53667594, -0.00125060, 0.05386179, -0.00050991, 2.48599187, 0.00193609, 49.95424423, 1222.49362201, 92.59887831, -0.41897216, 113.66242448, -0.28867794]
  };
  function helio(name, T) {
    const k = EL[name];
    const a = k[0] + k[1] * T, e = k[2] + k[3] * T, I = (k[4] + k[5] * T) * RAD;
    const L = k[6] + k[7] * T, wbar = k[8] + k[9] * T, Om = (k[10] + k[11] * T) * RAD;
    const w = wbar * RAD - Om;
    let M = norm(L - wbar); if (M > 180) M -= 360; M *= RAD;
    let E = M + e * Math.sin(M);
    for (let i = 0; i < 8; i++) E -= (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E));
    const xp = a * (Math.cos(E) - e), yp = a * Math.sqrt(1 - e * e) * Math.sin(E);
    const cw = Math.cos(w), sw = Math.sin(w), cO = Math.cos(Om), sO = Math.sin(Om), cI = Math.cos(I);
    const sI = Math.sin(I);
    return [(cw * cO - sw * sO * cI) * xp + (-sw * cO - cw * sO * cI) * yp,
            (cw * sO + sw * cO * cI) * xp + (-sw * sO + cw * cO * cI) * yp,
            (sw * sI) * xp + (cw * sI) * yp];
  }
  // Geocentric ecliptic longitude (degrees, of date) of Sun/planets; Moon via the lunar series
  A.longitude = function (name, ms) {
    if (name === 'Moon') {
      const d = jd(ms) - 2451545.0;
      const g = 357.528 + 0.9856003 * d;
      const Lm = 218.316 + 13.176396 * d, Mm = 134.963 + 13.064993 * d, D = 297.850 + 12.190749 * d, F = 93.272 + 13.229350 * d;
      return norm(Lm + 6.289 * sinD(Mm) + 1.274 * sinD(2 * D - Mm) + 0.658 * sinD(2 * D) + 0.214 * sinD(2 * Mm) - 0.186 * sinD(g) - 0.114 * sinD(2 * F));
    }
    const T = (jd(ms) - 2451545.0) / 36525;
    const e = helio('Earth', T);
    const p = name === 'Sun' ? [0, 0] : helio(name, T);
    return norm(Math.atan2(p[1] - e[1], p[0] - e[0]) / RAD + 1.3969713 * T);
  };
  // Geocentric ecliptic latitude (degrees)
  A.latitude = function (name, ms) {
    if (name === 'Sun') return 0;
    if (name === 'Moon') {
      const d = jd(ms) - 2451545.0, F = 93.272 + 13.229350 * d, Mm = 134.963 + 13.064993 * d, D = 297.850 + 12.190749 * d;
      return 5.128 * sinD(F) + 0.281 * sinD(Mm + F) + 0.278 * sinD(Mm - F) + 0.173 * sinD(2 * D - F);
    }
    const T = (jd(ms) - 2451545.0) / 36525;
    const e = helio('Earth', T), p = helio(name, T);
    const dx = p[0] - e[0], dy = p[1] - e[1], dz = p[2] - e[2];
    return Math.atan2(dz, Math.hypot(dx, dy)) / RAD;
  };
  // Hour angle and altitude of a body at a place (degrees). In-mundo, like astrocartography lines.
  A.horizon = function (name, ms, lat, lon) {
    const T = (jd(ms) - 2451545.0) / 36525;
    const lam = A.longitude(name, ms) * RAD, bet = A.latitude(name, ms) * RAD;
    const eps = (23.4393 - 0.0130 * T) * RAD;
    const ra = Math.atan2(Math.sin(lam) * Math.cos(eps) - Math.tan(bet) * Math.sin(eps), Math.cos(lam)) / RAD;
    const dec = Math.asin(Math.sin(bet) * Math.cos(eps) + Math.cos(bet) * Math.sin(eps) * Math.sin(lam));
    const gmst = 280.46061837 + 360.98564736629 * (jd(ms) - 2451545.0) + 0.000387933 * T * T;
    const H = norm(gmst + lon - ra);                    // 0 = on MC, 180 = on IC
    const alt = Math.asin(sinD(lat) * Math.sin(dec) + cosD(lat) * Math.cos(dec) * cosD(H)) / RAD;
    return { H, alt };
  };
  // Retrograde = geocentric longitude decreasing
  A.isRetro = function (name, ms) {
    if (name === 'Sun' || name === 'Moon') return false;
    let d = A.longitude(name, ms + 432e5) - A.longitude(name, ms - 432e5);
    if (d > 180) d -= 360; if (d < -180) d += 360;
    return d < 0;
  };
  BT.retroStudy = function (bars, o) {
    return BT.conditionStudy(bars, o, ms => A.isRetro(o.planet, ms) ? { k: 'Rx' } : null);
  };
  // Ecliptic longitude of the Ascendant (degrees) at a place
  A.ascendant = function (ms, lat, lon) {
    const T = (jd(ms) - 2451545.0) / 36525, eps = (23.4393 - 0.0130 * T) * RAD;
    const ramc = norm(280.46061837 + 360.98564736629 * (jd(ms) - 2451545.0) + 0.000387933 * T * T + lon) * RAD;
    return norm(Math.atan2(Math.cos(ramc), -(Math.sin(ramc) * Math.cos(eps) + Math.tan(lat * RAD) * Math.sin(eps))) / RAD);
  };
  // Whole-sign house (1–12) of a body: its sign counted from the rising sign
  A.wholeSignHouse = function (name, ms, lat, lon) {
    const s = Math.floor(A.longitude(name, ms) / 30), a = Math.floor(A.ascendant(ms, lat, lon) / 30);
    return ((s - a + 12) % 12) + 1;
  };
  // Times (local minutes of `day`) when `name` crosses ASC (rises), MC, DSC (sets), IC between fromMin and toMin
  A.angleCrossings = function (name, day, lat, lon, tz, fromMin, toMin) {
    const base = utcOfLocal(day, 0, tz), step = 2, out = [];
    let prev = null;
    for (let m = fromMin; m <= toMin + step; m += step) {
      const ms = base + m * 60000, h = A.horizon(name, ms, lat, lon);
      if (prev) {
        const f = (a, b) => prev.m + step * a / (a - b);            // linear interpolation of a zero crossing
        const hp = prev.h.H > 180 ? prev.h.H - 360 : prev.h.H, hc = h.H > 180 ? h.H - 360 : h.H;
        if (hp < 0 && hc >= 0 && hc - hp < 90) out.push({ angle: 'MC', mins: f(hp, hc) });
        if (prev.h.H < 180 && h.H >= 180) out.push({ angle: 'IC', mins: f(prev.h.H - 180, h.H - 180) });
        if (prev.h.alt < 0 && h.alt >= 0) out.push({ angle: 'ASC', mins: f(prev.h.alt, h.alt) });
        if (prev.h.alt >= 0 && h.alt < 0) out.push({ angle: 'DSC', mins: f(prev.h.alt, h.alt) });
      }
      prev = { m, h };
    }
    return out.filter(e => e.mins >= fromMin && e.mins <= toMin);
  };

  // ---- Event study: price move in the W minutes after a planet crosses an angle ----
  // o: {planet, angles:Set, windowMin, lat, lon, tz, sessionStart, sessionEnd, barMin, perms}
  BT.angleStudy = function (bars, o) {
    const days = BT.groupDays(bars, o.sessionStart, o.sessionEnd);
    const W = o.windowMin, bm = o.barMin;
    const windowRet = (D, m) => {                        // open of first bar at/after m → close of last bar ending by m+W
      const b = D.bars; let i = b.findIndex(x => x.mins >= m);
      if (i < 0) return null;
      let k = -1;
      for (let j = i; j < b.length && b[j].mins + bm <= m + W + 0.001; j++) k = j;
      if (k < i) return null;
      if (b[k].mins + bm < m + W - bm) return null;     // window cut short by a data gap / session end
      return Math.log(b[k].c / b[i].o);
    };
    const events = [];
    days.forEach((D, di) => {
      const xs = A.angleCrossings(o.planet, D.day, o.lat, o.lon, o.tz, o.sessionStart, o.sessionEnd - W);
      for (const x of xs) {
        if (!o.angles.has(x.angle)) continue;
        const r = windowRet(D, Math.ceil(x.mins / bm) * bm);
        if (r === null) continue;
        const rx = A.isRetro(o.planet, utcOfLocal(D.day, x.mins, o.tz));
        if (o.motion === 'direct' && rx) continue;
        if (o.motion === 'retro' && !rx) continue;
        events.push({ day: D.day, di, angle: x.angle, mins: x.mins, ret: r, rx });
      }
    });
    const n = events.length, up = events.filter(e => e.ret > 0).length;
    const meanRet = n ? events.reduce((s, e) => s + e.ret, 0) / n : 0;
    // Baseline: same clock-time windows on randomly chosen other days (controls for time-of-day habits)
    let seed = 4242; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    const perms = o.perms || 500, nd = days.length;
    let geUp = 0, leUp = 0, sumBaseUp = 0, sumBaseRet = 0, cnt = 0, geRet = 0;
    for (let p = 0; p < perms; p++) {
      let u = 0, s = 0, c = 0;
      for (const e of events) {
        let r = null, tries = 0;
        while (r === null && tries++ < 5) {
          const j = Math.floor(rnd() * nd); if (j === e.di) continue;
          r = windowRet(days[j], Math.ceil(e.mins / bm) * bm);
        }
        if (r === null) continue;
        c++; s += r; if (r > 0) u++;
      }
      if (!c) continue;
      cnt++; sumBaseUp += u / c; sumBaseRet += s / c;
      if (u / c >= up / n) geUp++;
      if (u / c <= up / n) leUp++;
      if (s / c >= meanRet) geRet++;
    }
    const byAngle = {};
    for (const a of ['ASC', 'MC', 'DSC', 'IC']) {
      const es = events.filter(e => e.angle === a);
      byAngle[a] = { n: es.length, up: es.filter(e => e.ret > 0).length, mean: es.length ? es.reduce((s, e) => s + e.ret, 0) / es.length : 0 };
    }
    for (const [k, f] of [['Direct', e => !e.rx], ['Retrograde', e => e.rx]]) {
      const es = events.filter(f);
      byAngle[k] = { n: es.length, up: es.filter(e => e.ret > 0).length, mean: es.length ? es.reduce((s, e) => s + e.ret, 0) / es.length : 0 };
    }
    // Wilson 95% interval for the up-rate
    const z = 1.96, ph = n ? up / n : 0, den = 1 + z * z / n;
    const ci = n ? [(ph + z * z / (2 * n) - z * Math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n))) / den,
                    (ph + z * z / (2 * n) + z * Math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n))) / den] : [0, 0];
    return { days: nd, events, n, up, upRate: ph, ci, meanRet,
      baseUp: cnt ? sumBaseUp / cnt : 0, baseRet: cnt ? sumBaseRet / cnt : 0,
      pUp: (geUp + 1) / (cnt + 1), pDown: (leUp + 1) / (cnt + 1), pRet: (geRet + 1) / (cnt + 1), perms: cnt, byAngle };
  };

  A.SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces'];
  // body: planet name or 'ASC' (rising sign at lat/lon)
  BT.signStudy = function (bars, o) {
    return BT.conditionStudy(bars, o, ms => {
      const lon = o.body === 'ASC' ? A.ascendant(ms, o.lat, o.lon) : A.longitude(o.body, ms);
      return Math.floor(lon / 30) === o.sign ? { k: A.SIGNS[o.sign] } : null;
    });
  };
  BT.wholeSignStudy = function (bars, o) {
    return BT.conditionStudy(bars, o, ms => { const h = A.wholeSignHouse(o.planet, ms, o.lat, o.lon); return o.houses.has(h) ? { k: 'H' + h } : null; });
  };

  A.ASPECTS = { conj: [0, 'conjunction'], sext: [60, 'sextile'], sq: [90, 'square'], tri: [120, 'trine'], opp: [180, 'opposition'] };
  A.ASPECT_SETS = { conj: ['conj'], sq: ['sq'], opp: ['opp'], tri: ['tri'], sext: ['sext'], hard: ['conj', 'sq', 'opp'], conjopp: ['conj', 'opp'], soft: ['sext', 'tri'], all: ['conj', 'sext', 'sq', 'tri', 'opp'] };
  // Which aspect (if any) Moon makes to `planet` at ms, within orb degrees.
  // phase: 'both' | 'applying' (Moon still closing on exact) | 'separating' (past exact). The Moon is always the faster body.
  A.moonAspect = function (planet, ms, set, orb, phase) {
    const d = norm(A.longitude('Moon', ms) - A.longitude(planet, ms));   // grows as the Moon moves on
    for (const k of A.ASPECT_SETS[set]) {
      const ang = A.ASPECTS[k][0];
      for (const target of (ang === 0 || ang === 180) ? [ang] : [ang, 360 - ang]) {
        const ahead = norm(target - d);          // degrees still to go until exact
        const past = norm(d - target);           // degrees since exact
        const applying = ahead > 0 && ahead <= orb, separating = past <= orb;
        if (applying && phase !== 'separating') return { k, sep: ahead, applying: true, waxing: target <= 180 };
        if (separating && phase !== 'applying') return { k, sep: past, applying: false, waxing: target <= 180 };
      }
    }
    return null;
  };
  // UTC ms of a bar's midpoint (cached UTC offset per day)
  const offCache = {};
  A.barUTC = function (bar, tz, barMin) {
    const ck = bar.day + tz;
    if (offCache[ck] === undefined) offCache[ck] = utcOfLocal(bar.day, 0, tz) - Date.UTC(...bar.day.split('-').map((x, i) => i === 1 ? x - 1 : +x));
    const [y, m, d] = bar.day.split('-').map(Number);
    return Date.UTC(y, m - 1, d) + offCache[ck] + (bar.mins + barMin / 2) * 60000;
  };

  // ---- Event study: do prices fall while the Moon aspects a planet? ----
  // opts: {planet, set, orb, tz, sessionStart, sessionEnd, barMin, perms}
  BT.aspectStudy = function (bars, o) {
    return BT.conditionStudy(bars, o, ms => A.moonAspect(o.planet, ms, o.set, o.orb, o.phase));
  };
  // Generic: compare bar returns while cond(ms) is truthy (returns {k,...}) vs other session bars
  BT.conditionStudy = function (bars, o, cond) {
    const days = BT.groupDays(bars, o.sessionStart, o.sessionEnd);
    const perDay = [];       // per day: array of {r, active, k}
    let lastActive = null;
    const events = []; let cur = null;
    for (const D of days) {
      const arr = [];
      for (let j = 1; j < D.bars.length; j++) {               // bar-to-bar returns inside the session (no overnight gaps)
        const b = D.bars[j], r = Math.log(b.c / D.bars[j - 1].c);
        const asp = cond(A.barUTC(b, o.tz, o.barMin));
        arr.push({ r, a: !!asp, k: asp ? asp.k : null });
        if (asp) {
          if (!cur || cur.day !== D.day || cur.k !== asp.k || cur.lastJ !== j - 1) {
            cur = { day: D.day, k: asp.k, waxing: asp.waxing, start: b.mins, end: b.mins, ret: 0, n: 0, minSep: asp.sep ?? 0, lastJ: j };
            events.push(cur);
          }
          cur.ret += r; cur.n++; cur.end = b.mins; cur.lastJ = j; cur.minSep = Math.min(cur.minSep, asp.sep ?? 0);
        }
      }
      perDay.push(arr);
    }
    const flat = perDay.flat();
    const meanDiff = (flags) => {
      let sa = 0, na = 0, si = 0, ni = 0;
      for (let i = 0; i < flat.length; i++) { if (flags[i]) { sa += flat[i].r; na++; } else { si += flat[i].r; ni++; } }
      return { ma: na ? sa / na : 0, mi: ni ? si / ni : 0, na, ni };
    };
    const real = flat.map(x => x.a);
    const obs = meanDiff(real);
    const absDiff = (flags) => {
      let sa = 0, na = 0, si = 0, ni = 0;
      for (let i = 0; i < flat.length; i++) { const v = Math.abs(flat[i].r); if (flags[i]) { sa += v; na++; } else { si += v; ni++; } }
      return { ma: na ? sa / na : 0, mi: ni ? si / ni : 0 };
    };
    const obsAbs = absDiff(real);
    let asVol = 0;
    let va = 0, vi = 0;
    for (const x of flat) { if (x.a) va += (x.r - obs.ma) ** 2; else vi += (x.r - obs.mi) ** 2; }
    va /= Math.max(1, obs.na - 1); vi /= Math.max(1, obs.ni - 1);
    const t = (obs.ma - obs.mi) / Math.sqrt(va / Math.max(1, obs.na) + vi / Math.max(1, obs.ni) || 1);
    // Permutation: move each day's aspect pattern to a random other day (keeps time-of-day structure)
    let seed = 99; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    const nd = perDay.length, perms = o.perms || 500;
    let asLow = 0, asHigh = 0;
    const dayFlags = perDay.map(a => a.map(x => x.a));
    for (let p = 0; p < perms; p++) {
      const shift = 1 + Math.floor(rnd() * (nd - 1));
      const flags = [];
      for (let i = 0; i < nd; i++) {
        const src = dayFlags[(i + shift) % nd], len = perDay[i].length;
        for (let j = 0; j < len; j++) flags.push(src[Math.min(j, src.length - 1)] || false);
      }
      const m = meanDiff(flags);
      if (m.ma - m.mi <= obs.ma - obs.mi) asLow++;
      if (m.ma - m.mi >= obs.ma - obs.mi) asHigh++;
      if (o.vol) { const v = absDiff(flags); if (v.ma / (v.mi || 1e-12) >= obsAbs.ma / (obsAbs.mi || 1e-12)) asVol++; }
    }
    const down = events.filter(e => e.ret < 0).length;
    return {
      days: days.length, bars: flat.length, activeBars: obs.na,
      meanActive: obs.ma, meanOther: obs.mi, diff: obs.ma - obs.mi, t,
      absActive: obsAbs.ma, absOther: obsAbs.mi, volRatio: obsAbs.mi ? obsAbs.ma / obsAbs.mi : 0, pVol: (asVol + 1) / (perms + 1),
      pLower: (asLow + 1) / (perms + 1), pHigher: (asHigh + 1) / (perms + 1), perms,
      events, eventsDown: down, eventsUp: events.length - down,
      avgEventRet: events.length ? events.reduce((s, e) => s + e.ret, 0) / events.length : 0
    };
  };

  A.DEFAULT_QUALITIES ={ Saturn: 'cd', Jupiter: 'hm', Mars: 'hd', Sun: 'hd', Venus: 'cm', Mercury: 'cd', Moon: 'cm' };

  // ---------- Strategies ----------
  // onBar(j, dayBars, pos) runs at the CLOSE of bar j and may return:
  //   {entry:{side, stop, target?, targetR?}}  -> filled at next bar's open
  //   {exit:true}                               -> market exit at next bar's open
  //   {target: price}                           -> update open position's limit target
  BT.STRATEGIES = {
    orb: {
      name: 'Opening Range Breakout',
      blurb: 'Marks the high and low of the first N minutes. Buys a close above the range, shorts a close below it. Stop on the other side (or middle) of the range.',
      params: [
        { key: 'orMinutes', label: 'Opening range (minutes)', def: 15, step: 5, sweep: '5,10,15,20,30,45,60' },
        { key: 'targetR', label: 'Profit target (R, 0 = hold to flat)', def: 2, step: 0.5, sweep: '0,1,1.5,2,3,4' },
        { key: 'stopMode', label: 'Stop placement', def: 'range', options: [['range', 'Other side of range'], ['mid', 'Middle of range']] },
        { key: 'minRangePct', label: 'Skip day if range < % of price', def: 0, step: 0.05, sweep: '0,0.1,0.2,0.3,0.5' }
      ],
      create(p, ctx) {
        let hi, lo, ready, valid, prevC;
        return {
          dayStart() { hi = -Infinity; lo = Infinity; ready = false; valid = true; prevC = null; },
          onBar(j, b, pos) {
            const bar = b[j];
            if (bar.mins < ctx.sessionStart + p.orMinutes) {
              if (bar.mins >= ctx.sessionStart) { hi = Math.max(hi, bar.h); lo = Math.min(lo, bar.l); }
              prevC = bar.c; return null;
            }
            if (!ready) {
              ready = true;
              if (hi === -Infinity) valid = false;
              else if ((hi - lo) / bar.c * 100 < p.minRangePct || hi === lo) valid = false;
            }
            let sig = null;
            if (valid && !pos) {
              const mid = (hi + lo) / 2;
              if (bar.c > hi && (prevC === null || prevC <= hi))
                sig = { entry: { side: 1, stop: p.stopMode === 'mid' ? mid : lo, targetR: p.targetR } };
              else if (bar.c < lo && (prevC === null || prevC >= lo))
                sig = { entry: { side: -1, stop: p.stopMode === 'mid' ? mid : hi, targetR: p.targetR } };
            }
            prevC = bar.c;
            return sig;
          }
        };
      }
    },
    vwap: {
      name: 'VWAP Reversion',
      blurb: 'Fades stretches away from the session VWAP. Buys a close more than K standard deviations below VWAP (shorts above), targets a return to VWAP.',
      params: [
        { key: 'warmup', label: 'Warm-up before trading (minutes)', def: 30, step: 5, sweep: '15,30,45,60' },
        { key: 'entrySd', label: 'Entry stretch (std devs from VWAP)', def: 2, step: 0.25, sweep: '1.5,1.75,2,2.25,2.5,3' },
        { key: 'stopSd', label: 'Stop distance (extra std devs)', def: 1, step: 0.25, sweep: '0.5,0.75,1,1.5,2' }
      ],
      create(p, ctx) {
        let pv, vv, pv2;
        return {
          dayStart() { pv = 0; vv = 0; pv2 = 0; },
          onBar(j, b, pos) {
            const bar = b[j];
            const tp = (bar.h + bar.l + bar.c) / 3;
            const v = ctx.hasVol ? (bar.v > 0 ? bar.v : 0) : 1;
            pv += tp * v; vv += v; pv2 += tp * tp * v;
            if (!vv) return null;
            const vwap = pv / vv;
            const sd = Math.sqrt(Math.max(0, pv2 / vv - vwap * vwap));
            if (pos) return { target: vwap };
            if (bar.mins < ctx.sessionStart + p.warmup || sd <= 0) return null;
            if (bar.c < vwap - p.entrySd * sd) return { entry: { side: 1, stop: bar.c - p.stopSd * sd, target: vwap } };
            if (bar.c > vwap + p.entrySd * sd) return { entry: { side: -1, stop: bar.c + p.stopSd * sd, target: vwap } };
            return null;
          }
        };
      }
    },
    ema: {
      name: 'EMA Crossover',
      blurb: 'Goes long when the fast EMA crosses above the slow EMA, short on the cross below. Stop is a multiple of ATR; exits on the opposite cross.',
      params: [
        { key: 'fast', label: 'Fast EMA (bars)', def: 9, step: 1, sweep: '5,8,9,12,15' },
        { key: 'slow', label: 'Slow EMA (bars)', def: 21, step: 1, sweep: '20,21,26,34,50' },
        { key: 'atrMult', label: 'Stop (× ATR 14)', def: 1.5, step: 0.25, sweep: '1,1.5,2,2.5,3' },
        { key: 'targetR', label: 'Profit target (R, 0 = none)', def: 0, step: 0.5, sweep: '0,1,2,3' },
        { key: 'exitOnCross', label: 'Exit on opposite cross', def: 'yes', options: [['yes', 'Yes'], ['no', 'No']] }
      ],
      create(p, ctx) {
        let ef = null, es = null, atr = null, prevC = null, prevDiff = null, count = 0;
        const kf = 2 / (p.fast + 1), ks = 2 / (p.slow + 1), ka = 1 / 14;
        return {
          dayStart() {},
          onBar(j, b, pos) {
            const bar = b[j];
            const tr = prevC === null ? bar.h - bar.l : Math.max(bar.h - bar.l, Math.abs(bar.h - prevC), Math.abs(bar.l - prevC));
            atr = atr === null ? tr : atr + ka * (tr - atr);
            ef = ef === null ? bar.c : ef + kf * (bar.c - ef);
            es = es === null ? bar.c : es + ks * (bar.c - es);
            prevC = bar.c; count++;
            const diff = ef - es;
            const up = prevDiff !== null && prevDiff <= 0 && diff > 0;
            const dn = prevDiff !== null && prevDiff >= 0 && diff < 0;
            prevDiff = diff;
            if (count < Math.max(p.slow, 14)) return null;
            if (pos) {
              if (p.exitOnCross === 'yes' && ((pos.side > 0 && dn) || (pos.side < 0 && up))) return { exit: true };
              return null;
            }
            const tR = p.targetR > 0 ? p.targetR : 0;
            if (up) return { entry: { side: 1, stop: bar.c - p.atrMult * atr, targetR: tR } };
            if (dn) return { entry: { side: -1, stop: bar.c + p.atrMult * atr, targetR: tR } };
            return null;
          }
        };
      }
    }
  };

  const ACT = [['long', 'Buy (long)'], ['short', 'Sell short'], ['skip', 'Stay out']];
  const QOPT = [['hd', 'Hot & dry'], ['hm', 'Hot & moist'], ['cd', 'Cold & dry'], ['cm', 'Cold & moist']];
  BT.STRATEGIES.astro = {
    name: 'Planetary Hours + Moon (Picatrix qualities)',
    blurb: 'At the start of each planetary hour, takes the position you assign to the ruling planet\'s quality (hot/cold, moist/dry). The moon\'s quarter can confirm or veto. Exits when the hour ends, at the stop, or at the close. Hours are computed from sunrise and sunset at the exchange.',
    params: [
      { header: 'Timing' },
      { key: 'timing', label: 'Which ruler sets the bias', def: 'hour', options: [['hour', 'Planetary hour ruler'], ['day', 'Planetary day ruler']] },
      { key: 'moonMode', label: 'Moon quarter filter', def: 'ignore', options: [['ignore', 'Ignore the moon'], ['heat', 'Moon must match hot/cold'], ['full', 'Moon must match both qualities'], ['moonOnly', 'Use the moon quarter instead of planets']] },
      { header: 'What to do in each quality' },
      { key: 'hd', label: 'Hot & dry', def: 'long', options: ACT },
      { key: 'hm', label: 'Hot & moist', def: 'long', options: ACT },
      { key: 'cd', label: 'Cold & dry', def: 'short', options: ACT },
      { key: 'cm', label: 'Cold & moist', def: 'skip', options: ACT },
      { header: 'Risk' },
      { key: 'atrMult', label: 'Stop (× ATR 14)', def: 2, step: 0.25, sweep: '1,1.5,2,2.5,3,4' },
      { key: 'targetR', label: 'Profit target (R, 0 = hold for the hour)', def: 0, step: 0.5, sweep: '0,1,1.5,2,3' },
      { key: 'hold', label: 'If the next hour gives the same direction', def: 'yes', options: [['yes', 'Keep holding'], ['no', 'Exit anyway']] },
      { header: 'Planet qualities (traditions differ; set to your source)' },
      ...A.PLANETS.map(p => ({ key: 'q' + p, label: p, def: A.DEFAULT_QUALITIES[p], options: QOPT })),
      { header: 'Exchange location (for sunrise/sunset)' },
      { key: 'lat', label: 'Latitude', def: 40.7069, step: 0.01, noSweep: true },
      { key: 'lon', label: 'Longitude (west is negative)', def: -74.0113, step: 0.01, noSweep: true }
    ],
    // Bias for a market-local minute of a day -> {dir, ruler, quality, moonQ, hourIdx}
    bias(p, tz, day, mins) {
      const hours = A.hoursFor(day, p.lat, p.lon, tz);
      const hi = A.hourAt(hours, mins);
      if (hi < 0) return { dir: 0, hourIdx: -1 };
      const h = hours[hi];
      const ruler = p.timing === 'day' ? (h.of) : h.ruler;
      const mq = A.moonQuarter(A.utcOfLocal(day, mins, tz));
      const moonQual = A.MOON_Q[mq].q;
      const q = p.moonMode === 'moonOnly' ? moonQual : p['q' + ruler];
      let act = p[q];
      if (p.moonMode === 'heat' && q[0] !== moonQual[0]) act = 'skip';
      if (p.moonMode === 'full' && q !== moonQual) act = 'skip';
      const dir = act === 'long' ? 1 : act === 'short' ? -1 : 0;
      const key = p.moonMode === 'moonOnly' ? 'm' + mq : (p.timing === 'day' ? 'd' : 'h' + hi);
      return { dir, ruler, quality: q, moonQ: mq, hourIdx: key, hour: h };
    },
    create(p, ctx) {
      const self = BT.STRATEGIES.astro;
      let atr = null, prevC = null, count = 0, enteredKeys;
      return {
        dayStart() { enteredKeys = new Set(); },
        onBar(j, b, pos) {
          const bar = b[j];
          const tr = prevC === null ? bar.h - bar.l : Math.max(bar.h - bar.l, Math.abs(bar.h - prevC), Math.abs(bar.l - prevC));
          atr = atr === null ? tr : atr + (tr - atr) / 14; prevC = bar.c; count++;
          const nx = b[j + 1];
          if (!nx || count < 14) return null;
          const now = self.bias(p, ctx.tz, bar.day, nx.mins);
          const entry = now.dir !== 0 && !enteredKeys.has(now.hourIdx)
            ? { side: now.dir, stop: bar.c - now.dir * p.atrMult * atr, targetR: p.targetR, tag: now.hourIdx } : null;
          if (pos) {
            if (pos.tag === now.hourIdx) return null;                        // same hour: hold
            if (now.dir === pos.side && p.hold === 'yes') { pos.tag = now.hourIdx; enteredKeys.add(now.hourIdx); return null; }
            if (entry) enteredKeys.add(now.hourIdx);
            return { exit: true, then: entry };
          }
          if (entry) { enteredKeys.add(now.hourIdx); return { entry }; }
          return null;
        }
      };
    }
  };

  const PLANET_OPT = [['Mars', 'Mars'], ['Saturn', 'Saturn'], ['Jupiter', 'Jupiter'], ['Venus', 'Venus'], ['Mercury', 'Mercury'], ['Sun', 'Sun']];
  const SET_OPT = [['conj', 'Conjunction only'], ['sq', 'Square only'], ['opp', 'Opposition only'], ['tri', 'Trine only'], ['sext', 'Sextile only'], ['hard', 'Conjunction, square, opposition'], ['soft', 'Sextile + trine'], ['conjopp', 'Conjunction + opposition'], ['all', 'All five major aspects']];
  const PHASE_OPT = [['both', 'Applying and separating'], ['applying', 'Applying only (before exact)'], ['separating', 'Separating only (after exact)']];
  BT.STRATEGIES.aspect = {
    name: 'Moon–Planet Aspect (e.g. Moon–Mars)',
    blurb: 'Trades only while the Moon is within orb of an aspect to the chosen planet. The default tests "Moon conjunct Mars → price drops": short while the aspect is in orb, exit when it separates, at the stop, or at the close.',
    params: [
      { key: 'planet', label: 'Planet the Moon aspects', def: 'Mars', options: PLANET_OPT },
      { key: 'set', label: 'Aspects that count', def: 'conj', options: SET_OPT },
      { key: 'phase', label: 'Applying or separating', def: 'both', options: PHASE_OPT },
      { key: 'orb', label: 'Orb (degrees; Moon moves ~0.55°/hour)', def: 5, step: 0.5, sweep: '1,2,3,4,5,6,8,10' },
      { key: 'action', label: 'During the aspect', def: 'short', options: [['short', 'Sell short'], ['long', 'Buy (long)'], ['flip', 'Buy while applying, short once separating']] },
      { key: 'atrMult', label: 'Stop (× ATR 14)', def: 2, step: 0.25, sweep: '1,1.5,2,3,4' },
      { key: 'targetR', label: 'Profit target (R, 0 = until aspect separates)', def: 0, step: 0.5, sweep: '0,1,2,3' }
    ],
    create(p, ctx) {
      let atr = null, prevC = null, count = 0, entered;
      return {
        dayStart() { entered = new Set(); },
        onBar(j, b, pos) {
          const bar = b[j];
          const tr = prevC === null ? bar.h - bar.l : Math.max(bar.h - bar.l, Math.abs(bar.h - prevC), Math.abs(bar.l - prevC));
          atr = atr === null ? tr : atr + (tr - atr) / 14; prevC = bar.c; count++;
          const nx = b[j + 1];
          if (!nx || count < 14) return null;
          const phase = p.action === 'flip' ? 'both' : p.phase;
          const asp = A.moonAspect(p.planet, A.barUTC(nx, ctx.tz, ctx.barMin || 5), p.set, p.orb, phase);
          const side = !asp ? 0 : p.action === 'flip' ? (asp.applying ? 1 : -1) : p.action === 'long' ? 1 : -1;
          const key = asp ? asp.k + (p.action === 'flip' ? (asp.applying ? '-a' : '-s') : '') : null;
          const entry = asp && !entered.has(key) ? { side, stop: bar.c - side * p.atrMult * atr, targetR: p.targetR, tag: key } : null;
          if (pos) {
            if (!asp) return { exit: true };
            if (side !== pos.side) { if (entry) entered.add(key); return { exit: true, then: entry }; }   // flip at exact
            return null;
          }
          if (entry) { entered.add(key); return { entry }; }
          return null;
        }
      };
    }
  };

  BT.defaultParams = function (stratKey) {
    const o = {};
    for (const p of BT.STRATEGIES[stratKey].params) if (p.key) o[p.key] = p.def;
    return o;
  };

  // ---------- Engine ----------
  // cfg: {strategy, params, sessionStart, sessionEnd, entryStart, entryEnd, flatTime (mins),
  //       direction:'both'|'long'|'short', maxTrades, account, sizing:'risk'|'fixed', risk, shares,
  //       leverage, comm (per share per side), slip (per share per side), days (optional Set of days to include)}
  BT.groupDays = function (bars, sessionStart, sessionEnd) {
    const days = []; let cur = null;
    for (const b of bars) {
      if (b.mins < sessionStart || b.mins >= sessionEnd) continue;
      if (!cur || cur.day !== b.day) { cur = { day: b.day, bars: [] }; days.push(cur); }
      cur.bars.push(b);
    }
    return days;
  };

  BT.run = function (days, cfg, hasVol) {
    const S = BT.STRATEGIES[cfg.strategy];
    const ctx = { sessionStart: cfg.sessionStart, hasVol, tz: cfg.tz || 'America/New_York', barMin: cfg.barMin || 5 };
    const strat = S.create(cfg.params, ctx);
    const trades = [];
    const slip = cfg.slip, comm = cfg.comm;
    for (const D of days) {
      const b = D.bars;
      strat.dayStart(b);
      let last = -1;
      for (let j = 0; j < b.length; j++) if (b[j].mins < cfg.flatTime) last = j;
      let pos = null, pending = null, nToday = 0;
      const close = (bar, raw, fill, reason) => {
        const gross = pos.side * (raw - pos.rawEntry) * pos.qty;
        const commission = 2 * comm * pos.qty;
        const net = pos.side * (fill - pos.entry) * pos.qty - commission;
        trades.push({
          day: D.day, side: pos.side, qty: pos.qty,
          entryMins: pos.entryMins, exitMins: bar.mins,
          entry: pos.entry, exit: fill, stop: pos.stop, target: pos.target,
          risk: pos.risk, gross, net, costs: gross - net, R: pos.risk > 0 ? net / pos.risk : 0, reason, tag: pos.tag
        });
        pos = null;
      };
      for (let j = 0; j <= last; j++) {
        const bar = b[j];
        // 1) pending orders fill at this bar's open
        const fillEntry = (e) => {
            const side = e.side;
            const fill = bar.o + side * slip;
            const dist = side * (fill - e.stop);
            if (dist > 0) {
              let qty;
              if (cfg.sizing === 'risk') qty = Math.floor(cfg.risk / dist);
              else qty = Math.floor(cfg.shares);
              const cap = Math.floor(cfg.account * cfg.leverage / fill);
              qty = Math.max(0, Math.min(qty, cap));
              if (qty > 0) {
                let target = null;
                if (e.target != null) target = e.target;
                else if (e.targetR > 0) target = fill + side * e.targetR * dist;
                pos = { side, qty, entry: fill, rawEntry: bar.o, stop: e.stop, target, entryMins: bar.mins, risk: qty * dist, tag: e.tag };
                nToday++;
              }
            }
        };
        const canEnter = (e) => {
          const dirOK = cfg.direction === 'both' || (cfg.direction === 'long' && e.side > 0) || (cfg.direction === 'short' && e.side < 0);
          return dirOK && nToday < cfg.maxTrades && bar.mins >= cfg.entryStart && bar.mins < cfg.entryEnd;
        };
        if (pending) {
          if (pending.type === 'entry' && !pos) fillEntry(pending.e);
          else if (pending.type === 'exit' && pos) {
            close(bar, bar.o, bar.o - pos.side * slip, 'signal');
            if (pending.then && canEnter(pending.then)) fillEntry(pending.then);
          }
          pending = null;
        }
        // 2) stops & targets inside this bar (stop checked first = conservative)
        if (pos) {
          const s = pos.side;
          if (s > 0) {
            if (bar.o <= pos.stop) close(bar, bar.o, bar.o - slip, 'stop');
            else if (bar.l <= pos.stop) close(bar, pos.stop, pos.stop - slip, 'stop');
            else if (pos.target != null && bar.o >= pos.target) close(bar, bar.o, bar.o, 'target');
            else if (pos.target != null && bar.h >= pos.target) close(bar, pos.target, pos.target, 'target');
          } else {
            if (bar.o >= pos.stop) close(bar, bar.o, bar.o + slip, 'stop');
            else if (bar.h >= pos.stop) close(bar, pos.stop, pos.stop + slip, 'stop');
            else if (pos.target != null && bar.o <= pos.target) close(bar, bar.o, bar.o, 'target');
            else if (pos.target != null && bar.l <= pos.target) close(bar, pos.target, pos.target, 'target');
          }
        }
        // 3) forced flat at the close of the last bar before flat time
        if (pos && j === last) { close(bar, bar.c, bar.c - pos.side * slip, 'flat'); }
        // 4) strategy sees the closed bar
        const sig = strat.onBar(j, b, pos);
        if (j >= last || !sig) continue;
        if (pos) {
          if (sig.exit) pending = { type: 'exit', then: sig.then || null };
          else if (sig.target != null) pos.target = sig.target;
        } else if (sig.entry) {
          const nx = b[j + 1];
          const side = sig.entry.side;
          const dirOK = cfg.direction === 'both' || (cfg.direction === 'long' && side > 0) || (cfg.direction === 'short' && side < 0);
          if (dirOK && nToday < cfg.maxTrades && nx.mins >= cfg.entryStart && nx.mins < cfg.entryEnd)
            pending = { type: 'entry', e: sig.entry };
        }
      }
    }
    return trades;
  };

  // ---------- Statistics ----------
  BT.stats = function (trades, dayList, account) {
    const n = trades.length;
    const st = { trades: n, days: dayList.length };
    let gp = 0, gl = 0, w = 0, l = 0, costs = 0, gross = 0, sumR = 0, streak = 0, maxStreak = 0;
    for (const t of trades) {
      costs += t.costs; gross += t.gross; sumR += t.R;
      if (t.net > 0) { gp += t.net; w++; streak = 0; }
      else { gl += -t.net; l++; streak++; maxStreak = Math.max(maxStreak, streak); }
    }
    st.net = gp - gl; st.gross = gross; st.costs = costs;
    st.winRate = n ? w / n : 0;
    st.avgWin = w ? gp / w : 0; st.avgLoss = l ? gl / l : 0;
    st.pf = gl > 0 ? gp / gl : (gp > 0 ? Infinity : 0);
    st.expectancy = n ? st.net / n : 0; st.expR = n ? sumR / n : 0;
    st.maxLosingStreak = maxStreak;
    // daily P&L
    const byDay = new Map(dayList.map(d => [d, 0]));
    for (const t of trades) byDay.set(t.day, (byDay.get(t.day) || 0) + t.net);
    const daily = [...byDay.entries()];
    st.daily = daily;
    st.daysTraded = new Set(trades.map(t => t.day)).size;
    let eq = account, peak = account, dd = 0, ddPct = 0;
    const curve = [];
    for (const [d, p] of daily) {
      eq += p; peak = Math.max(peak, eq);
      dd = Math.max(dd, peak - eq); ddPct = Math.max(ddPct, (peak - eq) / peak);
      curve.push([d, eq]);
    }
    st.curve = curve; st.maxDD = dd; st.maxDDPct = ddPct;
    const vals = daily.map(x => x[1]);
    const mean = vals.reduce((a, b) => a + b, 0) / (vals.length || 1);
    const sd = Math.sqrt(vals.reduce((a, b) => a + (b - mean) ** 2, 0) / Math.max(1, vals.length - 1));
    st.sharpe = sd > 0 ? (mean / sd) * Math.sqrt(252) : 0;
    st.bestDay = vals.length ? Math.max(...vals) : 0;
    st.worstDay = vals.length ? Math.min(...vals) : 0;
    st.returnPct = st.net / account;
    return st;
  };

  // ---------- Honest verdict ----------
  BT.verdict = function (all, ins, oos, info) {
    const v = [];
    const money = x => (x < 0 ? '-$' : '$') + Math.abs(x).toLocaleString('en-US', { maximumFractionDigits: 0 });
    if (info.demo) v.push(['bad', 'This is fake, computer-generated data. These results say nothing about any real market. They only show that the tool works. Load a real CSV.']);
    if (all.trades === 0) { v.push(['bad', 'No trades were taken. Check the session times, entry window and that the data covers market hours.']); return v; }
    if (all.trades < 30) v.push(['bad', `Only ${all.trades} trade${all.trades===1?'':'s'}. That's far too few to tell skill from luck. You need at least 100, ideally several hundred.`]);
    else if (all.trades < 100) v.push(['warn', `${all.trades} trades is still a small sample. Treat this as a hint, not proof.`]);
    if (all.days < 60) v.push(['warn', `Only ${all.days} trading days of data. A strategy should survive several months and different market moods (trending, choppy, high and low volatility).`]);
    if (all.net <= 0) v.push(['bad', `It loses money after costs: ${money(all.net)} net. As tested, don't trade it.`]);
    else if (all.pf < 1.2) v.push(['warn', `Profit factor ${all.pf.toFixed(2)} is thin. Small changes in slippage or fills could wipe out the edge.`]);
    if (all.gross > 0 && all.costs > 0.5 * all.gross) v.push(['warn', `Costs eat ${Math.round(all.costs / all.gross * 100)}% of the gross profit. The edge is mostly paying your broker.`]);
    if (all.gross <= 0 && all.trades > 0) v.push(['bad', 'It loses money even before commissions and slippage, so there is no edge to protect.']);
    if (ins && oos && ins.trades >= 10 && oos.trades >= 5) {
      if (ins.net > 0 && oos.net <= 0) v.push(['bad', `Profitable in the in-sample period (${money(ins.net)}) but lost money out-of-sample (${money(oos.net)}). That's the classic sign of a strategy fit to old noise.`]);
      else if (ins.net > 0 && oos.net > 0 && oos.expR < ins.expR * 0.5) v.push(['warn', `Out-of-sample results per trade are less than half the in-sample ones (${oos.expR.toFixed(2)}R vs ${ins.expR.toFixed(2)}R). Expect live results to be worse still.`]);
      else if (ins.net > 0 && oos.net > 0) v.push(['good', `It held up on data it wasn't tuned on (out-of-sample ${money(oos.net)}, ${oos.expR.toFixed(2)}R per trade). That's encouraging, but not proof.`]);
    }
    if (all.net > 0 && all.bestDay > 0.5 * all.net) v.push(['warn', `One day made ${Math.round(all.bestDay / all.net * 100)}% of the total profit. Without that day the picture changes a lot.`]);
    if (all.maxLosingStreak >= 8) v.push(['warn', `It had ${all.maxLosingStreak} losses in a row. Ask yourself honestly whether you would keep following it through that.`]);
    if (all.net > 0 && all.maxDD > all.net) v.push(['warn', `The worst drawdown (${money(all.maxDD)}) was bigger than the total profit (${money(all.net)}).`]);
    if (!info.hasVol && info.strategy === 'vwap') v.push(['warn', 'Your file has no volume column, so "VWAP" here is really a plain time-weighted average.']);
    if (info.strategy === 'astro') {
      v.push(['info', 'For context: planetary hours and hot/cold/wet/dry qualities have never been tested on markets in published research. A moon effect has been found in stock index returns (about 3–5% a year higher around new moons than full moons), but that\'s roughly 0.01–0.02% a day, far smaller than normal intraday swings.']);
      if (info.control) {
        const c = info.control;
        const msg = `Random-assignment test: we shuffled which planet gets which quality ${c.n} times and reran. Your assignment beat ${c.beat} of ${c.n} shuffles (median shuffle ${money(c.median)}).`;
        if (c.beat / c.n >= 0.95) v.push(['good', msg + ' That\'s unusual for chance alone. Confirm it holds out-of-sample and on other symbols before trusting it.']);
        else if (c.beat / c.n >= 0.75) v.push(['warn', msg + ' Better than most, but random assignments do this often. It isn\'t evidence yet.']);
        else v.push(['bad', msg + ' Random planet–quality assignments do about as well or better, so the qualities aren\'t adding anything here.']);
      }
    }
    if (!v.some(x => x[0] !== 'good')) v.push(['good', 'No red flags in this run. Next steps: test other symbols and periods, then paper trade it live before using real money.']);
    v.push(['info', 'Backtests flatter. Real fills are worse, especially on stops and fast moves. This assumes you get the next bar\'s open plus your slippage setting, and it can\'t see what happens inside a bar.']);
    return v;
  };

  // ---------- Calendar volatility: per-day range and |return| grouped by month and weekday ----------
  BT.calendarStats = function (bars, sessionStart, sessionEnd) {
    const days = BT.groupDays(bars, sessionStart, sessionEnd).filter(D => D.bars.length > 3);
    const rows = days.map(D => {
      const b = D.bars, hi = Math.max(...b.map(x => x.h)), lo = Math.min(...b.map(x => x.l));
      const [y, m, d] = D.day.split('-').map(Number);
      return { day: D.day, month: m, wd: new Date(Date.UTC(y, m - 1, d)).getUTCDay(), range: (hi - lo) / b[0].o, ret: b[b.length - 1].c / b[0].o - 1 };
    });
    const group = key => {
      const g = {};
      for (const r of rows) { const k = key(r); (g[k] = g[k] || []).push(r); }
      return g;
    };
    const summarize = arr => ({ n: arr.length, range: arr.reduce((s, r) => s + r.range, 0) / arr.length,
      bigDays: arr.filter(r => Math.abs(r.ret) > 0.01).length / arr.length, up: arr.filter(r => r.ret > 0).length / arr.length });
    const all = summarize(rows);
    const byMonth = Object.entries(group(r => r.month)).map(([k, a]) => ({ k: +k, ...summarize(a), years: new Set(a.map(r => r.day.slice(0, 4))).size }));
    const byWd = Object.entries(group(r => r.wd)).map(([k, a]) => ({ k: +k, ...summarize(a) }));
    return { all, byMonth: byMonth.sort((a, b) => a.k - b.k), byWd: byWd.sort((a, b) => a.k - b.k), rows };
  };

  // ---------- Your own dates: are those days (± a few days) different? ----------
  // dates: array of 'YYYY-MM-DD'; before/after: trading days around each date to include
  BT.customDatesStudy = function (bars, o) {
    const cal = BT.calendarStats(bars, o.sessionStart, o.sessionEnd), rows = cal.rows;
    const idx = new Map(rows.map((r, i) => [r.day, i]));
    const flag = new Array(rows.length).fill(false);
    let matched = 0;
    for (const d of o.dates) {
      let i = idx.get(d);
      if (i === undefined) { i = rows.findIndex(r => r.day >= d); if (i < 0 || rows[i].day.slice(0, 7) !== d.slice(0, 7) && Date.parse(rows[i].day) - Date.parse(d) > 5 * 864e5) continue; }
      matched++;
      for (let k = Math.max(0, i - o.before); k <= Math.min(rows.length - 1, i + o.after); k++) flag[k] = true;
    }
    const stat = f => {
      const a = rows.filter((r, i) => f(i));
      if (!a.length) return { n: 0, range: 0, ret: 0, up: 0 };
      return { n: a.length, range: a.reduce((s, r) => s + r.range, 0) / a.length, ret: a.reduce((s, r) => s + r.ret, 0) / a.length, up: a.filter(r => r.ret > 0).length / a.length };
    };
    const inS = stat(i => flag[i]), outS = stat(i => !flag[i]);
    // permutation: circularly shift the flagged pattern
    let seed = 777; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    const perms = o.perms || 1000, n = rows.length; let geVol = 0, geRet = 0, leRet = 0;
    for (let p = 0; p < perms; p++) {
      const s = 1 + Math.floor(rnd() * (n - 1));
      let ra = 0, rr = 0, c = 0;
      for (let i = 0; i < n; i++) if (flag[(i + s) % n]) { ra += rows[i].range; rr += rows[i].ret; c++; }
      if (!c) continue;
      if (ra / c >= inS.range) geVol++;
      if (rr / c >= inS.ret) geRet++;
      if (rr / c <= inS.ret) leRet++;
    }
    return { matched, total: o.dates.length, inS, outS, ratio: outS.range ? inS.range / outS.range : 0,
      pVol: (geVol + 1) / (perms + 1), pUp: (geRet + 1) / (perms + 1), pDown: (leRet + 1) / (perms + 1), perms,
      days: rows.filter((r, i) => flag[i]) };
  };

  // ---------- Daily data + 8-phase moon study ----------
  A.PHASES8 = ['New Moon', 'Waxing Crescent', 'First Quarter', 'Waxing Gibbous', 'Full Moon', 'Waning Gibbous', 'Last Quarter', 'Waning Crescent'];
  BT.parseDaily = function (text) {
    const lines = text.replace(/\r/g, '').split('\n').filter(l => l.trim());
    const first = lines[0];
    const delim = [',', ';', '\t'].map(d => [d, first.split(d).length]).sort((a, b) => b[1] - a[1])[0][0];
    const head = first.split(delim).map(h => h.trim().replace(/^"|"$/g, '').toLowerCase());
    let iD = head.findIndex(h => ['date', 'time', 'datetime', 'timestamp', 'day'].includes(h));
    let iC = head.findIndex(h => h === 'adj close' || h === 'adj_close' || h === 'adjclose');
    const adjusted = iC >= 0;
    if (iC < 0) iC = head.findIndex(h => h === 'close' || h === 'last' || h.startsWith('close'));
    if (iD < 0 || iC < 0) throw new Error('Need a date column and a close column. Header seen: ' + head.join(', '));
    const m = new Map();
    for (let k = 1; k < lines.length; k++) {
      const c = lines[k].split(delim), raw = (c[iD] || '').trim().replace(/^"|"$/g, ''), cl = +c[iC];
      if (!isFinite(cl) || cl <= 0) continue;
      let day = null;
      if (/^\d{9,13}$/.test(raw)) { let n = +raw; if (n < 1e12) n *= 1000; day = new Date(n).toISOString().slice(0, 10); }
      else { const x = raw.match(/^(\d{4})[-\/.](\d{1,2})[-\/.](\d{1,2})/) || raw.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})/);
        if (x) day = x[1].length === 4 ? `${x[1]}-${pad(+x[2])}-${pad(+x[3])}` : `${x[3]}-${pad(+x[1])}-${pad(+x[2])}`; }
      if (day) m.set(day, cl);
    }
    const rows = [...m.entries()].sort((a, b) => a[0] < b[0] ? -1 : 1).map(([day, c]) => ({ day, c }));
    if (rows.length < 50) throw new Error('Fewer than 50 daily rows found.');
    return { rows, adjusted };
  };
  // o: {tz, closeMin, convention:'centered'|'start', removeTop, perms, split}
  BT.moonPhaseStudy = function (daily, o) {
    const rows = daily.rows, rets = [];
    for (let i = 1; i < rows.length; i++) {
      const ms = utcOfLocal(rows[i].day, o.closeMin, o.tz), ang = A.moonAngle(ms);
      const ph = o.convention === 'start' ? Math.floor(ang / 45) % 8 : Math.floor(((ang + 22.5) % 360) / 45);
      rets.push({ day: rows[i].day, r: Math.log(rows[i].c / rows[i - 1].c), ph });
    }
    // optionally drop the N biggest absolute days
    let use = rets;
    if (o.removeTop > 0) {
      const cut = new Set([...rets].sort((a, b) => Math.abs(b.r) - Math.abs(a.r)).slice(0, o.removeTop).map(x => x.day));
      use = rets.filter(x => !cut.has(x.day));
    }
    const sums = r => { const s = new Array(8).fill(0), n = new Array(8).fill(0); for (const x of r) { s[x.ph] += x.r; n[x.ph]++; } return { s, n }; };
    const tot = sums(use);
    const phases = A.PHASES8.map((name, k) => {
      const xs = use.filter(x => x.ph === k).map(x => x.r), mean = xs.reduce((a, b) => a + b, 0) / (xs.length || 1);
      const sd = Math.sqrt(xs.reduce((a, b) => a + (b - mean) ** 2, 0) / Math.max(1, xs.length - 1));
      return { name, days: xs.length, cum: Math.exp(tot.s[k]) - 1, mean, t: sd ? mean / (sd / Math.sqrt(xs.length)) : 0, up: xs.filter(v => v > 0).length / (xs.length || 1) };
    });
    // cumulative curves (sampled weekly-ish)
    const curve = A.PHASES8.map(() => []), labels = [], acc = new Array(8).fill(0);
    use.forEach((x, i) => { acc[x.ph] += x.r; if (i % 5 === 0 || i === use.length - 1) { labels.push(x.day); acc.forEach((v, k) => curve[k].push((Math.exp(v) - 1) * 100)); } });
    // split before/after
    const splitDay = o.split || '2009-01-01';
    const half = f => { const z = sums(use.filter(f)); return z.s.map((v, k) => ({ cum: Math.exp(v) - 1, days: z.n[k] })); };
    const before = half(x => x.day < splitDay), after = half(x => x.day >= splitDay);
    // permutation: shift the phase labels by a random number of trading days (keeps the 8-phase rhythm, breaks the link to the sky)
    let seed = 2026; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    const perms = o.perms || 1000, n = use.length, phs = use.map(x => x.ph);
    const realBest = Math.max(...tot.s), realSpread = Math.max(...tot.s) - Math.min(...tot.s);
    const wc = 7, realWC = tot.s[wc];
    let geBest = 0, geWC = 0, geSpread = 0;
    for (let p = 0; p < perms; p++) {
      const sh = 5 + Math.floor(rnd() * (n - 10)), s = new Array(8).fill(0);
      for (let i = 0; i < n; i++) s[phs[(i + sh) % n]] += use[i].r;
      if (Math.max(...s) >= realBest) geBest++;
      if (s[wc] >= realWC) geWC++;
      if (Math.max(...s) - Math.min(...s) >= realSpread) geSpread++;
    }
    const best = phases.reduce((a, b) => b.cum > a.cum ? b : a);
    return { phases, curve, labels, before, after, splitDay, first: rows[0].day, last: rows[rows.length - 1].day, days: use.length,
      buyHold: Math.exp(use.reduce((a, x) => a + x.r, 0)) - 1, best, removed: o.removeTop || 0,
      pBest: (geBest + 1) / (perms + 1), pWC: (geWC + 1) / (perms + 1), pSpread: (geSpread + 1) / (perms + 1), perms, adjusted: daily.adjusted };
  };

  if (typeof module !== 'undefined' && module.exports) module.exports = BT;
  else root.BT = BT;
})(typeof window !== 'undefined' ? window : this);
