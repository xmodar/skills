# Motion patterns (RTL, SDAIA)

## Tokens
```css
:root{
  --dur-fast:160ms; --dur-feedback:320ms; --dur-enter:420ms; --dur-scene:600ms;
  --stagger:80ms;
  --ease-out:cubic-bezier(0.22,1,0.36,1);
  --ease-in:cubic-bezier(0.55,0,1,0.45);
  --ease-inout:cubic-bezier(0.65,0,0.35,1);
  --enter-offset:20px; /* positive = enters from the right in RTL */
}
@media (prefers-reduced-motion: reduce){
  :root{ --dur-fast:0ms; --dur-feedback:0ms; --dur-enter:0ms; --dur-scene:0ms; --stagger:0ms; --enter-offset:0px; }
  *,*::before,*::after{ animation-duration:0.01ms !important; animation-iteration-count:1 !important; scroll-behavior:auto !important; }
}
```

## Reveal on view with RTL stagger
```css
[data-reveal]{ opacity:0; transform:translateX(var(--enter-offset)); 
  transition:opacity var(--dur-enter) var(--ease-out), transform var(--dur-enter) var(--ease-out);
  transition-delay:calc(var(--i,0) * var(--stagger)); }
[data-reveal].is-in{ opacity:1; transform:none; }
```
```js
// --i = order in reading direction (rightmost first in RTL markup order)
document.querySelectorAll('[data-reveal-group]').forEach(g=>{
  g.querySelectorAll('[data-reveal]').forEach((el,i)=>el.style.setProperty('--i',i));
});
const io=new IntersectionObserver(es=>es.forEach(e=>{
  if(e.isIntersecting){ e.target.classList.add('is-in'); io.unobserve(e.target); }
}),{threshold:0.25});
document.querySelectorAll('[data-reveal]').forEach(el=>io.observe(el));
```

## Answer feedback (motion + color + icon + text)
```css
.choice.correct{ border-color:var(--success); animation:pop var(--dur-feedback) var(--ease-out); }
.choice.wrong{ border-color:var(--error); animation:shake var(--dur-feedback) var(--ease-inout); }
@keyframes pop{ 50%{ transform:scale(1.03);} }
@keyframes shake{ 25%{transform:translateX(-4px);} 75%{transform:translateX(4px);} }
```
Always add the visible text («إجابة صحيحة» / «حاول مرة أخرى») and an icon; announce it with `aria-live="polite"`.

## Count-up number (Arabic or Latin digits per template)
```js
function countUp(el,to,ms=1200,locale='ar-SA'){
  if(matchMedia('(prefers-reduced-motion: reduce)').matches){ el.textContent=to.toLocaleString(locale); return; }
  const t0=performance.now(), ease=t=>1-Math.pow(1-t,3);
  (function f(t){ const p=Math.min((t-t0)/ms,1);
    el.textContent=Math.round(to*ease(p)).toLocaleString(locale);
    if(p<1) requestAnimationFrame(f); })(t0);
}
```
Use the digit style the template already uses; don't switch between Arabic-Indic and Latin digits within one lesson.

## Process built right → left with a drawn connector
Order steps in DOM in reading order (RTL renders the first one on the right), give each `data-reveal`, and draw the connector with an SVG path:
```css
.connector path{ stroke-dasharray:var(--len); stroke-dashoffset:var(--len);
  transition:stroke-dashoffset var(--dur-scene) var(--ease-inout); }
.connector.is-in path{ stroke-dashoffset:0; }
```
Set `--len` from `path.getTotalLength()`; draw the path from the right end so it grows in reading direction.

## Lottie (lottie-web)
```html
<div id="anim" role="img" aria-label="وصف قصير للرسم"></div>
<!-- inline lottie_light.min.js here if the platform can't load external scripts -->
<script>
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const a=lottie.loadAnimation({container:document.getElementById('anim'),renderer:'svg',
  loop:false,autoplay:false,animationData:ANIM_JSON});
a.addEventListener('DOMLoaded',()=>{ reduce ? a.goToAndStop(a.totalFrames-1,true) : a.play(); });
</script>
```
Embed the JSON inline (ANIM_JSON) so the lesson stays self-contained. For RTL-directional animations wrap the container in `transform:scaleX(-1)` only if it contains no text.
