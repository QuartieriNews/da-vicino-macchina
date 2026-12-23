// Attrezzi comuni degli esperimenti: numeri casuali ripetibili, curve, didascalie parola per parola.
window.LAB=(function(){
  function rng(s){return function(){s|=0;s=s+0x6D2B79F5|0;var t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
  var clamp=function(x,a,b){a=a===undefined?0:a;b=b===undefined?1:b;return x<a?a:x>b?b:x};
  var lerp=function(a,b,p){return a+(b-a)*p};
  var seg=function(t,a,b){return clamp((t-a)/(b-a))};
  var E={io:function(p){return p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2},o:function(p){return 1-Math.pow(1-p,3)},i:function(p){return p*p*p},
    o5:function(p){return 1-Math.pow(1-p,5)},sine:function(p){return .5-.5*Math.cos(Math.PI*p)},
    back:function(p){var c=1.9;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)},
    elastic:function(p){return p<=0?0:p>=1?1:Math.pow(2,-9*p)*Math.sin((p*10-.75)*(2*Math.PI)/3)+1}};
  // traccia a chiavi: [[t,v],[t,v,ease]...]
  function key(k,t){if(t<=k[0][0])return k[0][1];for(var i=1;i<k.length;i++)if(t<=k[i][0]){var a=k[i-1],b=k[i],p=(E[b[2]||'io'])((t-a[0])/(b[0]-a[0]||1));
      if(Array.isArray(a[1]))return a[1].map(function(v,j){return lerp(v,b[1][j],p)});return lerp(a[1],b[1],p)}return k[k.length-1][1]}
  function noise1(x,s){var i=Math.floor(x),f=x-i,h=function(n){var v=Math.sin((n+s*57.31)*127.1)*43758.5453;return v-Math.floor(v)};f=f*f*(3-2*f);return h(i)*(1-f)+h(i+1)*f}
  // gruppi di didascalie da [[parola,s,e]...]
  function gruppi(W,maxc){maxc=maxc||20;var G=[],g=null;W.forEach(function(w,i){var len=g?g.map(function(x){return x[0]}).join(' ').length+1+w[0].length:0;
      if(!g||len>maxc||/[.!?…:]$/.test(g[g.length-1][0])||(w[1]-g[g.length-1][2]>.45)){g=[];G.push(g)}g.push(w)});
      return G.map(function(g,i){var n=G[i+1];return{w:g,s:g[0][1]-.06,e:n?Math.min(n[0][1]-.06,g[g.length-1][2]+.5):g[g.length-1][2]+.4}})}
  function didascalie(el,W,o){o=o||{};var G=gruppi(W,o.max),last=-1,html='';return function(t){var k=-1;for(var i=0;i<G.length;i++)if(t>=G[i].s&&t<G[i].e){k=i;break}
      if(k<0){if(last!==-1){el.innerHTML='';last=-1;html=''}return}
      var g=G[k],h='';g.w.forEach(function(w,j){var on=t>=w[1]-.03,cur=on&&(j===g.w.length-1||t<g.w[j+1][1]-.03);h+='<span class="w'+(cur?' cur':on?' on':'')+(o.key&&o.key.test(w[0])?' key':'')+'">'+w[0]+'</span> '});
      if(h!==html){el.innerHTML=h;html=h}var p=E.back(clamp((t-g.s)/.16));el.style.transform='translateX(-50%) scale('+(.86+.14*p)+')';last=k}}
  return{rng:rng,clamp:clamp,lerp:lerp,seg:seg,E:E,key:key,noise1:noise1,didascalie:didascalie,gruppi:gruppi}
})();
