// clic.mjs <cartella> : il suono del clic sul bottone «Segui» (29/12). Legge dalla pagina l'istante del clic (window.CLIC, lo scrive CARTA.invito) e mette in mix.json clic-bottone-01 e una notina, poi rifa' il mix. Lo chiama render.sh; se il clic non c'e' o il suono c'e' gia', non fa niente.
import {createRequire} from 'module';const require=createRequire('/home/claude/lab/tools/');const p=require('puppeteer-core');import fs from 'fs';import path from 'path';import {spawnSync} from 'child_process';
const d=process.argv[2],D=path.resolve('/home/claude/lab',d),c=D+'/assets/carta.js',J=D+'/mix.json';
if(!fs.existsSync(c)||!fs.existsSync(J)||!fs.readFileSync(c,'utf8').includes('CARTA.bottone'))process.exit(0);
const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files'],headless:'new'}),g=await b.newPage();await g.goto('file://'+D+'/index.html');await new Promise(r=>setTimeout(r,900));
let t=await g.evaluate(()=>{if(window.PAINT)PAINT(1);let c=window.CLIC;const A=window.APRE&&window.APRE.tabella;if(c&&A){for(let i=1;i<A.length;i++)if(c<=A[i][1]||i==A.length-1){const p=A[i-1],q=A[i];c=q[1]==p[1]?p[0]:p[0]+(q[0]-p[0])*(c-p[1])/(q[1]-p[1]);break}}return c||0});await b.close();
const m=JSON.parse(fs.readFileSync(J)),S=(m.sfx||[]).filter(x=>x.f!='clic-bottone-01.wav'&&!x.clic);if(t<=0||t>m.dur-1)process.exit(0);t=Math.round(t*1000)/1000;
const N=[...S,{f:'clic-bottone-01.wav',t:t-.01,g:-5},{f:'vip-ding-01.mp3',t:t+.12,g:-15,clic:1}];if(JSON.stringify(N)==JSON.stringify(m.sfx))process.exit(0);m.sfx=N;fs.writeFileSync(J,JSON.stringify(m));
const o=spawnSync('python3',['tools/mix.py',d],{cwd:'/home/claude/lab'});console.log('clic a',t,(o.stdout+'').trim().split('\n').pop(),(o.stderr+'').slice(-300));
