"""Scenario planning only, not actual Shopee or TikTok Shop results."""
def model(sessions=10000,conversion=.025,price=249000,discount=.12,returns=.06,fee=.12,cogs=115000,fulfillment=18000,reverse=35000,ad_spend=3000000):
 orders=sessions*conversion
 completed=orders*(1-returns)
 net=completed*price*(1-discount)
 contribution=net*(1-fee)-completed*(cogs+fulfillment)-orders*returns*reverse-ad_spend
 return dict(orders=orders,completed=completed,revenue=net,contribution=contribution,roas=net/ad_spend if ad_spend else None)
if __name__=='__main__':
 for name, c, d, ret in [('Conservative',.018,.08,.08),('Base',.025,.12,.06),('Growth',.035,.15,.06)]:
  print(name,model(conversion=c,discount=d,returns=ret))
