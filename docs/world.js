const groups=['For you','Movies','Dramas','Shows','Live TV','Services'];
let section=0,term='',area='',limit=25,worldPlaying=false;
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
state.stars=state.stars||[];
state.times=state.times||{};
library.forEach((v,i)=>v.id=i);
function world(){
 main.innerHTML='<input type="search" id="discover" placeholder="Search films, languages, channels…" aria-label="Search worldwide"><div class="strip"></div><div id="results"></div>';
 let box=q('#discover');box.value=term;
 box.oninput=()=>{term=box.value;limit=25;results()};
 chips();results();
}
function chips(){
 q('.strip').innerHTML=groups.map((g,i)=>'<button onclick="switchTo('+i+')" class="pill '+(section===i?'sel':'')+'">'+g+'</button>').join('');
}
function switchTo(i){
 section=i;area='';limit=25;term='';q('#discover').value='';chips();results();scrollTo(0,0);
 q('.strip .sel').scrollIntoView({block:'nearest',inline:'nearest'});
}
const photo=v=>'<img loading="lazy" alt="" src="'+esc(v.img)+'" onerror="this.onerror=null;this.src=\'poster.svg\'">';
function rail(name,items,g){
 return '<div class="line"><h2>'+name+'</h2><button class="tag" onclick="switchTo('+g+')">All →</button></div><div class="rail">'+items.map(v=>'<button class="tile" onclick="openTitle('+v.id+')">'+photo(v)+'<strong>'+esc(v.name)+'</strong><span>'+esc(v.info)+'</span></button>').join('')+'</div>';
}
function mark(v){return '<button class="mark" aria-label="Save '+esc(v.name)+'" onclick="star('+v.id+')">'+(state.stars.includes(v.url)?'✓':'+')+'</button>'}
function star(i){
 let url=library[i].url;
 state.stars=state.stars.includes(url)?state.stars.filter(x=>x!==url):[url,...state.stars];persist();
 if(worldPlaying)q('#bookmark').innerHTML=mark(library[i]);
 else if(tab===3)results();else draw()
}
function favorites(){
 return state.stars.map(u=>library.find(v=>v.url===u)).filter(Boolean).map(entry).join('')||'<p>Tap + beside a title or channel to save it.</p>'
}
function entry(v){
 const link=!v.video&&!v.yt;
 return '<div class="entry">'+(link?'<div class="symbol">'+esc(v.name.slice(0,2).toUpperCase())+'</div>':photo(v))+
 (link?'<a href="'+esc(v.url)+'">':'<button class="item" onclick="openTitle('+v.id+')">')+'<strong>'+esc(v.name)+(link?' ↗':'')+'</strong><span>'+esc((v.area?v.area+' · ':'')+v.info)+(v.yt?' · YouTube':'')+'</span>'+(link?'</a>':'</button>')+mark(v)+'</div>'
}
function results(){
 const root=q('#results'),group=groups[section];
 const pool=library.filter(v=>!section||v.group===group);
 if(!section&&!term){
  let recent=Object.keys(state.times).filter(u=>state.times[u]>5).map(u=>library.find(v=>v.url===u)).filter(Boolean);
  let featured=recent[recent.length-1]||library[0];
  root.innerHTML='<div class="banner" id="feature"><div class="tag">'+(recent.length?'Resume':'Featured film')+'</div><h1>'+esc(featured.name.replace(/ \(\d+\)$/,''))+'</h1><p>'+esc(featured.info)+'</p><button class="play" onclick="openTitle('+featured.id+')">▶︎ &nbsp; '+(recent.length?'Continue':'Play movie')+'</button></div>'+
   rail('Indian movies',library.filter(v=>v.yt&&v.group==='Movies').slice(0,7),1)+
   rail('Series & dramas',library.filter(v=>v.group==='Dramas'),2)+
   rail('Classic cinema',library.filter(v=>v.video&&v.height>=1080).slice(0,9),1)+
   '<h2>Live now</h2>'+library.filter(v=>v.group==='Live TV'&&v.yt).map(entry).join('')+
   '<h2>Free services in India</h2>'+library.filter(v=>v.area==='India').map(entry).join('')+'<p class="fine">Streaming availability varies by region. ↗ opens the provider. Third-party sites may require an account or show ads.</p>';
  if(recent.length)q('#feature').style.backgroundImage='linear-gradient(transparent,#0e0c12),url("'+featured.img+'")';return;
 }
 const opts=section===1?['720p+','1080p+','2160p']:Array.from(new Set(pool.map(v=>v.area).filter(Boolean))).sort();
 let filtered=pool.filter(v=>(!area||(section===1?v.height>=parseInt(area):v.area===area))&&term.trim().toLowerCase().split(/\s+/).every(w=>[v.name,v.info,v.area,v.group].join(' ').toLowerCase().includes(w)));
 root.innerHTML='<div class="line"><h2>'+filtered.length+' results</h2>'+(section&&opts.length?'<select aria-label="Filter" onchange="area=this.value;limit=25;results()"><option value="">'+(section===1?'All qualities':'All regions')+'</option>'+opts.map(a=>'<option '+(area===a?'selected':'')+'>'+esc(a)+'</option>').join('')+'</select>':'')+'</div>'+
 '<p class="fine">'+(section===1?'Resolution is the source size. WebM support varies by device. ':'')+'↗ opens the provider. Regions, free tiers, ads and account rules vary. Channel links can expire.</p>'+
 filtered.slice(0,limit).map(entry).join('')+(filtered.length>limit?'<button class="pill" id="more" onclick="limit+=25;results()">Show more</button>':'')+(!filtered.length?'<button class="pill" onclick="switchTo(0)">Reset search</button>':'')
}
function stopWorld(){
 const video=q('#watch video');if(video){video.pause();video.ontimeupdate=null}
 worldPlaying=false;watch.innerHTML='';if(tab===3)results();else draw()
}
function openTitle(i){
 let v=library[i];worldPlaying=true;
 watch.innerHTML='<div class="line"><button aria-label="Close" onclick="stopWorld()">×</button><span><small>'+esc(v.group)+'</small><br>'+esc(v.name)+'</span><div id="bookmark">'+mark(v)+'</div></div>'+
 (v.video?'<video playsinline controls preload="metadata"></video>':'<iframe title="YouTube" allowfullscreen allow="fullscreen; encrypted-media" src="'+(local?'https://studio.afternine.player/':'https://www.youtube.com/embed/')+v.yt+'"></iframe>')+
 '<p class="notice">'+esc(v.info)+(v.yt?' · YouTube controls availability and quality.':' · Large file. Use Wi-Fi for high resolution.')+'</p><footer><a href="'+esc(v.url)+'">Open on '+(v.video?'Wikimedia Commons':'YouTube')+' ↗</a><button class="pill" onclick="stopWorld()">Done</button></footer>';
 if(v.video){
  const player=q('#watch video');
  player.onloadedmetadata=()=>{if(state.times[v.url])player.currentTime=state.times[v.url]};
  player.ontimeupdate=()=>{if(player.currentTime>0){delete state.times[v.url];state.times[v.url]=Math.floor(player.currentTime);persist()}};
  player.onended=()=>{delete state.times[v.url];persist()};
  player.onerror=()=>q('.notice').textContent='Could not play this source. Try the alternate formats on Commons.';
  player.src=v.video;player.play().catch(()=>{});
 }
}
