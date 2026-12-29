// compositore.js: da valutare nella pagina reels_composer PRIMA di caricare i pezzi.
// Tiene il selettore file di Facebook senza aprire la finestra di Windows e aggiunge un campo file nostro («qn chunk»), dove file_upload mette cap.json e i pezzi.
(function(){
  window.__qnInputs = []; window.__p = {};
  const clic = HTMLInputElement.prototype.click;
  HTMLInputElement.prototype.click = function(){ if (this.type === 'file') { window.__qnInputs.push(this); return; } return clic.call(this); };
  const i = document.createElement('input');
  i.type = 'file'; i.multiple = true; i.id = 'qn-chunk'; i.setAttribute('aria-label', 'qn chunk');
  i.style.cssText = 'position:fixed;top:0;left:400px;z-index:9999;width:200px;height:20px';
  i.addEventListener('change', () => { for (const f of i.files) window.__p[f.name] = f; });
  document.body.appendChild(i);
  window.__pag = (document.body.innerText.match(/[\p{L}]+ da vicino and \S+/u) || ['?'])[0];
})();
