import {createRequire} from 'module';const require=createRequire('/home/claude/lab/tools/');const p=require('puppeteer-core');
const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files'],headless:'new'});const pg=await b.newPage();await pg.setViewport({width:1080,height:1920});pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>console.log(m.text()));
await pg.goto('file:///home/claude/lab/idea/index.html',{waitUntil:'load'});
await pg.evaluate(async()=>{for(const x of ['50px Bow','600 50px Cin','700 50px Osw','italic 50px Ser','800 50px Bri'])await document.fonts.load(x);await GRANA.decode()});
for(const n of (process.argv[2]||'1234')){await pg.evaluate(n=>{g=document.getElementById('c').getContext('2d');g.reset?g.reset():0;g.save();window['scena'+n]();g.restore()},n);await pg.screenshot({path:`/tmp/i${n}.png`})}await b.close();
