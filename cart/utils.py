import flask 
from shop.models import Product 
 
def sum_products(): 
    list_products = [] 
    cookies = flask.request.cookies.get(key= 'list_products') 
    cookies = cookies.replace("||", "|")[1:-1] 
    list_product_id = cookies.split("|") 
    for id in list_product_id: 
        product = Product.query.get(ident= id) 
        list_products.append(product) 
    print( [product.product_name for product in list_products]) 
    return flask.redirect('/cart')