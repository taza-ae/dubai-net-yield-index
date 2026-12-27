const benchmark=data.find(d=>d.month===v.period), price=+v.price, rent=+v.rent, fee=+v.fee
const own=(rent-fee)*100/price, market=benchmark.net_yield_pct, target=fee+price*market/100
const delta=own-market, extra=target-rent, signed=(n,d=1)=>(n>0?'+':'')+f(n,d)
const gap=Math.abs(extra)<.005?'Your rent matches the target.':
  'Your annual rent is AED '+f(Math.abs(extra))+(extra>0?' below':' above')+' the target.'
const scenarios=[-10,-5,0,5,10].map(step=>{
  const cost=fee*(1+step/100), needed=cost+market*price/100
  return [step===0?'As entered':signed(step)+'%', f(cost), pct((rent-cost)*100/price), f(needed), signed(needed-rent,2)]
})
view([['Your annual yield after the charge',pct(own)],['Dubai model · '+v.period,pct(market)],['Annual rent to match · AED',f(target)]],
  'Yield gap against the model in basis points '+signed(delta*100)+'. '+gap+' The table varies the charge alone. A negative rent gap means the entered rent exceeds the target. The calculation excludes vacancy, financing and all other costs.',
  ['Charge change','Charge · AED','Your yield','Target rent · AED','Rent gap · AED'],scenarios,'As entered')
