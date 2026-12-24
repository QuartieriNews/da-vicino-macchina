import {createRequire} from 'module';const require=createRequire('/home/claude/lab/tools/');const p=require('puppeteer-core');
const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files'],headless:'new'});const pg=await b.newPage();await pg.setViewport({width:1600,height:1000});
await pg.goto('file:///home/claude/lab/idea/tavola.html',{waitUntil:'load'});await pg.evaluate(()=>document.fonts.ready);await new Promise(r=>setTimeout(r,400));await pg.screenshot({path:'/tmp/tav.png',fullPage:true});await b.close();
