const V="juzday-v2";
const CORE=["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png", "fonts/amiri-quran.woff2", "fonts/inter-400.woff2", "fonts/inter-600.woff2", "fonts/lexend-700.woff2", "data/surahs.json", "data/map.json", "data/juz/1.json", "data/juz/2.json", "data/juz/3.json", "data/juz/4.json", "data/juz/5.json", "data/juz/6.json", "data/juz/7.json", "data/juz/8.json", "data/juz/9.json", "data/juz/10.json", "data/juz/11.json", "data/juz/12.json", "data/juz/13.json", "data/juz/14.json", "data/juz/15.json", "data/juz/16.json", "data/juz/17.json", "data/juz/18.json", "data/juz/19.json", "data/juz/20.json", "data/juz/21.json", "data/juz/22.json", "data/juz/23.json", "data/juz/24.json", "data/juz/25.json", "data/juz/26.json", "data/juz/27.json", "data/juz/28.json", "data/juz/29.json", "data/juz/30.json"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V&&k!=="juzday-ik").map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{
 const u=new URL(e.request.url);if(e.request.method!=="GET"||u.origin!==location.origin)return;
 const ik=u.pathname.includes("/data/ik/");
 e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(hit=>hit||fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(ik?"juzday-ik":V).then(x=>x.put(e.request,c))}return r}).catch(()=>e.request.mode==="navigate"?caches.match("index.html"):Promise.reject(new Error("offline")))));
});
