import * as e from 'esbuild';import fs from 'fs';
const o={bundle:true,format:'esm',minify:!process.argv.includes('dev'),loader:{'.json':'json'},logLevel:'warning'};
fs.mkdirSync('dist/assets',{recursive:true});fs.cpSync('out/t','dist/assets/t',{recursive:true});fs.cpSync('out/lm','dist/assets/lm',{recursive:true});fs.copyFileSync('out/world.bin','dist/assets/world.bin');
if(process.argv.includes('dev')){await e.build({...o,entryPoints:['src/dev.js'],outfile:'dist/dev.js'});fs.writeFileSync('dist/dev.html','<!doctype html><style>body{margin:0}canvas{width:100vw;height:100vh;display:block}</style><canvas></canvas><script type=module src=dev.js></script>');}
if(fs.existsSync('src/main.js')){await e.build({...o,entryPoints:['src/main.js'],outfile:'dist/game.js'});for(const f of fs.readdirSync('static'))fs.cpSync('static/'+f,'dist/'+f,{recursive:true});}
