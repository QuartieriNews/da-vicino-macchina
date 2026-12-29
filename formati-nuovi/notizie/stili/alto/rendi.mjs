import puppeteer from '/home/claude/lab/tools/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
import {spawn} from 'child_process';import fs from 'fs';
const [,,pagina,uscita,lista]=process.argv;
const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:'new',protocolTimeout:600000,args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-gl=angle','--hide-scrollbars']});
const p=await b.newPage();await p.setViewport({width:1080,height:1920});p.on('pageerror',e=>console.log('E',e.message));p.on('console',m=>{if(m.type()==='error')console.log('C',m.text())});
await p.goto('http://localhost:8137/'+pagina);await p.waitForFunction('window.pronto',{timeout:120000});
const {D,F}=await p.evaluate(()=>({D:DUR,F:FPS}));
if(lista){for(const s of lista.split(',')){const i=Math.round(+s*F);await p.evaluate(async i=>{for(let k=Math.max(0,i-3);k<=i;k++)await vai(k)},i);await p.screenshot({path:`${uscita}-${s}.jpg`,type:'jpeg',quality:88})}}
else{const n=Math.round(D*F),ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(F),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-r',String(F),uscita],{stdio:['pipe','inherit','inherit']});const t0=Date.now();
 for(let i=0;i<n;i++){await p.evaluate(i=>vai(i),i);const s=await p.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(s))await new Promise(r=>ff.stdin.once('drain',r));if(i%60===0)console.log(i,'/',n,((Date.now()-t0)/1000|0)+'s')}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('FATTO',((Date.now()-t0)/1000|0)+'s')}
await b.close();
