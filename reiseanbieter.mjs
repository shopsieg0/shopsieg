export const providers = Object.freeze([
  {id:'viator',name:'Viator',enabled:true,types:['activities']},
  ...['Booking.com','HolidayCheck','TUI','CHECK24','DERTOUR','BILLA Reisen','Expedia','Agoda','alltours','Restplatzbörse','Urlaubsguru'].map((name,i)=>({id:'pending-'+i,name,enabled:false,types:[]}))
].filter(p=>p.name!=='Restplatzbörse').map(p=>Object.freeze({...p,types:Object.freeze(p.types)})));
export function selectProviders(ids,type='all') {
  return providers.filter(p=>p.enabled && ids.includes(p.id) && (type==='all'||p.types.includes(type)));
}
export function viatorRequest({q='',sort='default',page=1}={}) {
  if(!Number.isInteger(page)||page<1||page>100) throw new RangeError('Ungültige Seite');
  if(!['default','price','rating'].includes(sort)) throw new RangeError('Ungültige Sortierung');
  const u=new URL('https://shopsieg-viator-api.shopsieg0.workers.dev/reisen');
  q=String(q).trim().slice(0,100);
  u.searchParams.set('page',String(page));u.searchParams.set('sort',sort);
  if(q&&q.toLowerCase()!=='wien')u.searchParams.set('q',q);else u.searchParams.set('destination','454');
  return u;
}
export function safeViatorLink(value){try{const u=new URL(value);return u.protocol==='https:'&&(u.hostname==='viator.com'||u.hostname.endsWith('.viator.com'))&&!u.username&&!u.password&&u.searchParams.get('pid')==='P00337641'?u.href:null;}catch{return null;}}