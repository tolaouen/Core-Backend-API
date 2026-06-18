from fastapi import APIRouter

from app.api.v1.endpoints.Admin import users_route
from app.api.v1.endpoints.Admin import auth
from app.api.v1.endpoints.Admin import roles_route
from app.api.v1.endpoints.Admin import users_search

# Booking Endpoint

from app.api.v1.endpoints.Booking_API import tours_route
from app.api.v1.endpoints.Booking_API import bookings_route
from app.api.v1.endpoints.Booking_API import resorts_route
from app.api.v1.endpoints.Booking_API import locations_route

# Contruction Endpoint

from app.api.v1.endpoints.Contruction import categories
from app.api.v1.endpoints.Contruction import order_item
from app.api.v1.endpoints.Contruction import orders
from app.api.v1.endpoints.Contruction import payments
from app.api.v1.endpoints.Contruction import product_image
from app.api.v1.endpoints.Contruction import products
from app.api.v1.endpoints.Contruction import product_search
from app.api.v1.endpoints.Contruction import banners



api_route = APIRouter()

# Admin api endpoint
api_route.include_router(auth.router, prefix="/auth", tags=["auth"])
api_route.include_router(users_route.user_route, prefix="/user", tags=["user"])
api_route.include_router(users_search.user_search_route, prefix="/user/search", tags=["user"])
api_route.include_router(roles_route.role_route, prefix="/role", tags=["role"])


# Booking api endpoint

# api_route.include_router(resorts_route.resort_route, prefix="/resort", tags=["resort"])
# api_route.include_router(tours_route.tour_route, prefix="/tour", tags=["tour"])
# api_route.include_router(bookings_route.booking_route, prefix="/booking", tags=["booking"])
# api_route.include_router(locations_route.location_route, prefix="/location", tags=["location"])

# Construction api endpoint

api_route.include_router(categories.category_route, prefix="/category", tags=["category"])
api_route.include_router(order_item.order_item_route, prefix="/add_cart", tags=["add cart"])
api_route.include_router(orders.order_route, prefix="/order", tags=["order"])
api_route.include_router(payments.payment_route, prefix="/payment", tags=["payment"])
api_route.include_router(product_image.product_image_route, prefix="/product-image", tags=["product-image"])
api_route.include_router(products.product_route, prefix="/product", tags=["product"]) 
api_route.include_router(product_search.product_search_route, prefix="/product/search", tags=["product"])  
api_route.include_router(banners.banner_route, prefix="/banner", tags=["banner"])  
