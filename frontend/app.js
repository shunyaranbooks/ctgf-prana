const API = 'http://localhost:8000';

function show(el, txt){ el.textContent = typeof txt==='string'?txt:JSON.stringify(txt,null,2); }

document.getElementById('btnIngest').onclick = async () => {
  const payload = JSON.parse(document.getElementById('jsonInput').value);
  const res = await fetch(API + '/ctgf/ingest', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)});
  const data = await res.json();
  show(document.getElementById('ingestResult'), data);
};

document.getElementById('btnPredict').onclick = async () => {
  const res = await fetch(API + '/ctgf/predict', {method:'POST'});
  const data = await res.json();
  show(document.getElementById('predictResult'), data);
};

document.getElementById('btnUpdate').onclick = async () => {
  const payload = JSON.parse(document.getElementById('jsonUpdate').value);
  const res = await fetch(API + '/ctgf/update', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)});
  const data = await res.json();
  show(document.getElementById('updateResult'), data);
};
