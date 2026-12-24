// 크몽 편집 화면 채우기 (임시 저장 전까지만). window.KF = {load, text, images, check}
(()=>{
const B=window.__kfBase;
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const form=()=>{const ta=document.querySelector('textarea[name="REVISION.valueData.revision"]')||document.querySelector('textarea');const k=Object.keys(ta).find(x=>x.startsWith('__reactFiber'));let f=ta[k],n=0;while(f&&n<500){const p=f.memoizedProps;if(p&&p.value&&p.value.setValue&&p.value.getValues)return p.value;f=f.return;n++}return null};
const id=()=>location.pathname.split('/').pop();
const opt={shouldDirty:true,shouldTouch:true,shouldValidate:true};
const openAll=async()=>{for(const t of ['판매 핵심 정보','추가 정보']){const b=[...document.querySelectorAll('button[aria-expanded]')].find(x=>x.innerText.trim().startsWith(t));if(b&&b.getAttribute('aria-expanded')!=='true'){b.click();await wait(700)}}};
const KF={form,id,wait,openAll,
 async load(){KF.J=await (await fetch(B+'gigs.json')).json();KF.g=KF.J[id()];return !!KF.g},
 base(){const v=form().getValues();const s=JSON.stringify(v);if(!localStorage.getItem('kfbase_'+id()))localStorage.setItem('kfbase_'+id(),s);return s.length},
 set(path,val){const f=form();f.setValue(path,val,opt);f.setValue(path.split('.')[0]+'.hasChanged',true)},
 async text(){const g=KF.g,f=form();const L=[];
  KF.set('TITLE.valueData.title',g.title);L.push('title');
  const eds=[...document.querySelectorAll('.ProseMirror')].map(e=>e.editor);
  const html=[g.desc,g.steps,g.prep];const keys=['DESCRIPTION','DESCRIPTION_PROGRESS','DESCRIPTION_PREPARATION'];
  eds.forEach((e,i)=>{if(html[i]){e.commands.setContent(html[i],{emitUpdate:true});KF.set(keys[i]+'.valueData.description',e.getHTML());L.push(keys[i]+':'+e.getText().length)}});
  const pk=f.getValues().PACKAGE_OPTION_GROUP.valueData.packages;
  pk.forEach((p,i)=>{const s=(j,v)=>f.setValue(`PACKAGE_OPTION_GROUP.valueData.packages.${i}.values.${j}.packageValue`,v,opt);
   if(p.title==='제목')g.pk.forEach((x,j)=>s(j,x[0]));
   if(p.title==='설명')g.pk.forEach((x,j)=>s(j,x[1]));
   if(g.pages&&p.title==='페이지 수')g.pages.forEach((x,j)=>s(j,x));
   if(g.clear&&g.clear.includes(p.title))[0,1,2].forEach(j=>s(j,null));});
  f.setValue('PACKAGE_OPTION_GROUP.hasChanged',true);L.push('pk');
  KF.set('REVISION.valueData.revision',g.rev);
  KF.set('SEARCH_KEYWORD.valueData.keywords',g.kw);
  KF.set('FAQ.valueData.faqs',g.faq.map(x=>({question:x[0],answer:x[1]})));
  KF.set('GIG_INSTRUCTION.valueData.gigInstructions',g.ins.map((x,i)=>({content:x[0],isMandatory:x[2],sort:(i+1)*10,selectedType:x[1],selections:[]})));
  if(g.summ)for(const k in g.summ)if(f.getValues()[k])KF.set(k+'.valueData.items',g.summ[k].map(v=>({value:v})));
  if(g.meta){const gs=f.getValues().METADATA.valueData.gigMetaGroups;gs.forEach((x,i)=>{const w=g.meta[x.name];if(w)x.gigMetaGroupItems.forEach((it,j)=>f.setValue(`METADATA.valueData.gigMetaGroups.${i}.gigMetaGroupItems.${j}.isSelected`,w.includes(it.name),opt))});f.setValue('METADATA.hasChanged',true)}
  await wait(500);return L},
 async file(n){const b=await (await fetch(B+n)).blob();return new File([b],n,{type:'image/jpeg'})},
 async title(t){const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()=='편집');b.click();await wait(800);const i=document.querySelector('[role=dialog] input[maxlength="30"]');Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,t);i.dispatchEvent(new Event('input',{bubbles:true}));await wait(350);const c=[...document.querySelectorAll('[role=dialog] button')].find(b=>b.innerText.trim()=='변경하기');c.click();await wait(1300);return document.body.innerText.includes(t)},
 async upOne(key,idx,name){const names=()=>form().getValues()[key].valueData.items.map(i=>i.fileName);const before=names();const inp=[...document.querySelectorAll('input[type=file]')][idx];await KF.up(inp,[await KF.file(name)]);for(let i=0;i<50;i++){await wait(300);const add=names().filter(x=>!before.includes(x));if(add.length)return add[0]}return null},
 async images(){const g=KF.g,f=form();const base=JSON.parse(localStorage.getItem('kfbase_'+id()));const out=[];
  // 메인: 자리가 1개뿐인 분야는 먼저 비우고 올림
  f.setValue('MAIN_GALLERY.valueData.items',[],opt);await wait(300);
  for(const n of g.main){const r=await KF.upOne('MAIN_GALLERY',0,n);out.push([n,r])}
  KF.set('MAIN_GALLERY.valueData.items',out.filter(x=>x[1]).map((x,i)=>({fileName:x[1],sort:(i+1)*10})));
  if(g.order){const old=base.IMAGE_GALLERY.valueData.items;const nw={};
   const need=g.order.filter(x=>typeof x==='string');
   if(need.length){f.setValue('IMAGE_GALLERY.valueData.items',old.slice(0,9-need.length),opt);await wait(300);for(const n of need){const r=await KF.upOne('IMAGE_GALLERY',1,n);nw[n]=r;out.push([n,r])}}
   KF.set('IMAGE_GALLERY.valueData.items',g.order.map((x,i)=>typeof x==='string'?{fileName:nw[x],originalName:null,sort:(i+1)*10}:{...old[x],sort:(i+1)*10}).filter(x=>x.fileName))}
  await wait(400);return out},
 async save(){const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()=='임시 저장하기');if(b.disabled)return 'disabled';b.click();for(let i=0;i<20;i++){await wait(300);if(document.body.innerText.includes('지금까지 작성한 내용이 저장됐어요'))return 'saved'}return 'no toast'},
 async run(){const r={};r.load=await KF.load();r.base=KF.base();await KF.openAll();r.text=await KF.text();r.img=await KF.images();r.title=await KF.title(KF.g.title);r.save=await KF.save();r.sum=KF.sum();return r},
 async up(input,files){const dt=new DataTransfer();files.forEach(x=>dt.items.add(x));input.files=dt.files;input.dispatchEvent(new Event('change',{bubbles:true}))},
 sum(){const v=form().getValues();return {id:id(),t:v.TITLE.valueData.title,kw:v.SEARCH_KEYWORD.valueData.keywords,faq:v.FAQ.valueData.faqs.length,ins:v.GIG_INSTRUCTION.valueData.gigInstructions.length,d:v.DESCRIPTION.valueData.description.length,main:v.MAIN_GALLERY.valueData.items,img:v.IMAGE_GALLERY.valueData.items.map(i=>i.fileName),ch:Object.keys(v).filter(k=>v[k]&&v[k].hasChanged)}}
};
window.KF=KF;return 'KF ready '+id()})()
