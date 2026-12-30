const RSS='https://rss.blog.naver.com/punddon.xml';
function pick(block,tag){const m=block.match(new RegExp('<'+tag+'>(?:<!\\[CDATA\\[)?([\\s\\S]*?)(?:\\]\\]>)?</'+tag+'>'));return m?m[1].trim():''}
function clean(s){return s.replace(/<[^>]*>/g,'').replace(/&nbsp;/g,' ').replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/\s+/g,' ').trim()}
async function blogRss(ctx){
  const cache=caches.default;const key=new Request('https://punddon.com/api/blog-rss?v=2');
  let hit=await cache.match(key);if(hit)return hit;
  let items=[];
  try{
    const r=await fetch(RSS,{headers:{'user-agent':'punddon.com blog card'},cf:{cacheTtl:3600,cacheEverything:true}});
    if(r.ok){const x=await r.text();
      for(const b of x.split('<item>').slice(1,51)){
        const link=clean(pick(b,'link')).replace(/\?fromRss=true.*$/,'');
        if(!/^https:\/\/blog\.naver\.com\/punddon\//.test(link))continue;
        items.push({title:clean(pick(b,'title')).slice(0,80),link,date:pick(b,'pubDate'),cat:clean(pick(b,'category')).slice(0,20)});
      }}
  }catch(e){}
  const res=new Response(JSON.stringify({items}),{headers:{'content-type':'application/json; charset=utf-8','cache-control':items.length?'public, max-age=3600':'no-store'}});
  if(items.length)await cache.put(key,res.clone());
  return res;
}
export default{async fetch(req,env,ctx){const u=new URL(req.url);
  if(u.pathname==='/api/blog-rss')return blogRss(ctx);
  return env.ASSETS.fetch(req);}};
