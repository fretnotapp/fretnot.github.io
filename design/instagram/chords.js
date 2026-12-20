// Draws a chord diagram SVG. frets: 6 values low E..high e, -1 = muted, 0 = open. fingers: same order, 0 = none.
// opts.base: starting fret (1 = at the nut). When set, the grid shifts right to make room for a "4fr" label.
// opts.barre: [fret, fromString, toString] as diagram fret (1-5) and string indexes 0-5.
function chord(name, frets, fingers, opts={}) {
  const hasB=opts.base!==undefined, w=opts.w||170, s=w/(hasB?7:6.2), top=82, fx=hasB?w-5*s-10:(w-5*s)/2, fh=s*1.05;
  const ink=opts.ink||'#2F2318', dot=opts.dot||'#2F2318', nut=!hasB||opts.base===1;
  let g=`<svg width="${w}" height="${top+5*fh+24}" viewBox="0 0 ${w} ${top+5*fh+24}" xmlns="http://www.w3.org/2000/svg" font-family="Figtree,sans-serif">`;
  g+=`<text x="${fx+2.5*s}" y="36" text-anchor="middle" font-size="38" font-weight="800" fill="${ink}">${name}</text>`;
  g+=`<rect x="${fx}" y="${top}" width="${5*s}" height="${nut?5:2}" fill="${ink}"/>`;
  if(hasB&&opts.base>1) g+=`<text x="${fx-8}" y="${top+.5*fh+7}" text-anchor="end" font-size="19" font-weight="800" fill="${ink}">${opts.base}fr</text>`;
  for(let i=1;i<=5;i++) g+=`<line x1="${fx}" x2="${fx+5*s}" y1="${top+i*fh}" y2="${top+i*fh}" stroke="${ink}" stroke-opacity=".35" stroke-width="2"/>`;
  for(let i=0;i<6;i++) g+=`<line y1="${top}" y2="${top+5*fh}" x1="${fx+i*s}" x2="${fx+i*s}" stroke="${ink}" stroke-opacity=".55" stroke-width="2"/>`;
  if(opts.barre){const [bf,a,b]=opts.barre, y=top+(bf-.5)*fh, r=s*.36;
    g+=`<rect x="${fx+a*s-r}" y="${y-r}" width="${(b-a)*s+2*r}" height="${2*r}" rx="${r}" fill="${dot}"/>`;}
  frets.forEach((f,i)=>{const x=fx+i*s;
    if(f<0) g+=`<text x="${x}" y="${top-12}" text-anchor="middle" font-size="22" font-weight="800" fill="#C2410C">×</text>`;
    else if(f===0) g+=`<circle cx="${x}" cy="${top-19}" r="8" fill="none" stroke="#16A34A" stroke-width="3"/>`;
    else {const y=top+(f-.5)*fh; g+=`<circle cx="${x}" cy="${y}" r="${s*.36}" fill="${dot}"/>`;
      if(fingers[i]) g+=`<text x="${x}" y="${y+7}" text-anchor="middle" font-size="${s*.42}" font-weight="800" fill="#fff">${fingers[i]}</text>`;}
  });
  return g+'</svg>';
}
