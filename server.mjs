// Optional independent media origin. Same directory as the public static deployment.
import { createServer } from 'node:http';
import { statSync, createReadStream } from 'node:fs';
const mime={svg:'image/svg+xml',css:'text/css',jpg:'image/jpeg',html:'text/html; charset=utf-8',js:'text/javascript',json:'application/json',png:'image/png',mp4:'video/mp4'};
createServer((req,res)=>{
 const end=code=>{res.writeHead(code);res.end()};
 if(!['GET','HEAD'].includes(req.method))return end(405);
 const path=req.url.split('?')[0]||'/';
 if(!/^\/(poster\.svg|index\.html|(films|world|catalog)\.js|world\.css|general\.jpg|catalog\.json|p\d+\.png|media\/e\d+\.mp4)?$/.test(path))return end(404);
 const file='docs'+(path==='/'?'/index.html':path);
 const size=statSync(file,{throwIfNoEntry:false})?.size;
 if(!size)return end(404);
 res.setHeader('Content-Type',mime[file.split('.').pop()]);
 res.setHeader('Accept-Ranges','bytes');
 let start=0,stop=size-1;
 if(req.headers.range){
  const m=/^bytes=(\d*)-(\d*)$/.exec(req.headers.range);
  if(m&&m[1]){start=Number(m[1]);if(m[2])stop=Math.min(stop,Number(m[2]))}
  else if(m&&m[2])start=Math.max(0,size-Number(m[2]));
  else start=size;
  if(start>stop){res.setHeader('Content-Range','bytes */'+size);return end(416)}
  res.statusCode=206;
  res.setHeader('Content-Range','bytes '+start+'-'+stop+'/'+size);
 }
 res.setHeader('Content-Length',stop-start+1);
 if(req.method==='HEAD')return res.end();
 createReadStream(file,{start,end:stop}).on('error',()=>res.destroy()).pipe(res);
}).listen(Number(process.env.PORT||8080),'0.0.0.0');
