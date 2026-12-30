if(M){
 // Muistiinpanot: reitit/<reitti> = tila ja ajatukset, kaynnit/<id> = yksi dokumentti jokaisesta käynnistä
 const A=[['yhteensa','Koko retki'],['maisemat','Maisemat'],['kosket','Kosket ja virta'],['kannot','Kantojen helppous'],['yopaikat','Yöpaikat'],['vene','Veneen sopivuus'],['rauha','Rauha ja luonto']],F=['pvm','osuus','ketka','reittinote','saa','lampo','tuuli','vesi','ajatus'];
 let saa=false,db=null,kay=[],reit={},muok=null,tahti={},oletus='',luon={},idea={},valmis={k:false,r:false},poistettu=null;
 const paiva=()=>{const d=new Date();return[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-')},fi=s=>s?s.split('-').reverse().map(Number).join('.'):'Ei päivää',viesti=(i,t)=>$(i).textContent=t;
 try{const x=JSON.parse(localStorage.getItem('luonnokset')||'{}');luon=x.luon||{};idea=x.idea||{}}catch{}
 const muisti=()=>{try{localStorage.setItem('luonnokset',JSON.stringify({luon,idea}))}catch{}window.claude?.hot?.snapshot?.(()=>({luon,idea,k:r.k}))};
 $('tahdet').innerHTML=A.map(([k,n])=>`<div class="star"><span>${n}</span><div role="group" aria-label="${n}">${[1,2,3,4,5].map(i=>`<button type="button" data-k="${k}" data-n="${i}" aria-label="${n}: ${i}/5">★</button>`).join('')}</div></div>`).join('');
 const tahdet=()=>document.querySelectorAll('#tahdet button').forEach(b=>{const on=(tahti[b.dataset.k]||0)>=+b.dataset.n;b.classList.toggle('on',on);b.setAttribute('aria-pressed',(tahti[b.dataset.k]||0)===+b.dataset.n)});
 const lue=()=>({...Object.fromEntries(F.map(f=>[f,$(f).value])),tahti:{...tahti}}),tayta=d=>{F.forEach(f=>$(f).value=d?.[f]??'');tahti={...(d?.tahti||{})};tahdet()};
 const tyhja=d=>!F.some(f=>f!=='pvm'&&String(d[f]||'').trim())&&!Object.keys(d.tahti).length;
 const tila=()=>{$('tallenna').disabled=!db||!valmis.k;$('tallennaIdeat').disabled=!db||!valmis.r;$('tallenna').textContent=muok?'Tallenna muutokset':'Tallenna käynti';$('lotsikko').textContent=muok?'Muokkaa käyntiä':'Kirjaa käynti';$('peru').hidden=!muok};
 const ideat=()=>{const j=reit[r.k]||{};$('luku').innerHTML=!saa&&(j.tila||j.ideat)?`<article class="note"><h3>${esc(j.tila||'Ajatuksia ennen retkeä')}</h3>${j.ideat?`<p>${esc(j.ideat)}</p>`:''}</article>`:'';const d=idea[r.k]||reit[r.k]||{};if(document.activeElement!==$('ideat'))$('ideat').value=d.ideat||'';if(document.activeElement!==$('tila'))$('tila').value=d.tila||''};
 const t5=n=>'★'.repeat(n)+'☆'.repeat(5-n);
 const kaynnit=()=>{const L=kay.filter(x=>x.reitti===r.k).sort((a,b)=>String(b.pvm).localeCompare(String(a.pvm)));
  $('kaynnit').innerHTML=(poistettu?`<p class="row">Käynti poistettu. <button type="button" data-t="kumoa">Kumoa</button></p>`:'')+(L.map(x=>`<article class="note"><h3>${esc(fi(x.pvm))}${x.osuus?', '+esc(x.osuus):''}</h3><dl>${[['Mukana',x.ketka],['Sää',x.saa],['Lämpötila',x.lampo!==''&&x.lampo!=null?x.lampo+' °C':''],['Tuuli',x.tuuli],['Vettä',x.vesi]].filter(q=>q[1]).map(q=>`<div><dt>${q[0]}</dt><dd>${esc(q[1])}</dd></div>`).join('')}</dl><dl>${A.filter(a=>x.tahti?.[a[0]]).map(a=>{const n=Math.max(1,Math.min(5,Number(x.tahti[a[0]])||1));return`<div><dt>${a[1]}</dt><dd aria-label="${n}/5" style="color:var(--acc)">${t5(n)}</dd></div>`}).join('')}</dl>${x.reittinote?`<p><b>Reitti:</b> ${esc(x.reittinote)}</p>`:''}${x.ajatus?`<p><b>Ajatukset:</b> ${esc(x.ajatus)}</p>`:''}${saa?`<p class="row"><button type="button" data-t="muokkaa" data-id="${esc(x.id)}">Muokkaa</button><button type="button" data-t="poista" data-id="${esc(x.id)}">Poista</button></p>`:''}</article>`).join('')||`<p class="dim">Tältä reitiltä ei ole vielä käyntejä. Merkinnät tulevat tähän.</p>`)};
 arvio=k=>{const L=kay.filter(x=>x.reitti===k&&x.tahti?.yhteensa).map(x=>Number(x.tahti.yhteensa)||0);return L.length?pil(L.reduce((a,b)=>a+b)/L.length)+' / 5':esc(reit[k]?.tila||'–')};
 const luonnos=()=>{if(!muok){const d=lue();if(tyhja(d))delete luon[r.k];else luon[r.k]=d;muisti()}};
 const uusi=()=>{muok=null;oletus=luon[r.k]?'':paiva();tayta(luon[r.k]||{pvm:oletus});tila()};
 vaihdettu=()=>{poistettu=null;uusi();ideat();kaynnit();viesti('msg','');viesti('ideaMsg','')};
 $('lomake').addEventListener('input',luonnos);
 $('tahdet').onclick=e=>{const b=e.target.closest('button');if(!b)return;const n=+b.dataset.n,k=b.dataset.k;if(tahti[k]===n)delete tahti[k];else tahti[k]=n;tahdet();luonnos()};
 for(const i of['tila','ideat'])$(i).addEventListener('input',()=>{idea[r.k]={tila:$('tila').value,ideat:$('ideat').value};muisti();viesti('ideaMsg','Ei vielä tallennettu')});
 const EI='Tallennus ei onnistunut. Teksti on tallessa tällä laitteella, joten kokeile hetken päästä uudelleen.';
 $('tallennaIdeat').onclick=async()=>{const k=r.k,d={tila:$('tila').value,ideat:$('ideat').value};$('tallennaIdeat').disabled=true;try{await db.doc('reitit/'+k).set(d);if(JSON.stringify(idea[k])===JSON.stringify(d))delete idea[k];reit[k]=d;muisti();lista();if(r.k===k)viesti('ideaMsg','Tallennettu')}catch{if(r.k===k)viesti('ideaMsg',EI)}tila()};
 $('lomake').onsubmit=async e=>{e.preventDefault();const d=lue(),k=r.k;if(!muok&&d.pvm&&d.pvm===oletus)d.pvm=paiva();if(tyhja(d))return viesti('msg','Kirjoita jotain tai anna arvosana ensin.');
  const id=muok||'k'+Date.now().toString(36)+Math.random().toString(36).slice(2,7);$('tallenna').disabled=true;viesti('msg','Tallennetaan…');
  try{await db.doc('kaynnit/'+id).set({...d,reitti:k});kay=kay.filter(x=>x.id!==id).concat({...d,reitti:k,id});if(!muok)delete luon[k];muisti();lista();if(r.k===k){uusi();kaynnit();viesti('msg','Käynti tallennettu')}}catch{if(r.k===k)viesti('msg',EI)}tila()};
 $('peru').onclick=()=>{uusi();viesti('msg','')};
 $('kaynnit').onclick=async e=>{const b=e.target.closest('button');if(!b||!db)return;const x=kay.find(q=>q.id===b.dataset.id),t=b.dataset.t;
  if(t==='muokkaa'&&x){muok=x.id;tayta(x);tila();viesti('msg','');$('lomake').scrollIntoView();return}
  b.disabled=true;try{if(t==='poista'&&x){await db.doc('kaynnit/'+x.id).delete();poistettu=x;kay=kay.filter(q=>q!==x);if(muok===x.id)uusi()}else if(t==='kumoa'&&poistettu){const{id,...d}=poistettu;await db.doc('kaynnit/'+id).set(d);if(!kay.some(q=>q.id===id))kay.push({...d,id});poistettu=null}kaynnit();lista()}catch{b.disabled=false;viesti('msg','Muutos ei onnistunut. Kokeile uudelleen.')}};
 const virhe=()=>viesti('yhteys','Muistiinpanoja ei saatu auki. Ne näkyvät, kun kirjaudut Claudeen ja avaat sivun uudelleen. Suunnitelmat toimivat ilman kirjautumista.');
 const aika=setTimeout(()=>{if(!valmis.k||!valmis.r)viesti('yhteys','Yhteys on hidas. Voit jo kirjoittaa, mutta tallennus onnistuu vasta, kun muistiinpanot aukeavat.')},10000);
 const auki=()=>{if(valmis.k&&valmis.r){clearTimeout(aika);viesti('yhteys',saa?'':'Voit lukea merkintöjä. Vain päiväkirjan omistaja ja hänen kutsumansa muokkaajat voivat kirjoittaa.')}tila()};
 (async()=>{db=window.claude?.use?await window.claude.use('db'):null;if(!db){clearTimeout(aika);return virhe()}
  // Kirjoituskentät näkyvät vain sille, joka saa tallentaa. Palvelin tarkistaa oikeuden aina itse.
  const u=await window.claude.use('user'),w=u?await u.can('data.write'):null;saa=w??(u?await u.canEdit():true);$('kirjoitus').hidden=!saa;ideat();kaynnit();
  db.collection('kaynnit').onSnapshot(s=>{kay=s.docs.map(d=>({...d.data(),id:d.id}));if(!s.metadata?.fromCache)valmis.k=true;kaynnit();lista();auki()},virhe);
  db.collection('reitit').onSnapshot(s=>{reit=Object.fromEntries(s.docs.map(d=>[d.id,d.data()]));if(!s.metadata?.fromCache)valmis.r=true;ideat();lista();auki()},virhe)})().catch(virhe);
 window.claude?.hot?.ready?.(d=>{if(d?.luon){luon={...luon,...d.luon};idea={...idea,...d.idea};if(d.k&&d.k!==r.k)valitse(d.k);else vaihdettu()}});
}
