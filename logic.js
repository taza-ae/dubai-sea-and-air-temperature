const [start,end]=v.span.split('-').map(Number), sel=data.filter(r=>r.year>=start&&r.year<=end)
const avg=(a,k)=>a.reduce((z,r)=>z+r[k],0)/a.length
const months=configs[0][2].map(([n,name])=>{const g=sel.filter(r=>r.month===+n);return {n,name,sea:avg(g,'sea_c'),air:avg(g,'coast_air_c'),hot:g.filter(r=>r.sea_c>=+v.threshold).length}})
const a=months[+v.left-1], b=months[+v.right-1], paired=sel.filter(r=>r.month===+v.left), other=sel.filter(r=>r.month===+v.right)
view([[a.name+' sea',f(a.sea)+' °C'],[b.name+' sea',f(b.sea)+' °C'],['Air change',f(b.air-a.air)+' °C']],
 b.name+' minus '+a.name+' gives '+f(b.sea-a.sea)+' °C for the sea. '+b.name+' had the higher sea estimate in '+paired.filter((r,i)=>other[i].sea_c>r.sea_c).length+' of '+paired.length+' years. Three offshore samples per month.',
 ['Month','Sea °C','Air °C','Years at ≥'+v.threshold+' °C at sea'],months.map(r=>[r.name,f(r.sea),f(r.air),r.hot]),b.name)
