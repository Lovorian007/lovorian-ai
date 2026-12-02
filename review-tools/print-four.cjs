const path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require(process.env.PW_MODULE||'playwright-core');
(async()=>{const dir=process.argv[2],bin=process.env.CHROME_PATH?null:require('@sparticuz/chromium');
const b=await chromium.launch({executablePath:process.env.CHROME_PATH||await bin.executablePath(),args:bin?bin.args.filter(arg=>arg!=='--single-process'):[]});try{
const p=await b.newPage();await p.goto(pathToFileURL(path.join(dir,'comparison.html')).href);
await p.evaluate(()=>Promise.all(Array.from(document.images,i=>i.decode())));
await p.pdf({path:path.join(dir,'Build-4-Visual-Review.pdf'),preferCSSPageSize:true,printBackground:true});
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
