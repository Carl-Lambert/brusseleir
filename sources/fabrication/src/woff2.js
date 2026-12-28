// node woff2.js police.ttf police.woff2 : meme police, compressee pour le web (tables inchangees)
const fs=require('fs'),z=require('zlib'),[,,a,b]=process.argv,d=fs.readFileSync(a);
const K='cmap head hhea hmtx maxp name OS/2 post cvt  fpgm glyf loca prep CFF  VORG EBDT EBLC gasp hdmx kern LTSH PCLT VDMX vhea vmtx BASE GDEF GPOS GSUB EBSC JSTF MATH CBDT CBLC COLR CPAL SVG  sbix acnt avar bdat bloc bsln cvar fdsc feat fmtx fvar gvar hsty just lcar mort morx opbd prop trak Zapf Silf Glat Gloc Feat Sill'.match(/.{4}(?= |$)/g);
const b128=n=>{const o=[n&127];while(n>>>=7)o.unshift(n&127|128);return Buffer.from(o)};
let T=[];for(let i=0;i<d.readUInt16BE(4);i++){const p=12+16*i,o=d.readUInt32BE(p+8),l=d.readUInt32BE(p+12);T.push([d.toString('latin1',p,p+4),d.subarray(o,o+l)])}
const lo=T.find(t=>t[0]=='loca');T=T.filter(t=>t!=lo);T.splice(T.findIndex(t=>t[0]=='glyf')+1,0,lo); // loca suit glyf
const dir=Buffer.concat(T.map(([t,x])=>{const k=K.indexOf(t),v=t=='glyf'||t=='loca'?0xC0:0;return Buffer.concat([Buffer.from([v|(k<0?63:k)]),k<0?Buffer.from(t,'latin1'):Buffer.alloc(0),b128(x.length)])}));
const raw=Buffer.concat(T.map(t=>t[1])),c=z.brotliCompressSync(raw,{params:{[z.constants.BROTLI_PARAM_MODE]:z.constants.BROTLI_MODE_FONT,[z.constants.BROTLI_PARAM_QUALITY]:11,[z.constants.BROTLI_PARAM_LGWIN]:22,[z.constants.BROTLI_PARAM_SIZE_HINT]:raw.length}});
const h=Buffer.alloc(48),pad=n=>(4-n%4)%4,tot=48+dir.length+c.length,sf=12+16*T.length+T.reduce((s,t)=>s+t[1].length+pad(t[1].length),0);
h.write('wOF2',0,'latin1');d.copy(h,4,0,4);h.writeUInt32BE(tot+pad(tot),8);h.writeUInt16BE(T.length,12);h.writeUInt32BE(sf,16);h.writeUInt32BE(c.length,20);h.writeUInt16BE(1,24);h.writeUInt16BE(32,26);
fs.writeFileSync(b,Buffer.concat([h,dir,c,Buffer.alloc(pad(tot))]));
