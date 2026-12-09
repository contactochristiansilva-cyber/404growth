import json,sys
TAB=int(sys.argv[1]); doms=sys.argv[2].split(',')
CK=r"""(async()=>{const h=document.documentElement.outerHTML.toLowerCase();const t=(document.body?document.body.innerText:'').toLowerCase();const o={h:location.host,ti:document.title.slice(0,50)};if(window.Shopify){o.s='shopify';try{const r=await fetch('/products.json?limit=250');const j=await r.json();o.n=j.products.length;}catch(e){o.n='?'}}else if(/woocommerce/.test(h)){o.s='woo';try{const r=await fetch('/wp-json/wc/store/v1/products?per_page=1');o.n=r.headers.get('x-wp-total');}catch(e){o.n='?'}}else if(/prestashop/.test(h))o.s='presta';else if(/wixstatic|_wix/.test(h))o.s='wix';else if(/squarespace/.test(h))o.s='sqsp';o.cart=/añadir al carrito|add to cart|añadir a la cesta|añadir a la bolsa|comprar ahora|anadir al carrito|añadir al carro/.test(t)||/add-to-cart|addtocart/.test(h);o.p=(t.match(/\d+[.,]\d{2}\s?€|€\s?\d+[.,]\d{2}/g)||[]).length;o.e=/próximamente|en construcci|mantenimiento|coming soon|enter using password|parking|for sale|se vende este dominio|this domain/.test(t.slice(0,3000));return JSON.stringify(o)})()"""
acts=[]
for d in doms:
    acts.append({"name":"navigate","input":{"url":"https://"+d+"/","tabId":TAB}})
    acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":CK}})
print(json.dumps(acts,ensure_ascii=False))
