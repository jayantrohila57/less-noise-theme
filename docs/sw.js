/* Less Noise website: cache only the site's own public static assets. */
const CACHE = 'less-noise-site-v2.3.0-r5';
const CORE = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./agent-install.md",
  "./llms.txt",
  "./assets/dark-css.png",
  "./assets/dark-diagnostics.png",
  "./assets/dark-json.png",
  "./assets/dark-python.png",
  "./assets/dark-tsx.png",
  "./assets/github-social-1280x640.png",
  "./assets/icon-192.png",
  "./assets/icon-512.png",
  "./assets/light-css.png",
  "./assets/light-diagnostics.png",
  "./assets/light-json.png",
  "./assets/light-python.png",
  "./assets/light-tsx.png",
  "./assets/logo-mark-dark.png",
  "./assets/logo-mark-light.png",
  "./assets/logo-small-dark.png",
  "./assets/logo-small-light.png",
  "./assets/palette.png",
  "./assets/responsive/dark-css-1200.webp",
  "./assets/responsive/dark-css-700.webp",
  "./assets/responsive/dark-diagnostics-1200.webp",
  "./assets/responsive/dark-diagnostics-700.webp",
  "./assets/responsive/dark-json-1200.webp",
  "./assets/responsive/dark-json-700.webp",
  "./assets/responsive/dark-python-1200.webp",
  "./assets/responsive/dark-python-700.webp",
  "./assets/responsive/dark-tsx-1200.webp",
  "./assets/responsive/dark-tsx-700.webp",
  "./assets/responsive/light-css-1200.webp",
  "./assets/responsive/light-css-700.webp",
  "./assets/responsive/light-diagnostics-1200.webp",
  "./assets/responsive/light-diagnostics-700.webp",
  "./assets/responsive/light-json-1200.webp",
  "./assets/responsive/light-json-700.webp",
  "./assets/responsive/light-python-1200.webp",
  "./assets/responsive/light-python-700.webp",
  "./assets/responsive/light-tsx-1200.webp",
  "./assets/responsive/light-tsx-700.webp",
  "./assets/svgl/antigravity.svg",
  "./assets/svgl/cursor_dark.svg",
  "./assets/svgl/cursor_light.svg",
  "./assets/svgl/devin.svg",
  "./assets/svgl/github_dark.svg",
  "./assets/svgl/github_light.svg",
  "./assets/svgl/gmail.svg",
  "./assets/svgl/grok-dark.svg",
  "./assets/svgl/grok-light.svg",
  "./assets/svgl/linkedin.svg",
  "./assets/svgl/vscode.svg",
  "./assets/svgl/vscodium.svg",
  "./assets/svgl/windsurf-dark.svg",
  "./assets/svgl/windsurf-light.svg",
  "./assets/svgl/x.svg",
  "./assets/svgl/x_dark.svg"
];
self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(CORE)).then(()=>self.skipWaiting()));
});
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('less-noise-site-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
self.addEventListener('fetch', event => {
  const request=event.request;
  if(request.method!=='GET') return;
  const url=new URL(request.url);
  if(url.origin!==self.location.origin||!url.href.startsWith(self.registration.scope)||url.pathname.includes('/downloads/')) return;
  if(request.mode==='navigate'){
    event.respondWith(fetch(request).then(response=>{
      if(response.ok){const copy=response.clone();event.waitUntil(caches.open(CACHE).then(cache=>cache.put('./',copy)));}
      return response;
    }).catch(()=>caches.match('./')));
    return;
  }
  if(CORE.some(path=>new URL(path,self.registration.scope).href===url.href)){
    event.respondWith(caches.match(request).then(cached=>cached||fetch(request)));
  }
});
